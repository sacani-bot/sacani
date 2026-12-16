# VERIFICAÇÃO — matéria 07 (o brilho de TRAPPIST-1 no arquivo do Hubble, 2016 a 2020) · edição de 14 de dezembro de 2026

Checagem adversarial feita em 16 de dezembro de 2026 contra o PDF de 23 páginas do artigo de Amaro, Lin, Apai, Rackham, Berardo, Niraula, de Wit, Giampapa, Vasilyev e Glidden (arXiv:2612.17311v1, "Draft version December 11, 2026", com as Figuras 1 a 9, A1 e B1 e as Tabelas 1 a 5), contra a ficha de apuração da edição, o dossiê da matéria e as 11 imagens extraídas, com busca na web para dois pontos de contexto. "p. N" é a página N do PDF do arXiv v1; "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 360 afirmações conferidas, entre números, unidades, incertezas, datas, nomes, instituições, instrumentos, programas do Hubble e do Webb, atribuições, relações de causa e efeito e os 14 trechos entre aspas. Todos os 14 são traduções fiéis de frases do artigo, sem condição suprimida.
- figuras.json: 11 legendas comparadas com a legenda original e com a imagem, além de 11 textos alternativos, 11 créditos, páginas, rótulos originais e a posição dos 11 marcadores; cerca de 120 afirmações.
- editorial.json e fonte.json: cerca de 60 afirmações (título, linha fina, chamada para redes, etiquetas, autores, afiliações, DOI, identificador do arXiv, licença, número de páginas e de figuras, estágio de publicação).
- Total aproximado: 540 afirmações.
- Saldo:
  - 17 erros ou imprecisões corrigidos: 14 no texto e 3 em legendas;
  - 10 suavizações: 9 no texto e 1 em legenda;
  - 9 acréscimos de completude: 8 no texto e 1 em legenda;
  - 1 contexto externo acrescentado (XMM-Newton, da ESA);
  - 2 ajustes de metadados (linha fina e estimativa de palavras).
- O texto continua com 45 parágrafos e passou de 5.654 para 5.879 palavras. Nenhum parágrafo passa de 160 palavras (os maiores, §35 e §22, têm 160 e 159).
- Validadores, depois das correções:
  - `validar.py materia`: APROVADO (5.879 palavras, 45 parágrafos, 11 figuras no texto, nenhum erro ou aviso).
  - `validar.py editorial`: APROVADO.
  - `validar.py figuras`: APROVADO (11 figuras).
  - `validar.py fonte`: APROVADO.
- A estimativa de palavras de editorial.json foi regravada com o número do validador (5.879).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §6.
   - Estava: "Em trabalhos de 2016 e 2018, o grupo de Julien de Wit descartou, para b e c, envelopes dominados por hidrogênio e sem nuvens."
   - Ficou: "Em 2016, o grupo de Julien de Wit descartou, para b e c, envelopes dominados por hidrogênio e sem nuvens, e em 2018 estendeu o exame a d, e, f e g."
   - Motivo: a introdução cita os dois trabalhos juntos para b e c (p. 1), mas a Tabela 1 (p. 3) liga o trabalho de 2018 às visitas de d, e, f e g, e o artigo de 2018 (Nature Astronomy 2, 214) trata desses quatro planetas.
2. §7.
   - Estava: "a heterogeneidade da estrela segue como a maior fonte de incerteza."
   - Ficou: "a heterogeneidade da estrela segue como fonte dominante de incerteza."
   - Motivo: o artigo diz "a dominant source of uncertainty", não a maior (p. 2).
3. §7.
   - Estava: "A precisão capaz de revelar moléculas fracas exigirá somar muitos trânsitos".
   - Ficou: "A precisão capaz de revelar feições moleculares tênues exigirá somar muitos trânsitos".
   - Motivo: o que é tênue é o sinal, "faint molecular features" (p. 2), não as moléculas.
4. §11.
   - Estava: "a partir da diferença média entre fluxos vizinhos".
   - Ficou: "a partir da média das diferenças absolutas entre fluxos vizinhos, depois de descartar valores extremos".
   - Motivo: o método usa o valor absoluto das diferenças, com corte de 3σ antes da média (p. 3).
5. §12.
   - Estava: "os pesquisadores notaram que o espectro de 2016 estava levemente deslocado".
   - Ficou: "os pesquisadores notaram que o espectro de maio de 2016 estava levemente deslocado".
   - Motivo: há três visitas em 2016; só a de 4 de maio (época 1) teve o deslocamento (pp. 3–4).
6. §15.
   - Estava: "colhida em visitas de 4,8 a 9,6 horas".
   - Ficou: "colhida em janelas de 4,8 a 9,6 horas por visita".
   - Motivo: 4,8 a 9,6 horas são as bases de tempo em que se mediu a dispersão fora dos trânsitos (p. 7, legenda da Figura 3), não a duração total das visitas.
7. §19.
   - Estava: "Pela leitura do gráfico feita pela reportagem [...] a estrela cai para perto de 0,996 em dezembro de 2016 e fica entre 0,992 e 0,993 até janeiro de 2017."
   - Ficou: "Pela leitura do painel de cima feita pela reportagem [...] a estrela cai para perto de 0,996 no início de dezembro de 2016 e fica entre 0,992 e 0,993 do fim daquele mês a janeiro de 2017."
   - Motivo: a visita de 29 de dezembro de 2016 já está em cerca de 0,9926 (Figuras 3, 4a e 8a); e os valores vêm do painel de cima, porque o de baixo posiciona mal duas épocas (ver pendência 3).
8. §23.
   - Estava: "e os 24 estudos anteriores que o artigo reúne numa tabela divergem."
   - Ficou: "e, entre os 24 estudos anteriores que o artigo reúne numa tabela, os que estimam essa cobertura divergem bastante."
   - Motivo: a Tabela 5 (p. 13) tem 24 estudos, mas só parte deles estima a cobertura de manchas e fáculas; os outros tratam de raios X, Lyman-alfa, rotação, idade e fulgurações.
9. §24.
   - Estava: "Apesar de quase 1% de diferença no fluxo".
   - Ficou: "Apesar de cerca de 1% de diferença no fluxo".
   - Motivo: a diferença é de 1,0681%, um pouco acima de 1%, e o artigo diz "approximately 1%" (p. 9). "Quase" inverte o sentido.
10. §30.
    - Estava: "A previsão mostra estrutura, com sensibilidade maior perto de 1,35 micrômetro [...], mas fica muito abaixo do observado."
    - Ficou: "[...] mas, nas regiões dos dois picos, fica muito abaixo do observado."
    - Motivo: perto de 1,35 micrômetro a previsão chega a cerca de 1,2% (Figura 6, painel inferior direito, eixo da direita), da mesma ordem dos pontos observados ali; o artigo só afirma que ela fica bem abaixo nas regiões dos dois picos, perto de 1,25 e 1,5 micrômetro (p. 12).
11. §30.
    - Estava: "Os valores observados, de 1,623% e 1,833%, são pelo menos oito vezes maiores".
    - Ficou: "Os valores observados, de 1,623% e 1,833%, são cerca de 13 e 8 vezes maiores, respectivamente".
    - Motivo: com o limite superior do intervalo de 68% (0,232%), a razão na segunda região cai para 7,9; "pelo menos oito" não se sustenta (p. 12; contas na seção 5).
12. §39.
    - Estava: "e os picos de 1,25 e 1,5 micrômetro escapam aos modelos."
    - Ficou: "e os modelos só reproduzem em parte o pico de 1,5 micrômetro, sem dar conta do de 1,25."
    - Motivo: as grades PHOENIX NewEra e SPHINX reproduzem em linhas gerais a variabilidade no lado vermelho, incluindo a região de 1,5 micrômetro, mas não a de 1,20–1,30 (p. 1, resumo; pp. 11–12).
13. §40.
    - Estava: "Em 2016, quando a varredura ia e voltava".
    - Ficou: "Em maio de 2016, quando a varredura ia e voltava".
    - Motivo: só a visita de maio de 2016 usou varredura de ida e volta; as de dezembro de 2016 já foram em sentido único (Tabela 1, p. 3).
14. §43.
    - Estava: "Uma estrela que muda 1,06%, cerca de 10.600 ppm, em um ano e meio".
    - Ficou: "Uma estrela que muda 1,06%, cerca de 10.600 ppm, em pouco mais de um ano e meio".
    - Motivo: entre 4 de maio de 2016 e 10 de dezembro de 2017 são 585 dias, 1,6 ano (p. 8).
15. Legenda de fig02.
    - Estava: "A curva de 2016 tem barras de erro maiores por causa da calibração extra que exigiu."
    - Ficou: "A curva de maio de 2016 tem barras de erro maiores porque carrega a incerteza da calibração extra que exigiu."
    - Motivo: há três curvas de 2016 na figura; só a de 4 de maio recebeu a incerteza propagada (legenda da Figura 2, p. 7).
16. Legenda de fig06.
    - Estava: "[...] acompanham só o lado vermelho. Embaixo à direita, o efeito previsto de erros de calibração (cinza), pequeno demais e fora do lugar."
    - Ficou: "[...] produzem variação sobretudo no lado vermelho e não reproduzem o formato observado. Embaixo à direita, o efeito previsto de pequenos erros na calibração do comprimento de onda (cinza, com escala própria à direita), máximo perto de 1,35 micrômetro e muito abaixo do observado nas regiões dos dois picos."
    - Motivo: a legenda original diz que os modelos "primarily produce variability at longer wavelengths and fail to match the observed morphology"; e a curva cinza, lida no eixo da direita, chega a cerca de 1,2% em 1,35 micrômetro, portanto não é "pequena demais" em todo o gráfico (p. 11).
17. Legenda de fig11.
    - Estava: "maior nas bordas, onde passa de 1% e, no extremo azul, de 2%, e menor no meio."
    - Ficou: "maior nas bordas, onde chega, em leitura aproximada, a cerca de 2% no extremo azul e a perto de 1% no vermelho, e menor no meio."
    - Motivo: no painel superior direito da Figura B1, a barra do extremo azul vai de cerca de 1,7% a 2,5%, e a do extremo vermelho, de cerca de 0,5% a 1,1%; os valores não estão escritos no texto e passam a ser apresentados como leitura (p. 21).

### Suavização

1. §5.
   - Estava: "A superfície de TRAPPIST-1 é pontilhada de manchas mais frias e de fáculas mais quentes".
   - Ficou: "Tudo indica que a superfície de TRAPPIST-1 tem manchas mais frias e fáculas mais quentes".
   - Motivo: o artigo diz que os estudos anteriores "suggest the presence of heterogeneous surface regions", com temperaturas e frações que variam muito e dependem de modelo (p. 12).
2. §7.
   - Estava: "revelaram uma contaminação forte".
   - Ficou: "revelaram uma contaminação significativa".
   - Motivo: "significant, wavelength-dependent contamination" (p. 2).
3. §25.
   - Estava: "Os desvios sumiram, sinal de que eram resíduos de calibração".
   - Ficou: "Os desvios sumiram, sinal de que provavelmente eram resíduos de calibração".
   - Motivo: "likely the result of residual wavelength calibration errors" (p. 9).
4. §26.
   - Estava: "Dentro dele, a oscilação de cerca de 1% dificilmente vem de mudanças de temperatura."
   - Ficou: "Dentro desse modelo, concluem, a oscilação de cerca de 1% dificilmente vem de mudanças de temperatura."
   - Motivo: a conclusão é dos autores (p. 10), e as contas da reportagem mostram que ela não decorre só do limite de 28 K (pendência 4). A frase passa a ser atribuída.
5. §29.
   - Estava: "reproduz a tendência acima de 1,3 micrômetro."
   - Ficou: "reproduz, em linhas gerais, a tendência acima de 1,3 micrômetro."
   - Motivo: "broadly reproduce the tendency" (p. 11).
6. §35.
   - Estava: "indicam que um aquecimento maior enfraquece a absorção da água".
   - Ficou: "indicam que um aquecimento maior pode enfraquecer a absorção da água".
   - Motivo: "increasing atmospheric heating can weaken the H2O absorption" (p. 14).
7. §37.
   - Estava: "A interpretação foi o desaparecimento de regiões ativas escuras na fotosfera."
   - Ficou: "Para eles, as mudanças podiam vir do desaparecimento de regiões ativas escuras na fotosfera."
   - Motivo: Vasilyev e colegas "suggested that these changes could be caused by" (p. 16).
8. §39.
   - Estava: "sugerem que as fases brilhantes são as mais ativas [...] A razão plana pede compensação entre manchas e fáculas".
   - Ficou: "sugerem que as fases brilhantes podem ser as mais ativas [...] A razão plana combina com uma compensação entre manchas e fáculas".
   - Motivo: o artigo trata as duas ideias como possibilidades ("If TRAPPIST-1's brighter phases do correspond to increased activity", p. 14; "One possible interpretation", p. 16).
9. §45.
   - Estava: "e voltou, sem que ninguém percebesse, com um diário da estrela."
   - Ficou: "e voltou, sem que fosse esse o objetivo, com um diário da estrela."
   - Motivo: a fonte não diz que ninguém notou a variação; diz que as visitas miravam os trânsitos e que o conhecimento da variabilidade de longo prazo continuava limitado (pp. 2–3).
10. Legenda de fig09.
    - Estava: "multiplicado por 3 e por 10, aproxima-se das duas diferenças, o que sugere".
    - Ficou: "multiplicado por 3 e por 10, aproxima-se das duas diferenças, sem casar com exatidão, o que sugere".
    - Motivo: o artigo fala em "imperfect agreement with the HST difference spectra" (p. 17).

### Completude

1. §9. Acrescentado que a varredura espacial também "rende mais tempo útil de observação" ("increase observing efficiency", p. 3).
2. §22. Acrescentada a emissão de raios X da coroa, comparável à do Sol calmo apesar do brilho total bem menor, medida em 2017 com o XMM-Newton (P. J. Wheatley e colegas; Tabela 5, p. 13).
3. §24. Acrescentada a leitura dos autores: a variação não corresponde a mudanças detectáveis na composição da atmosfera da estrela e é provavelmente acromática na faixa observada (p. 9).
4. §30. Acrescentados os intervalos de 68% das simulações de Monte Carlo, de 0,117% a 0,128% e de 0,212% a 0,232% (p. 12).
5. §35. Acrescentado o terceiro mecanismo da seção 5.1: mais atividade poderia ampliar a cobertura de manchas frias e fáculas e, com ela, a amplitude das oscilações (p. 14).
6. §37. Acrescentado que a quarta visita é a de brilho intermediário (pp. 17–18).
7. §40. Acrescentado que o ajuste do RECTE foi feito na curva de luz integrada e em dez faixas de 1,10 a 1,64 micrômetro, com larguras de 0,03 a 0,08 micrômetro (p. 4). Isso também dá respaldo, no texto, à legenda de fig10.
8. §44. Acrescentado o apoio do STScI ao programa de arquivo HST-AR-17551 (p. 19).
9. Legenda de fig08. Acrescentado que só o teste de Pearson atinge a significância convencional (legenda da Figura 8, p. 16).

### Contexto externo acrescentado

1. §22. "XMM-Newton, da ESA". A missão é da Agência Espacial Europeia (fato consolidado). O artigo cita só "XMM–Newton X-ray spectra" (Tabela 5, p. 13).

### Metadados

1. editorial.json, linha_fina.
   - Estava: "Um indicador de atividade magnética acompanha a oscilação, e os autores veem indício de um ciclo que nove visitas não bastam para confirmar".
   - Ficou: "Um indicador de atividade magnética segue a oscilação, e os autores veem possível sinal de um ciclo que nove visitas não bastam para confirmar".
   - Motivo: a semelhança "may also hint at an activity cycle" (p. 1); a ficha pede essa cautela nos metadados.
2. editorial.json, estimativa_palavras: de 5.654 para 5.879, o número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados):

- TRAPPIST-1 a "pouco mais de 40 anos-luz" (cerca de 12,4 parsecs, ou 40,5 anos-luz), na constelação de Aquário. Mesma formulação das matérias de 11 e 12 de dezembro.
- Anãs M são as estrelas mais comuns da Via Láctea; "ultrafrias" são as de tipo M7 em diante, perto do limite das anãs marrons.
- Cerca de 9% da massa solar e raio pouco maior que o de Júpiter (0,0898 massa solar e 0,1192 raio solar, cerca de 1,16 raio de Júpiter).
- Superfície do Sol perto de 5.800 K (5.772 K).
- Descoberta anunciada em 2016 (três planetas) e 2017 (sete) pela equipe do belga Michaël Gillon; nome do telescópio TRAPPIST, no Observatório de La Silla, no Chile.
- A fração de luz bloqueada num trânsito é aproximadamente a razão entre as áreas dos discos (desprezando o escurecimento de limbo); a Terra diante do Sol taparia menos de 0,01%.
- Webb lançado em 25 de dezembro de 2021, da NASA com a ESA e a Agência Espacial Canadense; NIRSpec fornecido pela ESA; NIRISS fornecido pela Agência Espacial Canadense.
- WFC3 instalada em maio de 2009, na última missão de serviço com ônibus espacial; definição de grisma; olho humano de cerca de 0,4 a 0,7 micrômetro; bandas de água no infravermelho próximo.
- Hubble dá uma volta na Terra a cada cerca de 95 minutos; a Anomalia do Atlântico Sul fica sobre a América do Sul e o Atlântico Sul, onde o cinturão interno de radiação chega mais perto da superfície.
- Um ångström é a décima parte de um nanômetro; um erg é 10⁻⁷ joule; definição de ppm, de desvio padrão, de ruído de fótons, de valor p (convenção de 0,05), de Spearman e de Pearson; definição de corpo negro e de metalicidade.
- Extração ótima pondera cada pixel pela luz e pelo ruído esperados (Horne 1986).
- Água detectada nas manchas solares; o brilho total do Sol varia da ordem de 0,1% ao longo do ciclo de 11 anos.
- K2 é a segunda fase da missão Kepler, da NASA.
- Paschen-beta é a transição do nível 5 para o nível 3 do hidrogênio; Hα é a linha vermelha do hidrogênio; cromosfera aquecida por processos magnéticos.
- Manchas como regiões mais frias onde o campo magnético atrapalha a convecção; fáculas como regiões magnéticas mais quentes e claras.
- HAT-P-2b é um planeta gigante.

Confiança alta, confirmada por busca na web nesta checagem:

- O trabalho de de Wit e colegas de 2018 (Nature Astronomy 2, 214; arXiv:1802.02250) observou trânsitos de d, e, f e g com quatro visitas do Hubble e descartou atmosferas sem nuvens dominadas por hidrogênio para d, e e f.
- O programa GO 6456 do Webb tem como pesquisadora principal Natalie H. Allen (Universidade Johns Hopkins) e combina trânsitos próximos de b e e (página do programa no STScI; arXiv:2512.07695).

Confiança média (ordem de grandeza ou formulação aproximada):

- As maiores fulgurações solares liberam "da ordem de 10³² erg".
- O Hubble cruza a Anomalia do Atlântico Sul "várias vezes por dia", e a anomalia "cobre boa parte do Brasil".

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: o alcance do trabalho de de Wit e colegas de 2018 (d, e, f e g) e a autoria do GO 6456 (Natalie H. Allen) foram confirmados por resumos de busca que apontam para as páginas do arXiv, da ESA/Hubble e do STScI, sem leitura integral dessas páginas.
2. Valores lidos em gráficos, não escritos no texto da fonte:
   - §19: o brilho por visita (0,996; 0,992 a 0,993; 0,989; 0,992; 0,989; 0,993), lido no painel de cima da Figura 4 e coerente com as Figuras 3 e 8a.
   - §33: a razão de Paβ (cerca de 1,014 em maio de 2016, 1,009 em dezembro de 2017 e 1,013 em julho de 2020), lida na Figura 8a.
   - Legenda de fig11: cerca de 2% no extremo azul e perto de 1% no vermelho.
   - Legenda de fig05: a razão "pouco acima de 1" (cerca de 1,013 a 1,015 no gráfico).
3. Inconsistências da própria fonte (registradas, não resolvidas):
   - No painel de baixo da Figura 4, as épocas 5 e 6 aparecem em cerca de 580 e 750 dias, quando as datas dão 251 e 585 dias, e a época 5 aparece perto de 0,989, enquanto o painel de cima e a Figura 8 a põem perto de 0,992. A matéria não usa esse painel para valores.
   - Base de tempo: "1538-day baseline" e "4.21 years" no texto (pp. 3 e 8), "∼1600 day baseline" na legenda da Figura 4. A matéria usa 1.538 dias e 4,2 anos; a legenda de fig04 fala do eixo de "cerca de 1.600 dias".
   - Segunda região de excesso: 1,50–1,55 micrômetro no resumo e nas conclusões, 1,47–1,55 nos cálculos de significância e de Monte Carlo. A matéria usa 1,47–1,55 nos números.
   - Época do mínimo: "toward 2017–2019" no resumo e nas conclusões, "toward 2018–2019" na seção 5.2.3. A matéria segue cada trecho na sua citação.
   - A correlação dispersão–brilho é "moderate" na seção 3.1 e "weak" nas conclusões.
   - C.-L. Lin et al. 2026 aparece publicado nas referências (AJ 172, 312) e como "submitted" nas conclusões.
   - Tabela 1 lista só o planeta h em 2018-07-19; a Figura 4 marca c e h.
   - A introdução atribui a b e c os trabalhos de 2016 e de 2018 de de Wit (p. 1); ver correção 1.
   - "accurate to the pixel level ∼25 Å" (p. 3) contra 1 pixel = 46,5 Å (p. 4).
   - A Tabela 5 resume o trabalho como "1% achromatic dimming", enquanto a seção 4.4 diz que a variabilidade nas nove épocas depende claramente do comprimento de onda; os autores explicam a diferença (p. 10), e a matéria também (§28).
   - Erros tipográficos: "∆T < 28,K" no resumo; "erg/s/cm−2/Å" no eixo do Hubble na Figura 9; nota de rodapé 7 sem texto (p. 3).
4. Inferência dos autores a observar (§26): o artigo conclui que o limite ΔT < 28 K torna improvável a origem térmica da oscilação de cerca de 1%. Pelas contas da reportagem (seção 5), num corpo negro de 2.566 K um aquecimento uniforme de apenas 6 K já muda em cerca de 1% o fluxo integrado de 1,1 a 1,66 micrômetro, valor bem abaixo do teto de 28 K. A matéria agora atribui a conclusão aos autores, sem endossá-la. O editor pode preferir mantê-la assim ou acrescentar a ressalva.
5. Inferências da redação, não ditas pela fonte:
   - §20: a ligação entre o período de rotação de cerca de 3,3 dias e a hipótese de variação mais rápida mal amostrada.
   - §39: a tensão entre "fases brilhantes podem ser as mais ativas" e "mais regiões ativas escuras nas fases fracas" é organização da reportagem; os autores dizem apenas que nenhum processo explica tudo.
   - §13: "um erro ali contaminaria todas as comparações"; §43: "complica a estratégia de somar trânsitos colhidos em datas distantes".
   - §2: "liderada por Rachael C. Amaro e Chia-Lung Lin". Amaro liderou a análise e a redação; Lin responde pela correspondência do artigo e fez análises adicionais (p. 19).
   - Legenda de fig10: o vale do terceiro bloco é atribuído ao trânsito de b e c, com base na Tabela 1 (p. 3); a legenda original só diz que as órbitas de trânsito ficaram fora do ajuste.
6. Estágio de publicação: preprint (arXiv:2612.17311v1), enviado em 10 de dezembro de 2026, sem revisão por pares e sem revista indicada. O cabeçalho "Draft version December 11, 2026" e o estilo AASTeX não dizem que houve envio a uma revista. Números e texto podem mudar em versões futuras.
7. Licença e direitos: CC BY 4.0 na versão do arXiv; as 11 figuras levam o crédito "Amaro et al. (2026), arXiv:2612.17311 (preprint) · CC BY 4.0". A Figura 9 incorpora espectros de regiões ativas de Vasilyev et al. (2025, ApJL), redesenhados pelos autores dentro da própria figura. A Figura A1 é a primeira de um conjunto de 9 imagens que, segundo o PDF, está "in the online journal" e não aparece no PDF do arXiv.
8. Endereços: nenhum endereço foi aberto nesta etapa além da busca na web; não houve recusa do proxy.
9. Versão conferida: v1 do PDF do arXiv (23 páginas). Grafia "Dániel Apai", como no PDF (o arXiv e a ficha escrevem "Daniel").
10. Postagem curta (acrescentada na auditoria final, seção 7): o parágrafo 17 liga a amostragem esparsa à rotação de 3,3 dias da estrela, a mesma inferência da redação apontada na pendência 5 para o texto longo; o parágrafo 4 (sombra de TRAPPIST-1 e, 0,5%) e o parágrafo 10 (queda cerca de dez vezes maior que a variação do Sol no ciclo de 11 anos) trazem contas e contexto da reportagem (seções 3 e 5), não números do artigo. Os números de parágrafo das pendências 2, 4 e 5 seguem a versão de 45 parágrafos; a correspondência com a versão final está na seção 7.

## 5. Contas refeitas

- Base de tempo: de 4 de maio de 2016 a 20 de julho de 2020 são 1.538 dias; 1.538 ÷ 365,25 = 4,21 anos. Confere com o artigo.
- Intervalo entre a visita mais brilhante e a mais fraca: de 4 de maio de 2016 a 10 de dezembro de 2017 são 585 dias; 585 ÷ 365,25 = 1,60 ano ("pouco mais de um ano e meio").
- Fração do disco encoberta, (Rp/R*)², com a Tabela 4: b 0,08590² = 0,738%; c 0,712%; d 0,368%; e 0,07079² = 0,501%; f 0,646%; g 0,08692² = 0,756%; h 0,05809² = 0,337%. O maior é g, com cerca de 0,76%, abaixo de 1,06%.
- Terra diante do Sol: (6.371 km ÷ 695.700 km)² = 0,0084%, menos de 0,01%.
- Relação sinal-ruído de 630: 1 ÷ 630 = 0,0016, ou 0,16% por ponto.
- Fator da incerteza empírica: para ruído gaussiano, a média das diferenças absolutas entre vizinhos é 2σ ÷ √π = 1,128σ, cerca de 13% acima de σ. Confere com o artigo.
- Desvio de comprimento de onda: −0,58 × 46,5 Å = −26,97 Å, ou −27 Å; 27 Å = 0,0027 micrômetro, e 0,0027 ÷ 0,6 (largura de 1,1 a 1,7 micrômetro) = 0,45%, menos de meio por cento.
- Janela de Paβ: 1,292 − 1,272 = 0,020 micrômetro = 200 Å; 200 ÷ 46,5 = 4,3 pixels ("cerca de quatro").
- Significância de 44σ: √(0,00312² + 0,024²) = 0,0242%; 1,0681 ÷ 0,0242 = 44,1.
- Excesso de dispersão: 170 ÷ 128 = 1,33 e 320 ÷ 128 = 2,50 ("de 1,3 a 2,5 vezes").
- Perda de sensibilidade do G141: 0,061% × 4,21 = 0,257%, ou 0,26%; 1,0681 ÷ 0,26 = 4,1 ("quatro vezes"); 0,061% × 1,60 = 0,098%, ou 0,10%; 1,0681 ÷ 0,10 = 10,7 ("onze vezes").
- Teto de temperatura: 28 ÷ 2.566 = 1,09% ("pouco mais de 1%").
- Corpo negro a 2.566 K (pendência 4): aquecimento de 6 K aumenta o fluxo em 1,20% em 1,1 micrômetro, 0,96% em 1,4 e 0,82% em 1,66, e em 0,99% no fluxo integrado de 1,1 a 1,66 micrômetro; com 28 K, o aumento integrado seria de 4,7%.
- Monte Carlo: 1,623 ÷ 0,122 = 13,3 e 1,833 ÷ 0,222 = 8,3; com os limites superiores do intervalo de 68%, 1,623 ÷ 0,128 = 12,7 e 1,833 ÷ 0,232 = 7,9.
- Faixas de 140 Å: 39 × 140 Å = 5.460 Å = 0,546 micrômetro, coerente com 1,10 a 1,66 micrômetro.
- Janelas de 4,8 a 9,6 horas em órbitas de cerca de 95 minutos: 288 ÷ 95 = 3,0 e 576 ÷ 95 = 6,1 ("três a seis voltas").
- 1,06% = 10.600 ppm (1% = 10.000 ppm).
- Rotação de 3,3 dias = 79 horas; uma janela de até 9,6 horas cobre cerca de 12% de uma volta da estrela.
- Raio da estrela: 0,1192 × 695.700 km ÷ 71.492 km = 1,16 raio de Júpiter ("pouco maior que o de Júpiter").
- Contagem da Tabela 5: 24 estudos anteriores, mais a linha "This Work".
- Idade: 7,6 ± 2,2 bilhões de anos dá de 5,4 a 9,8 bilhões, acima dos cerca de 4,6 bilhões do Sol ("mais velha que o Sol").

## 6. Figuras

Comparação das legendas com a legenda original e com a imagem:

- fig01 (Figura 1, p. 5): correta. Espectro de 1,0 a 1,8 micrômetro, cores do amarelo (0 pixel) ao roxo (−1 pixel), curva de transmissão tracejada; à direita, 0,65% para o desvio aplicado à época 1.
- fig02 (Figura 2, p. 7): corrigida ("curva de maio de 2016"). O restante confere com a imagem (nove curvas datadas, queda perto de 1,33 a 1,35 micrômetro).
- fig03 (Figura 3, p. 7): correta. Ruído de fótons de 128 ppm na linha verde tracejada; Spearman ρ = 0,617, p = 0,077 no gráfico.
- fig04 (Figura 4, p. 8): correta. Ver a pendência 3 sobre o painel de baixo, que não altera a legenda.
- fig05 (Figura 5, p. 9): correta. Círculos laranja (2016-05-04), losangos rosa (2017-12-10), faixas de H2O, CO2 e CO no alto, duas faixas cinza mascaradas e reta vermelha tracejada.
- fig06 (Figura 6, p. 11): corrigida (modelos e curva de deslocamento).
- fig07 (Figura 7, p. 15): correta. Janelas de 1,220 a 1,240, 1,272 a 1,292 e 1,300 a 1,325 micrômetro; estrela roxa e losango laranja em 1,282.
- fig08 (Figura 8, p. 16): completada (só o Pearson é significativo).
- fig09 (Figura 9, p. 17): suavizada ("sem casar com exatidão"). Amplitudes de cerca de 3 e 10 conferem com o painel de baixo.
- fig10 (Figura A1, p. 20): correta. Dez faixas de 1,10 a 1,64 micrômetro, triângulos para os dois sentidos de varredura, σ de 424 a 601 ppm. Ver a pendência 5 sobre o vale atribuído a b e c.
- fig11 (Figura B1, p. 21): corrigida (valores das bordas como leitura aproximada).

Nenhuma legenda cita outra figura pelo número do artigo. Os 11 créditos seguem o formato da ficha.

Posição dos marcadores (todos mantidos):

- [[FIGURA:fig01]] depois do §12, que descreve o desvio de −0,58 pixel e o teste de deslocamentos artificiais.
- [[FIGURA:fig02]] depois do §13 e antes do §14, que trata dos nove espectros medianos.
- [[FIGURA:fig03]] depois do §16, que traz a dispersão de 170 a 320 ppm e o ruído de 128 ppm; o §17 comenta o gráfico.
- [[FIGURA:fig04]] depois do §18, que traz a queda de 1,0681%; o §19 descreve os dois painéis.
- [[FIGURA:fig05]] depois do §24, que compara os espectros mais brilhante e mais fraco; o §25 trata da razão.
- [[FIGURA:fig06]] depois do §28, que apresenta a variabilidade por faixa; o §29 e o §30 tratam dos painéis.
- [[FIGURA:fig07]] depois do §32, que descreve as janelas de Paβ.
- [[FIGURA:fig08]] depois do §33, que traz a série de Paβ e as correlações.
- [[FIGURA:fig09]] depois do §37, que apresenta os espectros de regiões ativas do Webb; o §38 trata do ajuste.
- [[FIGURA:fig10]] depois do §40, que descreve o efeito rampa e o RECTE.
- [[FIGURA:fig11]] depois do §42, que trata do teste faixa por faixa e da visita de maio de 2016.

## 7. Rodadas finais

Auditoria de fechamento feita em 16 de dezembro de 2026, depois da revisão de texto e do pacote de divulgação, contra o mesmo PDF (arXiv:2612.17311v1) e a ficha de apuração.

### Numeração e contagens

- Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem: 45 parágrafos e 5.879 palavras.
- A revisão de texto dividiu dois parágrafos: o antigo §22 virou §22 (fulgurações) e §23 (variabilidade de 1% de 2016 e coroa vista pelo XMM-Newton); o antigo §35 virou §36 (microfulgurações) e §37 (cobertura de manchas e estrutura térmica). Correspondência: os §1 a §22 não mudaram de número; os antigos §23 a §34 são hoje os §24 a §35; os antigos §36 a §45 são hoje os §38 a §47. Os marcadores de figura seguem nos mesmos pontos do texto.

### O que a revisão de texto mudou e a conferência dessas frases

- A revisão reescreveu frases em quase todos os parágrafos (a matéria passou de 5.879 para 6.083 palavras e de 45 para 47 parágrafos): voz ativa e passiva trocadas, ordem das orações, sinônimos, glosas novas para termos técnicos (correlação cruzada, batman, curva de luz, ruído gaussiano, fulguração, coroa, seções de choque, grades de espectros sintéticos, resíduos, incerteza sistemática, lado azul) e a frase de financiamento levada do último parágrafo de corpo para o §2.
- Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o PDF (diff parágrafo a parágrafo com a cópia anterior à revisão). Quatro mudaram de sentido e foram corrigidos:
  1. §7.
     - Estava: "feições moleculares tênues, os pequenos vales que cada molécula cava no espectro".
     - Ficou: "feições moleculares tênues, as pequenas marcas que cada molécula deixa no espectro".
     - Motivo: no espectro de transmissão a absorção de uma molécula aparece como aumento da profundidade do trânsito (o planeta "parece ligeiramente maior" nessas cores, como diz o §4), não como vale; a glosa nova contradizia o §4.
  2. §11.
     - Estava: "o que dá, numa conta simples, um ruído próximo de 0,16% por ponto".
     - Ficou: "o que dá, numa conta da reportagem, um ruído próximo de 0,16% por ponto".
     - Motivo: a revisão apagou a atribuição que a checagem tinha posto; o 0,16% não está no artigo (conta na seção 5).
  3. §13.
     - Estava: "o desvio de −0,58 pixel muda o fluxo calibrado em 0,65%".
     - Ficou: "o desvio de −0,58 pixel muda o fluxo calibrado em cerca de 0,65%".
     - Motivo: o artigo diz "∼0.65%" (p. 5); a revisão tinha tirado o "cerca de".
  4. §25.
     - Estava: "Embora o fluxo das duas datas difira em pouco mais de 1%".
     - Ficou: "Embora o fluxo das duas datas difira em cerca de 1%".
     - Motivo: para essa comparação (cinco espectros mais brilhantes contra cinco mais fracos) o artigo diz "approximately 1%" (p. 9), forma que a checagem já tinha fixado (correção 9 da seção 2); "pouco mais de" dá um número que o artigo não dá ali.
- Conferidos e mantidos, entre outros: §2, apoio da NASA pelo programa Alien Earths e do STScI ao programa HST-AR-17551, e Rackham à frente do programa de arquivo mais amplo (p. 19); §3, "9% da massa solar" e "quase 5.800 K"; §4, frações de 0,5%, 0,74% e 0,34% sem "cerca de" (0,501%, 0,738% e 0,337% arredondados; seção 5); §6, "não devem ter atmosferas espessas" para "likely lack thick atmospheres" (p. 1); §8, datas e visitas dos três programas (Tabela 1, p. 3); §11, estudo-piloto com HD 189733 (p. 3); §12, desvios artificiais de 0 a 1 pixel, ou 0 a 46,5 Å (p. 4); §13, ±1 Å propagado em cerca de 0,024% só na primeira visita (p. 5); §19, "quase 0,76%" para g (0,756%); §20, rotação "a cada 3,3 dias" (3,30 ± 0,14 dias, Tabela 5, p. 13); §24, "5.825 K no 1% restante" (64% + 35% + 1%, Tabela 5); §26, "deviam ser resíduos" e razão "plana" na prática ("likely", "essentially flat", p. 9); §27, conclusão ainda atribuída aos autores; §31, intervalos de 68% dos sorteios; §36, "da ordem de 10²⁹ erg, em escalas de tempo inferiores a uma hora" (p. 14); §37, "faixa aproximada de 1,3 a 1,5 micrômetro" (p. 14); §38, "com tão poucos pontos e um intervalo tão curto" para "sparse temporal sampling and limited baseline" (p. 15); §39 e §40, diferenças 1–6 e 1–4, fatores próximos de 3 e de 10 e mudanças de aproximadamente 1% e 2%, "ilustrativas" (p. 17); §43, resíduos de "∼430–560 ppm" (p. 17); §45, 780 ppm entre visitas a TRAPPIST-1 e (Tabela 5, p. 13). As glosas novas (coroa como camada mais externa da atmosfera estelar, incerteza sistemática como a que não se dilui com mais dados, ruído gaussiano como a flutuação aleatória mais comum) são definições consolidadas.

### Postagem curta e kit

Conferidos contra a matéria e o PDF todos os números, nomes, datas e citações de post-blog.md e de kit.json (título SEO, dois alternativos, linha fina, meta-descrição de 143 caracteres, palavra-chave e secundárias, manchete e parágrafos do meta-texto, briefing). As duas citações da postagem são traduções fiéis e curtas do artigo (p. 2 e p. 1); aspas curvas; estágio de preprint correto em todos os campos; "Saiba mais" igual ao DOI de fonte.json; palavra-chave e as quatro secundárias presentes no texto; briefing coerente com as posições de [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] (antes dos parágrafos 1, 11 e 17). Correções na postagem:

1. Parágrafo 4.
   - Estava: "Pelas nossas contas, TRAPPIST-1 e encobre 0,5% do disco".
   - Ficou: "Pelas nossas contas, o planeta TRAPPIST-1 e encobre 0,5% do disco".
   - Motivo: sem "o planeta", a frase se lia como se a estrela encobrisse o disco.
2. Parágrafo 10.
   - Estava: "Parece pouco, mas supera o dobro da sombra de TRAPPIST-1 e, enquanto o brilho do Sol varia umas dez vezes menos em seu ciclo de 11 anos."
   - Ficou: "Parece pouco, mas é umas dez vezes a variação do Sol em seu ciclo de 11 anos e supera o dobro da sombra de TRAPPIST-1 e."
   - Motivo: frase truncada ("e, enquanto"); 1,07% ÷ 0,501% = 2,1 e a variação solar é da ordem de 0,1% (seções 3 e 5). Mantida em uma frase para o parágrafo ficar com três.
3. Parágrafo 12.
   - Estava: "Dentro de cada visita, de 4,8 a 9,6 horas, o brilho também oscilou".
   - Ficou: "Dentro de cada visita, em janelas de 4,8 a 9,6 horas, o brilho também oscilou".
   - Motivo: 4,8 a 9,6 horas são as bases de tempo fora dos trânsitos em que se mediu a dispersão (legenda da Figura 3, p. 7), não a duração das visitas; é o mesmo erro corrigido no texto longo (correção 6 da seção 2).
4. Parágrafo 13.
   - Estava: "o que limita a diferença a menos de 28 kelvins num modelo simples".
   - Ficou: "o que limita a diferença a no máximo 28 kelvins num modelo simples".
   - Motivo: o artigo dá 28 K como limite superior ("upper limit of 28 K", p. 9).
5. Parágrafo 17.
   - Estava: "Nove instantâneos não separam um ciclo lento de oscilações rápidas mal amostradas".
   - Ficou: "Nove instantâneos não separam uma variação lenta de oscilações rápidas mal amostradas".
   - Motivo: a alternativa que o artigo põe contra a variação mal amostrada é uma "long-term variability" (legenda da Figura 4, p. 8), não um ciclo; o ciclo é hipótese à parte, que a ficha pede para não afirmar.

No kit.json não houve correção de conteúdo: título, alternativos, linha fina, meta-descrição, manchete e meta-texto conferem com a fonte e mantêm a cautela sobre o ciclo. Só a contagem gravada mudou (seo.contagem_palavras de 825 para 828). Em editorial.json, estimativa_palavras passou de 6.083 para 6.085, o número do validador depois das correções do texto longo. As tags (30, em maiúsculas) são idênticas em editorial.json e kit.json; fonte.json tem veiculo_curto e licenca_curta publicáveis; os 11 créditos trazem autores, ano, arXiv com estágio de preprint e licença CC BY 4.0; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina ou anotação de trabalho.

### Alterado por último sem nova conferência

Nada. As últimas mudanças de texto são as desta seção, cada uma conferida contra o PDF; depois delas só mudaram as contagens gravadas e a pendência 10 da seção 4.

Estado final: reportagem com 6.085 palavras, 47 parágrafos e 11 figuras; postagem com 828 palavras e 18 parágrafos no corpo, 848 contando corpo, intertítulo, linha da revista e "Saiba mais"; validar.py fonte, figuras, materia, editorial, kit e post: os seis APROVADOS, sem erro nem aviso.

Revisão final da edição (16 de dezembro de 2026; achados confirmados pelos verificadores, cada problema aplicado uma vez): (1) post-blog.md, parágrafo 4: "Pelas nossas contas, o planeta TRAPPIST-1 e encobre 0,5% do disco; a Terra diante do Sol, menos de 0,01%" → "Pelas contas da reportagem, o planeta TRAPPIST-1 e encobre 0,5% do disco; a Terra diante do Sol, nem 0,01%". Motivo: conta da redação vai em terceira pessoa (regra Contas da SKILL). "O planeta" fica, como na correção 1 desta seção, e "nem" diz o mesmo que "menos de" sem mudar a contagem (0,07079² = 0,501%, Tabela 4, p. 6; Terra diante do Sol, 0,0084%, seção 5). A variante que trocava "passam diante da estrela" por "cruzam a estrela" não foi usada, porque "nem" já compensa a palavra. (2) post-blog.md, parágrafo 10: "Parece pouco, mas é umas dez vezes a variação do Sol" → "Pelas contas da reportagem, é umas dez vezes a variação do Sol"; "a estrela tinha recuperado parte do brilho" → "a estrela recuperara parte do brilho". Motivo: as duas comparações são da redação, não do artigo (pendência 10), e iam sem marca (1,0681% ÷ 0,501% = 2,1, p. 8 e Tabela 4; variação solar da ordem de 0,1%, contexto externo da seção 3). (3) post-blog.md, parágrafo 16: "escreveram os autores no artigo. Outras anãs vermelhas têm ciclos de vários anos, em média perto de 7, e os 4,2 anos do Hubble cobririam só um pedaço" → "escreveram os autores no artigo, sem poder confirmá-lo com nove visitas. Ciclos relatados em várias anãs vermelhas duram em média perto de 7 anos; o Hubble cobriu 4,2". Motivo: a citação cortava a ressalva da mesma frase do resumo ("although the sparse temporal sampling does not allow us to confirm cyclic behavior or determine its period", p. 1; conclusão 4, p. 18). Também generalizava a seção 5.2.3 ("reported for several mid-to-late M dwarfs", "an average of approximately 7 years", p. 15); o parágrafo segue com 42 palavras. (4) kit.json, meta_texto.paragrafos[1]: "essa oscilação, maior que a sombra de qualquer um dos sete planetas, atrapalha" → "essa oscilação, que pelas contas da reportagem supera a sombra de qualquer um dos sete planetas, atrapalha" (de 30 para 34 palavras). Motivo: o artigo não faz a comparação, que é conta da redação (maior sombra, a de g, 0,08692² = 0,756%, Tabela 4, p. 6, contra 1,0681%, p. 8). Das duas marcas propostas ficou "pelas contas da reportagem", a da regra e da coordenação, e não "pelas contas do Space Today". (5) editorial.json, chamada_redes: "🪐 A oscilação supera a sombra de qualquer um dos sete planetas e complica a busca por atmosferas." → "🪐 A oscilação, que pelas contas da reportagem supera a sombra de qualquer um dos sete planetas, complica a busca por atmosferas.". Motivo: a mesma conta sem marca, agora com a marca do meta-texto. Para a chamada caber nos 340 caracteres da convenção (326 → 340), saiu "#StellarActivity", que repetia "#AtividadeEstelar"; ficam quatro hashtags. A correção proposta pelo achado, tirar a comparação, não foi usada: a coordenação mandou marcar a conta em cada arquivo em que ela aparece (postagem, meta-texto e chamada). (6) figuras.json, fig06, legenda_pt: de 131 para 100 palavras, dentro da convenção de 40 a 100 do formatos.md e do pedido de legenda concisa do prompt 01 (6.1). Ficam as quatro explicações, os dois picos perto de 1,25 e 1,5 micrômetro e o máximo da curva cinza perto de 1,35 micrômetro (legenda da Figure 6, p. 11; seções 4.5 e 4.6, pp. 11 e 12). O fim "muito abaixo do observado nos picos" preserva as correções 10 e 16 da seção 2; o arquivo foi regravado com recuo de 2 espaços e quebra de linha no fim. (7) kit.json, seo.alternativos[0]: "a ‘lâmpada’ dos sete planetas" → "a 'lâmpada' dos sete planetas", aspas simples retas como no título SEO (formatos.md §9), por decisão da coordenação. Nenhuma contagem gravada mudou: o corpo da postagem segue com 828 palavras em 18 parágrafos (seo.contagem_palavras e seo.contagem_paragrafos mantidos) e a reportagem com 6.085 palavras (estimativa_palavras mantida).

Estado final: reportagem com 6.085 palavras, 47 parágrafos e 11 figuras; postagem com 828 palavras e 18 parágrafos no corpo, 848 contando corpo, intertítulo, linha da revista e "Saiba mais"; validar.py fonte, figuras, materia, editorial, kit e post: os seis APROVADOS, sem erro nem aviso; confere_edicao.py sem erro.
