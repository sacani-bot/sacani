# Dossiê: o Aglomerado Duplo de Perseu

Siglas de fonte: **[AL]** = Al e outros, MNRAS 554(2), stag2280, lido na versão arXiv 2611.27262v1 (página do PDF). **[CAI]** = Cai e outros, arXiv 2612.37021v1 (página do PDF). **[TAS]** = Taşdemir e outros, arXiv 2601.16252 (só resumo e trechos lidos). **[CONTA]** = conta da redação, a marcar "pelas contas da reportagem". **[CONTEXTO]** = conhecimento geral, fora das fontes.

## 1. Fato central em uma frase

As medidas de posição, velocidade e massa indicam que NGC 869 e NGC 884, o Aglomerado Duplo de Perseu, não estão presos um ao outro pela gravidade: a chance de estarem ligados sai em cerca de 0,8%, e as simulações os levam a cerca de 1 quiloparsec (uns 3.300 anos-luz) de distância em 100 milhões de anos. É inferência de conta e modelo; ninguém viu a separação aumentar.

**Estágio de publicação**
- [AL]: publicado em 26/11/2026 (registro Crossref), revisado por pares. O PDF lido é o do arXiv, enviado em 20/11/2026; o texto final da revista não foi comparado linha a linha.
- [CAI]: "Received 2 August, 2026; Accepted 21 December, 2026" (p. 1). O registro do arXiv confirma: "accepted for publication in A&A". Chamar de **aceito pela Astronomy & Astrophysics, ainda sem volume nem páginas**; não chamar de "sem revisão".

## 2. Inventário de dados

### 2.1 A pergunta [AL p. 1-2]
- h e χ Persei: "the only known double cluster before the Gaia era". Ficam entre Perseu e Cassiopeia, no braço espiral de Perseu.
- População de estrelas maciças evoluídas: supergigantes vermelhas, gigantes B e anãs B jovens (p. 1).
- Aglomerado binário, na definição usada: par com posição 3D e velocidade parecidas, ligado pela gravidade e, muitas vezes, supostamente da mesma idade (p. 1).
- Dúvida antiga: Wang e outros (2024) defendem origem comum e par ligado; Uribe e outros (2002) sugeriram caminho de ruptura (p. 1). Dalessandro e outros (2021) acharam um grupo primordial de sete aglomerados que se movem juntos, LISCA I, que inclui o par; aqueles autores disseram que o grupo poderia estar se fundindo (p. 2).
- Hipótese alternativa: dois aglomerados nascidos no mesmo complexo, sem formar binário (p. 2).

### 2.2 Os dados [AL p. 2-3]
- Gaia DR3: posição, paralaxe, movimento próprio e brilho; círculo de 2 graus de raio em torno de cada aglomerado; 114.439 e 113.094 fontes após o corte de qualidade.
- Imagens próprias em cinco filtros (UBVRI), no Observatório de Sierra San Pedro Mártir, México: NGC 869 em 5/2/2016 (telescópio de 0,84 m); NGC 884 em 17/9/2010 (1,5 m). Fotometria "nova" no sentido de inédita, feita com imagens de 2010 e 2016.
- Velocidades radiais: levantamento LAMOST (espectroscopia multiobjeto). O artigo não diz que o telescópio é chinês; [CAI p. 17] diz que é instalação nacional da China.

### 2.3 Quem pertence a cada aglomerado [AL p. 4-5]
- Algoritmo HDBSCAN em cinco dimensões (duas posições, dois movimentos próprios, paralaxe). Para leigo: procura adensamentos de estrelas que estão perto e andam juntas.
- **830** membros prováveis em NGC 869 e **644** em NGC 884, com probabilidade acima de 0,75. Lista idêntica com tamanho mínimo de grupo de 40 a 100; com 30, caem para 729 e 578; com 10 e 20, os aglomerados se fragmentam.
- Podem existir membros de fora do raio-limite não incluídos (p. 4).
- Raio-limite: 80 ± 1 e 59 ± 2 minutos de arco (58 ± 1 e 43 ± 1 pc); raio de maré: 73 ± 4 e 60 ± 5 pc (p. 5-6).

### 2.4 Idade e distância [AL p. 7-12]
- 12 ± 1 milhões de anos para os dois; distância 2,29 ± 0,23 e 2,29 ± 0,22 kpc, cerca de 7.500 anos-luz [CONTA: 2.290 × 3,2616 = 7.469].
- A paralaxe dá distância maior: 2.466 ± 6 e 2.497 ± 10 pc (p. 6). Os autores preferem a fotométrica; a escolha muda pouco a conta da ligação (p. 16).
- Metalicidade adotada: [Fe/H] = −0,30 ± 0,10, ou seja, menos metais que o Sol. Com metalicidade solar, as idades iriam a cerca de 15,8 e 13,1 milhões (p. 11).
- Idades na literatura: de 11 a 20 milhões de anos, aproximadamente (p. 11). A incerteza de 1 milhão é estatística; binárias, rotação e modelo ficam de fora (p. 9).

### 2.5 Movimento interno [AL p. 13]
- NGC 884 se expande de forma mais forte e coerente: inclinações de 0,070 ± 0,005 e 0,081 ± 0,009 por milhão de anos, contra 0,021 ± 0,005 e 0,028 ± 0,009 em NGC 869. Muito espalhamento nos dois.
- Velocidades para fora em NGC 884 abaixo de 1 km/s: expansão "gradual rather than rapid" (p. 20).
- Interpretação: núcleo relativamente ligado dentro de um halo em expansão, provavelmente pela perda do gás que sobrou da formação (p. 13).
- Não confundir: expansão **de cada aglomerado** é uma coisa; afastamento **entre** eles é outra.

### 2.6 Velocidade radial: o ponto fraco [AL p. 14-15]
- Amostra final: **108** estrelas em NGC 869 e **71** em NGC 884.
- Média: −43,9 (+1,3/−1,2) e −38,0 (+1,3/−1,4) km/s. O sinal negativo quer dizer que os dois se aproximam de nós. Diferença: 5,9 km/s [CONTA].
- Pela mediana: −44,97 e −37,78 km/s, coerentes.
- Dispersão larga: 10,81 e 9,46 km/s (fig. 13), contra 1,2 a 1,5 km/s no plano do céu.
- Não identificaram nem retiraram binárias espectroscópicas, que podem alargar a distribuição e aumentar a incerteza (p. 14).
- Medidas anteriores [AL p. 15]: Taşdemir e outros, −38,2 ± 3,2 e −40,2 ± 3,0 km/s (8 estrelas ao todo); Zhang e outros, também com LAMOST, −44,5 ± 8,5 (41 estrelas) e −37,6 ± 10,6 (32), de acordo com [AL]. Zhang usa o mesmo levantamento: não é confirmação por outro instrumento.

### 2.7 A massa [AL p. 16]
- Só com as estrelas vistas: 2.500 ± 109 e 1.900 ± 88 massas solares.
- Celli e outros (2024): 3.678 e 2.293.
- Corrigida pelas estrelas fracas não vistas, com uma função de massa de Chabrier: **6.409** (+224/−200) e **4.547** (+110/−91). Soma: **10.956**, cerca de 11 mil [CONTA].
- Para leigo: contam as estrelas brilhantes, sabem em que proporção costumam nascer as fracas e completam o resto. Abaixo de cerca de 1,5 massa solar a contagem despenca. As margens são formais e não cobrem erros sistemáticos.

### 2.8 A conta da ligação [AL p. 16]
- Compararam a velocidade relativa com a de escape, tratando cada aglomerado como um ponto. 10.000 sorteios dentro das margens de erro.
- Probabilidade de estar ligado: **cerca de 0,8%**.
- Com a diferença de velocidade radial reduzida em 1 sigma, a favor da ligação: **cerca de 3,4%**.
- Massa para 50% de chance: **(2,6 ± 1,2) × 10⁵**, ou 260 mil com margem de 120 mil massas solares; cerca de 24 vezes a do par.
- Velocidade ao longo da linha entre os centros: 3,8 ± 4,0 km/s; afastando-se com probabilidade de **cerca de 85%**. Logo, "não ligados" é bem mais firme que "já se afastando agora".
- [CONTA], valores centrais da tabela 6: separação de uns 32 pc (105 anos-luz), velocidade relativa de 7,3 km/s, escape de 1,7 km/s. A profundidade é mal conhecida: a separação é só ordem de grandeza.

### 2.9 As simulações [AL p. 17-19]
- 50 simulações estrela a estrela, até 1 bilhão de anos, com as massas de Celli e cerca de 13 mil partículas, evolução estelar e gravidade da Galáxia. Todas as estrelas supostas simples; aglomerados supostos em equilíbrio no início.
- 500 simulações simplificadas, com duas partículas, uma por aglomerado, e as massas corrigidas. O modelo completo exigiria mais de 30 mil partículas.
- Separação cresce rápido nos primeiros ~100 milhões de anos, até aproximadamente 1 kpc, e segue crescendo com oscilações. Lido na figura 17 (aproximado): medianas perto de 4 a 5 kpc em 1 bilhão de anos, com leque largo.
- Metade das estrelas ligadas: NGC 869 chega lá em ~500 milhões de anos; NGC 884, em ~750 milhões. São limites superiores dentro das hipóteses, não previsões precisas (p. 19-20).
- Os aglomerados cruzam o plano da Galáxia, com amplitude vertical de 150 a 200 pc; essas passagens arrancam estrelas (p. 19).

### 2.10 O segundo trabalho [CAI]
- Yufei Cai, Qingshun Hu, Yu Dai, Yuting Li, Mingfeng Qin, Yangping Luo e Yuqi Sun; Universidade Normal da China Ocidental, Universidade de Bordeaux e Universidade Nankai (p. 1). Usa também o Gaia DR3: equipe independente, dados em parte comuns.
- Não impôs fronteira entre os aglomerados. 1.328 e 798 candidatos com probabilidade ≥ 0,8; **333** aparecem nas duas listas (p. 4). Depois de repartidas: 1.166 e 627 membros (p. 5).
- Teste decisivo: em campos simulados, a média foi de 357,4 estrelas comuns, com intervalo de 95% de 0 a 1.225. As 333 cabem no acaso (p. 22). Não há excesso que prove um envelope físico compartilhado.
- Origem das 333 "remains an open question": troca de estrelas, formação no filamento de gás entre os núcleos ou captura por maré (p. 14).
- Idades 14 ± 1 e 12 ± 1 milhões; metalicidade −0,07, quase solar (p. 7).
- Massas: 5.420,7 e 3.377,7 massas solares; separação 3D de 34,39 ± 7,96 pc (p. 20), uns 112 anos-luz [CONTA].
- NGC 869: núcleo denso (0,83 pc) e halo difuso. NGC 884: perfil mais regular, núcleo de 4,43 ± 1,25 pc (p. 7).
- Binárias: 63,72% ± 1,32% e 51,52% ± 1,97% (p. 14), sinal de que as binárias não são detalhe na medida de velocidade.
- Velocidade relativa 3D: **1,81 ± 1,16 km/s**; escape: ≈ **1,48 ± 0,17 km/s**. O valor central passa do escape, mas os dois são comparáveis dentro da margem. Com os estudos anteriores, "points toward a highly likely unbound configuration" (p. 15).
- Período orbital de 201,4 ± 69,9 milhões de anos, calculado **supondo** o par ligado: hipotético (p. 15).

### 2.11 Terceiro trabalho, para situar a disputa [TAS]
- Aceito na Research in Astronomy and Astrophysics. Idades em torno de 20 milhões de anos (log t = 7,31 e 7,30). Também conclui que o par **não está ligado hoje**, mas as órbitas calculadas levam a uma aproximação, com mínimo de cerca de 26 pc, nos próximos 11 milhões de anos: possível interação futura. [CAI p. 2] cita o mesmo resultado.

## 3. Citações possíveis (original e tradução)

1. "These results indicate that the system is not currently gravitationally bound and does not constitute a binary cluster." [AL p. 1] — "Esses resultados indicam que o sistema não está atualmente ligado pela gravidade e não constitui um aglomerado binário."
2. "Despite extensive observational and theoretical efforts for more than one century, the true dynamical nature of h and χ Persei remains debated." [AL p. 1] — "Apesar de amplos esforços observacionais e teóricos por mais de um século, a verdadeira natureza dinâmica de h e χ Persei continua em debate."
3. "However, the question of whether they are gravitationally bound or not is still open to discussion." [AL p. 1] — "No entanto, a questão de saber se eles estão ou não ligados pela gravidade continua aberta à discussão."
4. "Thus, a conservative 1σ reduction of the RV difference does not alter the conclusion that the Double Cluster is presently unlikely to be gravitationally bound." [AL p. 16] — "Assim, uma redução conservadora de 1σ na diferença de velocidade radial não altera a conclusão de que é improvável que o Aglomerado Duplo esteja hoje ligado pela gravidade."
5. "We did not explicitly identify or remove spectroscopic binaries." [AL p. 14] — "Não identificamos nem removemos explicitamente as binárias espectroscópicas."
6. "However, these simulations constrain the evolution of the system from its present-day state and cannot determine whether the two clusters were gravitationally bound in the past." [AL p. 20] — "No entanto, essas simulações restringem a evolução do sistema a partir do estado atual e não podem determinar se os dois aglomerados estiveram ligados pela gravidade no passado."
7. "Their similarity nevertheless remains consistent with a common origin within the same larger star-forming environment." [AL p. 20] — "A semelhança entre eles, ainda assim, continua compatível com uma origem comum no mesmo ambiente maior de formação de estrelas."
8. "The physical origin of these 333 shared members remains an open question." [CAI p. 14] — "A origem física desses 333 membros compartilhados continua sendo uma questão em aberto."
9. "there is no statistically significant excess to prove a physically shared stellar envelope" [CAI p. 22] — "não há excesso estatisticamente significativo que prove um envelope estelar fisicamente compartilhado"
10. "Yet a shared origin does not preclude divergent fates." [CAI p. 14] — "Mas uma origem compartilhada não impede destinos divergentes."

## 4. Ressalvas e limitações

- Resultado de inferência: velocidades de hoje, massas estimadas e modelo da Galáxia [AL p. 16-19].
- A probabilidade de 0,8% trata os aglomerados como pontos e só propaga as incertezas incluídas; correlações entre medidas do Gaia ficaram de fora (p. 15-16).
- Os autores **não determinam** se o par já foi ligado (p. 20).
- Simulações sem estrelas binárias e com equilíbrio inicial, embora se observe expansão (p. 18, 20).
- Separação tridimensional sensível à profundidade, difícil de medir a essa distância.

### Divergências entre as fontes

| Item | [AL] | [CAI] |
|---|---|---|
| Idade NGC 869 / NGC 884 (milhões de anos) | 12 ± 1 / 12 ± 1 | 14 ± 1 / 12 ± 1 |
| Membros | 830 / 644 | 1.166 / 627 |
| Massa (Sóis) | 6.409 / 4.547 | 5.421 / 3.378 |
| Metalicidade [Fe/H] | −0,30 (adotada) | −0,07 (ajustada) |
| Velocidade radial (km/s) | −43,9 / −38,0 | −41,04 / −42,69 |
| Estrelas com velocidade radial | 108 / 71 | 157 / 61 |
| Expansão interna | clara em NGC 884, fraca em NGC 869 | nenhum sinal radial conclusivo na média |
| Nome dado ao par | "não constitui" aglomerado binário | "binary cluster", mas "altamente provável" que não esteja ligado |

**A divergência mais importante, que o podcast não conta.** Em [CAI] a diferença de velocidade radial é de só 1,65 km/s e com o **sinal trocado** [CONTA]. O teste de [AL] que elevou a chance a 3,4% reduz a diferença de 5,9 para cerca de 4 km/s [CONTA: incerteza combinada de ~1,9]; não chega ao valor de [CAI]. Portanto, os 0,8% dependem das velocidades de [AL]. [CAI] não calcula probabilidade de ligação; não inventar uma. Os dois trabalhos apontam para um par não ligado, com folga muito diferente. [AL] não discute os números de [CAI], que saíram depois.

- Dentro de [AL]: o resumo diz separação "exceeding 1 kpc" nos primeiros 100 milhões de anos; o corpo diz "approximately 1 kpc" (p. 19), e a curva mediana da figura 17 fica perto de 0,9 kpc nesse ponto. Escrever "cerca de 1 quiloparsec".
- Dentro de [CAI]: as conclusões falam em frações de binárias "similar" (p. 16), mas o corpo dá 64% contra 52% e trata a diferença como robusta (p. 14).
- Podcast: "certo" nos números principais; "mais de 3.000 anos-luz" corresponde a ~1 kpc. "Uns 60 anos-luz no céu" bate com 18 a 19 pc de [CAI p. 2 e 7]; com a distância de [AL], dá uns 53 [CONTA].

### O que ainda é plano
- [CAI p. 16]: astrometria mais precisa do Gaia DR4, mais espectros e simulações dedicadas com a maré mútua. Nada disso foi feito nesses trabalhos.
- [AL] não lista observações futuras. Dizer que mais velocidades radiais decidiriam a questão é inferência da redação.

## 5. Mapa de contexto

- [CONTEXTO, alto] Aglomerado aberto: grupo de estrelas nascidas da mesma nuvem, no disco da Galáxia; a maioria se dispersa com o tempo.
- [CONTEXTO, alto] Estrelas azuis e maciças vivem pouco; por isso, a presença delas e de supergigantes vermelhas denuncia juventude.
- [CONTEXTO, alto] O Sol tem cerca de 4,6 bilhões de anos: com 12 milhões, os aglomerados têm perto de 0,26% dessa idade [CONTA].
- [CONTEXTO, alto] Dinossauros não avianos sumiram há 66 milhões de anos, antes de essas estrelas nascerem.
- [CONTEXTO, alto] Uma volta do Sol na Galáxia leva de 220 a 250 milhões de anos: 100 milhões são menos de meia volta.
- [CONTEXTO, alto] Velocidade radial vem do deslocamento das linhas do espectro (efeito Doppler); movimento próprio é o deslocamento no plano do céu.
- [CONTEXTO, alto] Velocidade de escape da superfície da Terra: 11,2 km/s. A do par é muito menor porque a distância entre eles é enorme.

## 6. Lacunas para o leitor leigo

- Por que não basta estarem lado a lado? FONTE: vizinhança e semelhança indicam berço comum, não ligação [AL p. 1-2].
- Como estrelas duplas atrapalham? CONTEXTO: a estrela gira em torno da companheira e parte da velocidade medida é dessa órbita, não do aglomerado. FONTE: podem alargar a distribuição [AL p. 14].
- Por que 1 km/s importa? CONTA: 1 km/s equivale a cerca de 1 pc por milhão de anos; em 100 milhões, uns 100 pc, se nada mais agisse. FONTE: o cisalhamento da Galáxia provavelmente amplia a separação [AL p. 19].
- "Afastar-se" quer dizer que vão sumir do céu? Não confirmado; não afirmar aparência futura.
- Colisão? Nenhuma das fontes prevê choque de estrelas; [TAS] fala em possível interação.
- Conclusões de Wang e outros (2024): só pela citação de [AL]; artigo não lido.

## 7. Analogias e cenas de abertura

- Duas pessoas criadas na mesma casa que hoje caminham para lados diferentes: parentesco não é casamento.
- Bola jogada para cima: volta ou não conforme a velocidade e a massa que a puxa (ideia usada também no podcast; reescrever com palavras próprias).
- Balança: 11 mil Sóis num prato, 260 mil no outro.
- 333 pessoas no meio de duas multidões vistas de longe: não dá para dizer de que grupo vieram (também no podcast).
- Abertura possível: por mais de um século, a pergunta sobre a natureza do par ficou em aberto [AL p. 1].

## 8. Inventário visual (ilustrações geradas, sem texto na imagem)

1. Capa: dois aglomerados jovens, lado a lado, estrelas azuis e algumas supergigantes vermelhas; muitas estrelas, NGC 869 um pouco mais rico.
2. Berço: nuvem molecular com dois focos de formação de estrelas. Legenda: cena imaginada do passado; a origem comum é a hipótese favorecida.
3. Região entre os dois, com estrelas misturadas. Legenda: a sobreposição pode ser só na linha de visada.
4. Futuro: os aglomerados bem separados no disco da Galáxia, já esgarçados. Legenda: cena imaginada a partir das simulações.
- Proibido: colisão, ponte de gás brilhante hoje, estrelas se chocando, rótulos.
- Figuras das fontes que ajudam a orientar, sem reprodução: [AL] figs. 13 (velocidades), 15 (conta da ligação), 16 (dissolução) e 17 (separação); [CAI] figs. 3 e 5 (membros comuns e mapa).

## 9. Alertas para a redação

- Título e texto: "não formam um par ligado, segundo as contas". Evitar "provado", "confirmado" e "astrônomos viram os aglomerados se afastar".
- "Pode não ser um par" vale para a ligação gravitacional; os dois são vizinhos e provavelmente têm origem comum.
- Não escrever que os dois estudos "confirmam" um ao outro: concordam na origem comum e na ligação improvável, divergem nas velocidades, na idade, na metalicidade e na expansão interna.
- Usar "aceito pela Astronomy & Astrophysics" para [CAI].
- Não dar instruções de observação; uma frase de localização basta.
- Não há falas de entrevista: as citações são dos artigos.
