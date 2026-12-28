# VERIFICAÇÃO: matéria 01 (máquinas do tempo e cordas cósmicas) · matéria avulsa de 28 de dezembro de 2026

Checagem da apuração feita em 28 de dezembro de 2026 contra o PDF do arXiv (2612.10509, versão 2), lido por inteiro, o registro do arXiv e as reportagens do ScienceAlert e do Futurism. "p. N" é a página do PDF.

## 1. Quanto foi conferido

- As 7 páginas do preprint, com as 19 equações vistas na página; autoria, datas, versão e licença no registro do arXiv.
- As cinco falas do autor, contra o texto do ScienceAlert.
- As equações 3, 4, 7 a 14, 16 e 19 foram conferidas à mão ou por cálculo numérico. O tensor de energia (eqs. 16 a 19) não foi deduzido de novo a partir da métrica.
- Este relatório cobre a fonte e a apuração. A reportagem, a postagem e o kit receberam depois as correções das críticas internas, listadas na seção 2. As legendas não passaram por esta etapa.

## 2. Correções (como estava → como ficou)

Correções de fato aplicadas à reportagem e à postagem depois das críticas:

- Relógios do GPS: "soma de dois efeitos" → saldo de efeitos opostos (a velocidade atrasa, a gravidade mais fraca adianta).
- Conta das voltas: "quem circula" → "um raio de luz que circula", com o aviso de que 1,6, −4,7 e −12,6 são valores-limite (a eq. 8 vale para a luz).
- Citação da corda estática: ganhou a premissa do artigo (se ainda restar densidade de energia na fase tardia, p. 5) e a mesma tradução nas duas peças.
- Festa de Hawking: saíram "há mais de 13 bilhões de anos", que não está na fonte, a explicação da festa vazia pelo modelo, "a noite inteira" e a intenção atribuída a Hawking.
- Inclinação dos cones: o texto agora avisa que, no modelo, a torção pesa mais longe do eixo, ao contrário do espaguete e dos corpos comuns.
- Freio: apresentado como hipótese já no parágrafo em que aparece, na reportagem e na postagem.
- Fecho da reportagem: detectar uma corda cósmica não provaria que houve máquina do tempo.
- Postagem: "feita só de matéria em rotação" → "formada por um cilindro em rotação" (o modelo exige matéria exótica); incluída a condição "quase à velocidade da luz"; a marca nas ondas gravitacionais viria da freada, é sugestão do autor em entrevista e não foi calculada; o NANOGrav tem evidências, de 2023.
- Atribuições ao ScienceAlert acrescentadas: cenário de nascimento, dúvida sobre as condições do universo jovem e, na postagem, espaguete e buraco negro giratório.

Orientações para as peças:

1. As voltas ao passado ficam fora da fronteira (r > r_ctc), não dentro do cilindro (p. 3).
2. Escrever "o autor calcula energia negativa na zona das voltas", sem "só ali" (p. 4; ver seção 4).
3. "Espalhadas pelo universo" é linguagem da imprensa, não resultado do artigo.
4. A comparação "mais fina que um fóton", do Futurism, fica de fora; o artigo fala em ordem do comprimento de Planck (p. 1).
5. A fala do relógio de pulso depende de uma condição: um observador hipotético, ultrarrelativístico, girando contra o cilindro. O texto em volta precisa trazê-la.
6. A fala sobre limpar o paradoxo traz “na prática” (“effectively”), como no original; a ressalva não pode ser cortada.

## 3. Contexto externo mantido (não está na fonte)

Itens de conhecimento geral, sem consulta a fonte externa nesta etapa.

- Confiança alta: relatividade geral em 1915; proposta das cordas cósmicas por Kibble em 1976; Gravity Probe B, resultado de 2011, cerca de 37 milésimos de segundo de arco por ano, com previsão de 39,2; relógios do GPS adiantados cerca de 38 microssegundos por dia; festa de Hawking para viajantes do tempo em 28 de junho de 2009.
- Confiança média: universo de Gödel ligado aos 70 anos de Einstein; lançamento do LISA em meados da década de 2030, data sujeita a mudança.
- Estão nas referências do preprint: Lanczos (1924), van Stockum (1937), Gödel (1949), Tipler (1974), Gott (1991), Hawking (1992) e NANOGrav (2023) (p. 7).

## 4. Pendências para o editor humano

As três primeiras são leituras da redação, sem confirmação de especialista. Não entram na reportagem como fato e servem de pergunta ao autor.

1. **Energia negativa "exclusivamente" na zona das voltas.** É o que diz o resumo (p. 1). Na eq. 16 (p. 4), o primeiro termo muda de sinal em a²r²e^(−αt) = 3/4, ou seja, em cerca de 0,866 do raio da fronteira. O segundo termo é sempre negativo e antecipa a mudança. Logo, há energia negativa também um pouco antes da fronteira; com α grande diante de a, a conta pode dar negativo até no eixo. A afirmação de que ela é negativa na zona das voltas se mantém.
2. **Dois limiares para a volta ao passado.** As eqs. 7 e 8 (p. 3) usam r no lugar do radical completo da eq. 9 (p. 4), o que só é exato em t = 0. Por isso a eq. 8 exige r > e^(αt)/a, e a eq. 4, r > e^(αt/2)/a. Em αt = 1, são 2,718/a e 1,649/a. Com o radical completo, a condição volta a ser a da eq. 4. A conta das voltas só deve ser usada para o início.
3. **Assinatura da métrica.** O determinante do bloco (t, φ) da eq. 1 (p. 2) é −r²[1 − a²r²E(1 − E)], com E = e^(−αt). Como E(1 − E) vale no máximo 1/4, ele troca de sinal em algum intervalo de t > 0 sempre que r > 2/a. Nesse intervalo a métrica deixa de ter a assinatura de um espaço-tempo e o radical da eq. 9 fica imaginário. O trecho cai dentro da zona das voltas. Vale perguntar ao autor como interpreta essa região.
4. **Corda de "massa positiva" com r0·b1 = 1.** A eq. 19 (p. 5) dá zero nesse caso; positiva, só acima de 1.
5. Não há opinião de cientista independente nas fontes. Convém ouvir um especialista em relatividade geral.

## 5. Contas refeitas

Contas da redação, em Python; a identidade do determinante foi testada em 2.000 sorteios de valores.

- Tempo para a fronteira dobrar: e^(αt/2) = 2 dá t = 2·ln 2/α ≈ 1,386/α. Confere com 1,39/α.
- Mudança de hora por volta, no início, em unidades de 1/a (com c = 1): r = 1 dá 0; r = 1,5 dá −4,71; r = 2 dá −12,57; r = 3 dá −37,70.
- Mudança de sinal do primeiro termo da eq. 16: √(3/4) = 0,866 da fronteira. Exemplo com a = r0 = α = 1, b1 = 0,2 e t = 0: +0,20 em r = 0,8; −0,27 em r = 0,87; −1,24 na fronteira.
- Trecho sem assinatura de espaço-tempo: para r = 3/a, de αt ≈ 0,136 a 2,061; a fronteira só alcança esse raio em αt ≈ 2,197. Para r = 2/a, o determinante apenas toca o zero, em αt ≈ 0,693.
- Fator 1 − 1/√(r0·b1) da eq. 19: −1 para 0,25; 0 para 1; +0,5 para 4.

## 6. Figuras

- O preprint não tem figuras (n_figuras = 0) e sua licença é CC BY-NC-ND 4.0.
- As imagens da matéria são infográficos do Space Today e fotos de acervo, com crédito em cada legenda. Créditos e licenças das cinco fotos foram conferidos nas páginas de acervo. A imagem da Gravity Probe B tem só 555 px de largura: não ampliar no vídeo.
- Não foi achada foto livre de Gödel com Einstein; entrou o túmulo de Gödel em Princeton.
- Nos gráficos da fronteira e da mudança de hora, os eixos vão em unidades de 1/a e αt, com a indicação de conta da redação. O artigo não permite usar segundos, quilômetros ou anos.

## 7. Rodadas finais

Leitura cruzada da reportagem, do roteiro de vídeo e do roteiro de podcast, em 28 de dezembro de 2026.

- Fala sobre limpar o paradoxo: todas as peças usam a mesma tradução, com o “na prática” do original (“effectively”).
- Cones de luz: “na direção do giro” → “para o lado contrário ao do giro”, conforme as eqs. 7 e 8 e o infográfico.
- LISA: gênero igualado no feminino nas três peças.
- Contas repetidas entre as peças (Gravity Probe B, recuo por volta, dobras da fronteira) refeitas e coerentes. As "etapas" da reportagem (queda a 1/e) e as "dobras" dos roteiros são medidas diferentes: dez etapas dão cerca de 150 vezes; dez dobras, 1.024.
- Posição da zona das voltas, sentido da contramão, freio posto à mão, falta de revisão e ausência de detecção: iguais nas três peças.
- Reportagem, pelo validador: 4715 palavras, 41 parágrafos, 10 figuras.

Estado final: reportagem com 4715 palavras em 41 parágrafos e 10 figuras; postagem com 828 palavras em 18 parágrafos; todos os validadores aprovados. Seguem abertas as pendências da seção 4.

## 8. Roteiros refeitos a pedido do editor

Em 28 de dezembro de 2026, o roteiro de vídeo foi reescrito: começa pela viagem ao futuro e ao passado e põe as cordas cósmicas, as fissuras do espaço-tempo, no centro. As notas anteriores sobre o roteiro de vídeo valem para a primeira versão. No modelo, a volta ao passado existe enquanto a corda se forma girando; a corda pronta não é máquina do tempo, e o roteiro diz isso. Entrou a animação `cena13.html`.

No mesmo dia, o roteiro de podcast foi reescrito na mesma linha (3.498 palavras faladas, cerca de 25 minutos a 140 por minuto). As notas anteriores sobre ele também valem para a primeira versão. São de conhecimento geral, sem conferência em fonte nova: a estada de Scott Kelly na Estação Espacial (2015 a 2016) e a diferença de tempo para o irmão gêmeo, menor que um centésimo de segundo.
