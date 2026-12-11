# VERIFICAÇÃO — matéria 08 (o tempo em camadas de Ross 458c) · edição de 10 de dezembro de 2026

Checagem feita em 11 de dezembro de 2026 contra o artigo completo de Bull et al., versão 1 do arXiv (arXiv:2612.12190v1, 30 páginas, aceito para publicação no The Astronomical Journal), incluindo tabelas, eixos e rótulos das 16 figuras abertas uma a uma; "p. N" é a página do PDF, que coincide com a numeração impressa; "§N" é o N-ésimo parágrafo de texto da matéria corrigida (os marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações conferidas (números, unidades e incertezas, datas e horários, nomes e afiliações, instrumentos, atribuições, relações de causa e efeito e as 14 citações diretas, todas traduções fiéis de frases existentes no artigo, pp. 1, 2, 3, 17, 21, 22 e 23).
- figuras.json: 16 legendas, cerca de 95 afirmações, cada uma comparada com a legenda original e com a imagem; 16 créditos e 16 textos alternativos.
- editorial.json e fonte.json: cerca de 40 afirmações (título, linha fina, chamada, tags, autores, afiliações, identificadores, estágio, licença).
- Saldo: 13 erros ou imprecisões corrigidos (9 na matéria, 4 nas legendas), 4 suavizações, 16 acréscimos de completude, 3 trechos curtos de contexto externo acrescentados, 1 correção de metadado. O antigo parágrafo da idade e das propriedades físicas foi dividido em dois (§6 e §7) para acomodar os acréscimos.
- Validadores, depois das correções: materia APROVADO (5.865 palavras, 45 parágrafos, 16 figuras no texto, 0 erro, 0 aviso); editorial APROVADO (0 erro, 0 aviso); figuras APROVADO (16 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §2. Estava: "O grupo encontrou variações de brilho em todo o intervalo observado, de 0,6 a 5,3 micrômetros". Ficou: "O instrumento registrou a luz de 0,6 a 5,3 micrômetros, e o grupo encontrou variações de brilho em todo o espectro analisado". Motivo: as curvas de luz foram montadas só entre 0,8 e 5,0 micrômetros, com as bordas da cobertura omitidas (p. 4); o resumo fala em variabilidade em todo o espectro dentro da cobertura (p. 1).
2. §4. Estava: "Ocupam, como define o artigo, a faixa entre as estrelas de menor massa e os planetas de maior massa, algo como 13 a 75 ou 80 massas de Júpiter." Ficou: "Ocupam, nas palavras do artigo, a faixa de massa entre as estrelas menos massivas e os planetas mais massivos; pelos limites mais usados na área, algo como 13 a 75 ou 80 massas de Júpiter." Motivo: o artigo não dá números para a faixa (p. 1); os limites são contexto externo e não podiam parecer definição do artigo.
3. §17. Estava: "(a tabela chega a 14,07 horas entre 2,0 e 2,2 micrômetros)". Ficou: "(na tabela do artigo, os valores vão de 9,74 a 14,07 horas)". Motivo: a Tabela 1 traz também períodos longos abaixo de 10 horas, 9,74 h (1,0–1,2 µm) e 9,97 h (1,2–1,4 µm) (p. 5).
4. §23. Estava: "Usou o algoritmo *k-means*". Ficou: "A equipe usou o algoritmo *k-means*". Motivo: erro de concordância (o sujeito da frase anterior era "os pesquisadores").
5. §29. Estava: "mais uniforme quando ocorre mais fundo. Nesse caso, as janelas [...] quase não variam." Ficou: "menor e mais uniforme quando ocorre mais fundo. Nesse caso, as janelas [...] variam pouco." Motivo: o artigo diz que o aquecimento profundo dá amplitudes "lower and more uniform" e que se espera variabilidade "limited", não nula, nas janelas (p. 21).
6. §32. Estava: "instabilidades termoquímicas, movimentos da atmosfera que transportam calor e alteram o equilíbrio entre CO e CH₄". Ficou: "instabilidades termoquímicas, processo que seria movido por movimentos da atmosfera capazes de transportar calor e alterar o equilíbrio entre CO e CH₄". Motivo: no artigo, o processo é previsto como movido pela dinâmica atmosférica, não definido como os próprios movimentos (p. 22).
7. §38. Estava: "um fator de qualidade que mede a regularidade da oscilação [...]; um sétimo parâmetro do modelo foi mantido fixo." Ficou: "um fator de qualidade que controla o amortecimento da oscilação [...]; um sétimo parâmetro do modelo, a diferença entre os fatores de qualidade das duas oscilações, foi fixado em 0,5, por ser mal restringido pelos dados." Motivo: "quality factor which controls the damping of the process" (p. 9); dQ fixado em 0,5 porque o amostrador não o restringia (p. 10).
8. §39. Estava: "Por isso, só a solução longa dessas fatias entrou na conta das 11,20 horas." Ficou: "Na conta das 11,20 horas, a equipe deixou de fora os valores curtos dessas fatias ambíguas e usou só a solução longa." Motivo: o "por isso" ligava a exclusão à altura das corcovas; o artigo exclui os períodos curtos por serem soluções degeneradas (p. 17).
9. §40. Estava: "Com uma faixa estreita de comprimentos de onda, o Hubble olhava o farol de duas lâmpadas por uma única janela." Ficou: "Na imagem do farol, o Hubble contou os lampejos por menos tempo, com menos luz e justamente quando as duas lâmpadas brilhavam quase igual." Motivo: a frase atribuía o resultado de 2019 a uma causa (faixa estreita) que o artigo não aponta; as causas citadas são o pico duplo acentuado, a base de observação mais curta e o sinal mais fraco (p. 17).
10. Legenda da fig13. Estava: "Gráfico de canto com as distribuições de probabilidade dos sete parâmetros do ajuste". Ficou: "dos seis parâmetros livres do ajuste por processo gaussiano (o sétimo ficou fixo)". Motivo: a figura mostra seis parâmetros (σ, P, log Q0, f, jitter e µ) (p. 26); o sétimo, dQ, foi fixado (p. 10).
11. Legenda da fig01. Estava: "Quase todo o brilho escapa em picos estreitos abaixo de 2 micrômetros." Ficou: "O brilho se concentra em picos estreitos abaixo de 2 micrômetros, com uma elevação mais baixa e larga perto de 4 micrômetros." Motivo: o gráfico mostra fluxo apreciável entre cerca de 3,6 e 4,2 micrômetros e até 5,3 micrômetros (p. 5); "quase todo" exagerava.
12. Legenda da fig05. Estava: "as mais curtas, em ciano, ficam perto de 5,7 horas; várias outras se espalham entre cerca de 10,5 e 13 horas". Ficou: "as mais curtas, em ciano, e algumas perto de 3 e de 4 micrômetros ficam junto de 5,7 horas (a de 0,8 a 1,0 micrômetro, pouco acima de 6); as demais se espalham entre cerca de 10,5 e 13 horas". Motivo: o BGLS também elege cerca de 6 horas em 3,0–3,2 e 3,8–4,2 µm, e dá 6,04 h em 0,8–1,0 µm (p. 8; Tabela 3, p. 9).
13. Legenda da fig06. Estava: "Abaixo de 2,2 micrômetros vence o período de cerca de 5,7 horas". Ficou: "vence o período de cerca de 6 horas (de 5,6 a 6,0)". Motivo: os valores do Monte Carlo abaixo de 2,2 µm vão de 5,62 a 6,04 h (Tabela 3, p. 9; rótulos dos painéis, p. 13).

### Suavização

14. §36. Estava: "a tendência não altera os períodos". Ficou: "a tendência não deve alterar de forma importante os períodos". Motivo: "not expected to meaningfully influence" (p. 24).
15. §34. Estava: "o que é coerente com uma volta completa de duração dupla". Ficou: "o que, pela lógica da dobra, é coerente com uma volta completa de duração dupla". Motivo: o artigo só descreve que o ciclo 3 se alinha melhor ao 1 (p. 17); a conclusão é inferência da reportagem e agora aparece como tal.
16. §44. Estava: "O caso interessa também a quem estuda planetas gigantes fotografados diretamente, porque mostra que um espectro tomado num único instante pode misturar camadas com comportamentos distintos." Ficou: "Como as anãs marrons servem de análogas aos planetas gigantes fotografados diretamente, o caso interessa também a quem estuda esses mundos; na leitura da reportagem, ele lembra que um espectro tomado num único instante pode misturar camadas com comportamentos distintos." Motivo: a implicação não está no artigo; o artigo só trata as anãs marrons como análogas (p. 1).
17. §45. Estava: "Ao que tudo indica, há ali nuvens de sal e de sulfeto, regiões mais quentes que o entorno e um mecanismo ainda não identificado agitando o monóxido de carbono." Ficou: "Ao que tudo indica, há ali nuvens de sal e de sulfeto e regiões mais quentes que o entorno, e talvez um mecanismo ainda não identificado agitando a faixa do monóxido de carbono." Motivo: para o mecanismo adicional, o artigo diz "may indicate" e "may be evidence" (pp. 1, 23); o que se mede é a variação na faixa de absorção do CO.

### Completude

18. §5. Acrescentado que a distância vem de dados da missão Gaia citados pelo artigo e que cada parsec vale cerca de 3,26 anos-luz (p. 2; a ficha pedia explicar o parsec).
19. §6. Acrescentados o resultado do BANYAN Σ, 99,9% de probabilidade de o sistema ser de campo, e a metalicidade do par: 0,20 ± 0,05 (Burgasser et al. 2010, talvez superestimada pela juventude do sistema) e +0,25 ± 0,08 (Gaidos & Mann 2014) (p. 3).
20. §7. Acrescentada a gravidade da superfície de Ross 458c, log g = 4,45 (+0,15/−0,17) em CGS, e explicitado que as propriedades são do trabalho de Zhang et al. (p. 3).
21. §8. Acrescentados o tipo T6.0/T6.5 de 2M2228–4310 e o caráter senoidal das curvas das T tardias (p. 2).
22. §10. Acrescentada a metalicidade [M/H] = 0,170 ± 0,009 do retrieval de Zhang et al. (p. 3).
23. §13. Acrescentado o motivo da divisão em duas visitas, evitar um limite de volume de dados (p. 3).
24. §14. Acrescentada a feição fraca de CO₂ em 2,8 µm detectada por Meynardie et al. (2025) em dados de resolução maior (p. 4).
25. §17. Acrescentado que, na fatia de 4,6 a 4,8 µm, o terceiro período é de 3,45 h (Tabela 1, p. 5).
26. §18. Acrescentado que, nas fatias dominadas pelo ritmo de 6 horas, o de 12 horas fica ausente ou fraco no Lomb-Scargle (p. 8).
27. §21. Acrescentado que comparar ajustes de complexidade crescente deu detecções de período mais consistentes (p. 17).
28. §24. Acrescentadas as diferenças internas dos grupos 1 e 2 (alturas de pico distintas no grupo 1; pico forte e vale perto de 11 h só abaixo de 4 µm no grupo 2) (p. 12).
29. §25. Acrescentada a composição química solar do modelo usado na função de contribuição (p. 12; legenda da Figure 9, p. 15).
30. §28. Acrescentado que máximo e mínimo são médias dos 11 pontos mais próximos de cada extremo (pp. 13 e 16).
31. §34. Acrescentada a discordância entre ciclos na fatia de 1,2 a 1,4 µm perto de 2,5 h e as duas explicações dos autores (p. 17).
32. §36. Acrescentado que, para os autores, um termo linear é componente necessário dos modelos de curvas de luz de anãs marrons (p. 24). No mesmo parágrafo, §41: acrescentado que, se o ritmo de cerca de 3,8 h for astrofísico, provavelmente tem a mesma origem dos segundos harmônicos (p. 21).
33. Divisão do antigo parágrafo da idade e das propriedades físicas em dois (§6 e §7), para não passar de 160 palavras depois dos acréscimos.

### Contexto externo acrescentado

34. §5: equivalência de 1 parsec a cerca de 3,26 anos-luz (confiança alta).
35. §6: definição de metalicidade como abundância de elementos mais pesados que o hélio, e explicação de "de campo" como ausência de ligação com as associações jovens conhecidas, que é o que o BANYAN Σ avalia (confiança alta).

### Metadados

36. editorial.json: estimativa_palavras regravada de 5496 para 5865, o número do validador depois das correções. fonte.json conferido sem alteração (autores, afiliações, arXiv, DOI do arXiv, estágio "aceito", licença CC BY 4.0, 30 páginas, 16 figuras).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conhecimento consolidado de astronomia ou de referência pública:

1. §1 e §35: horário de Brasília (UTC−3, sem horário de verão desde 2019); comparação com o tempo de rotação de Júpiter, 9 h 55 min.
2. §1, §5, §7: conversões de distância, temperatura e massa (ver seção 5).
3. §1 e §12: 0,6 µm corresponde ao alaranjado visível; o olho enxerga de cerca de 0,4 a 0,7 µm.
4. §4: definição de anã marrom (formação, ausência de fusão sustentada de hidrogênio, faixa de 13 a 75–80 massas de Júpiter, resfriamento, brilho no infravermelho); Gliese 229B e Teide 1 confirmadas em 1995 (confirmado por busca na web: Teide 1 publicada na Nature em setembro de 1995; Gliese 229B anunciada em 1995).
5. §5: limite de cerca de 13 massas de Júpiter para queima de deutério; definição de companheiro de massa planetária; Ross 458A e B como anãs vermelhas; segundo de arco; unidade astronômica; Gaia como missão da ESA; identificação independente de Ross 458c em 2010 por Goldman et al. e por Scholz (o artigo só cita as duas referências; a busca na web confirmou que ambos relataram o objeto no levantamento UKIDSS).
6. §6: Hα como linha vermelha do hidrogênio; lítio e atividade como indicadores de idade.
7. §8 e §9: temperaturas aproximadas das classes L, T e Y; nuvens de silicato e ferro nas L; centros das bandas J, H e K; fotosfera.
8. §10: banda K suprimida por metano e hidrogênio nas anãs T; retrieval como reconstrução estatística da atmosfera.
9. §3 e §12: STScI como centro que opera o Webb (a operação do STScI pela AURA está no artigo, p. 23); Webb lançado em 25 de dezembro de 2021, a cerca de 1,5 milhão de km da Terra, espelho de 6,5 m; NIRSpec fornecido pela ESA; WISE 1049AB também chamado Luhman 16.
10. §13: GO como programa de observador geral; R ~ 100 como separação de cerca de um centésimo do comprimento de onda.
11. §15 a §23: explicações de curva de luz, relação sinal-ruído, Lomb-Scargle, BIC, MCMC, processos gaussianos, k-means e método do cotovelo; analogias da bola listrada, do farol, das transparências e das fotos de família.
12. §25, §26 e §30: 1 bar ao nível do mar; 10 bar a cerca de 90 m de profundidade no mar; 0,1 bar a cerca de 16 km e 3 milésimos de bar a cerca de 40 km de altitude (atmosfera-padrão); rota dos aviões de carreira abaixo de 16 km.
13. §31: auroras de Júpiter aquecem a alta atmosfera perto dos polos e produzem emissão de rádio.
14. §33: química fora de equilíbrio do par CO/CH₄ por mistura vertical.
15. §42: faixas de Júpiter como imagem do modelo de ondas planetárias.
16. §43: uso do telescópio espacial Spitzer em monitoramentos de variabilidade de anãs marrons (o artigo cita esses levantamentos, mas não nomeia o Spitzer); a matéria irmã desta edição sobre o Webb em Órion.

Confiança média:

17. §45: "Durante três décadas, as anãs marrons foram pontos de luz que piscavam" é imagem retórica; as primeiras confirmações são de 1995, mas os monitoramentos de variabilidade vieram depois. Mantido como recurso de fechamento.

## 4. Pendências para o editor humano

1. Estágio de publicação: o artigo está aceito no The Astronomical Journal segundo o campo Comments do arXiv ("Accepted for publication in AJ"), ainda sem volume, página nem DOI da revista; o texto e os metadados dizem "aceito". Conferido na versão 1 do arXiv (enviada em 7 de dezembro de 2026); em 11 de dezembro de 2026 a página do arXiv só listava a v1. O cabeçalho do PDF diz "Draft version December 9, 2026", data posterior ao envio de 7 de dezembro; não afeta a matéria.
2. Inconsistências internas da fonte (registradas, não resolvidas em silêncio): (a) período curto do processo gaussiano na fatia de 0,8 a 1,0 µm: 6,94 h no texto (p. 10) e 6,59 h na Tabela 4 e na Figure B4; a matéria usa 6,59 h; (b) a Figure 11 diz dobrar com 11,4 h, mas os painéis trazem "P = 11.8 hr" (pp. 18–20); a matéria cita 11,4 h como valor do texto e a legenda registra a divergência; (c) o texto agrupa a fatia de 4,6 a 4,8 µm entre as de "cerca de 3,8 h", mas as tabelas dão 3,45 e 3,43 h (pp. 5 e 9); a matéria diz "quase sempre perto de 3,8 horas" e dá o 3,45; (d) processo gaussiano: o texto fala em períodos de 10 a 12 h (p. 10), a Tabela 4 vai de 10,25 a 13,22 h; a matéria usa a tabela; (e) Fourier: 10 a 13 h na p. 7, 10 a 14 h na p. 16, 9,74 a 14,07 h na Tabela 1; (f) a legenda da Figure 10 diz que os pontos cinza incluem 2,0–3,0 µm, mas na imagem os cinza vão de cerca de 2,25 a 2,75 µm; (g) o resumo diz que o período longo é "likely" o verdadeiro, a conclusão diz "we conclude"; a matéria registra os dois; (h) Zhang et al. aparece como "submitted" e como "under review"; (i) grafia "Miles-Paéz" no PDF, "Miles-Paez" no arXiv; adotado "Miles-Páez", conforme a ficha; (j) 440 integrações a 70 s somam cerca de 8,56 h, contra visitas de 8,3 h (cadência provavelmente arredondada); (k) o período de Manjavacas et al. (2026) aparece sem unidade na p. 16.
3. Tipo espectral: o artigo classifica Ross 458c como T8.0; a literatura anterior encontrada na busca usa T8.5p (Burningham et al. 2011), e as descobertas de 2010 deram T7 ± 1 e T8–9. A matéria segue o artigo; vale saber, caso um leitor aponte a diferença.
4. Valores lidos em gráficos, e não escritos no texto da fonte (apresentados como leitura aproximada): §38 e legenda da fig13 (pico do período perto de 6 a 7 h e ombro perto de 11 h, Figure B1); §39 e legendas da fig14 e fig15 (qual corcova é mais alta em cada fatia; as posições de 10,6 e 10,8 h coincidem com os valores 10,59 e 10,76 h da Tabela 4); legenda da fig03 (curvas de dois picos entre 1,0 e 2,2 µm e perto de 4 µm); legenda da fig05 (períodos entre cerca de 10,5 e 13 h); legenda da fig12 (termo de sistemática de cerca de +0,2% a −0,3%); legenda da fig01 (elevação perto de 4 µm); legenda da fig09 (cores dos retângulos de cada grupo).
5. Contexto confirmado só por resumo de busca: as datas de 1995 de Teide 1 e Gliese 229B e a identificação independente de Ross 458c por Goldman et al. e por Scholz em 2010.
6. Inferências da redação, sinalizadas no texto: §34 (o alinhamento do terceiro ciclo com o primeiro, coerente com uma volta dupla); §40 (imagem do farol aplicada ao Hubble); §44 (um espectro instantâneo pode misturar camadas); §45 (fechamento retórico).
7. Resultados de Zhang et al. (idade adotada, temperatura, raio, gravidade, massa, metalicidade, nuvens de Na₂S e KCl e coluna de ponto quente) vêm de trabalho ainda em revisão, citado pelo artigo; a matéria diz "ainda em revisão". Podem mudar na versão publicada.
8. Licença e direitos das figuras: as 16 figuras vêm da versão do arXiv, sob CC BY 4.0, com o crédito pedido pela ficha. A fig11 é composição da redação das três páginas da Figure 11, sem alteração do conteúdo. A imagem de destaque do post do Astrobiology.com não foi conferida nem usada.
9. Endereços: nenhum recusado. A página do arXiv (arxiv.org/abs/2612.12190) abriu em 11 de dezembro de 2026 para conferir a versão.
10. Autoria do estudo de Zhang et al. (em revisão): o artigo cita o trabalho só como “Zhang et al.”, sem prenome. A postagem curta dizia “Zhoujian Zhang” (coautor deste artigo, da Universidade de Rochester), o que a fonte não confirma; na auditoria final passou a dizer “Zhang e colaboradores”, como a reportagem. Se o editor confirmar a autoria, pode devolver o prenome.
11. Folga da postagem: o total que o editor cola (corpo, intertítulo, linha da revista e “Saiba mais”) está em 846 palavras, para um teto de 850; qualquer acréscimo na postagem precisa sair de outro trecho.

## 5. Contas refeitas

1. Distância: 11,51 pc × 3,2616 anos-luz/pc = 37,54 anos-luz, "cerca de 37,5 anos-luz". Confere.
2. Separação física: 102″ × 11,51 pc = 1.174 UA (o artigo dá cerca de 1.173 UA). Confere.
3. Comparação com Netuno: 1.173 UA ÷ 30,07 UA = 39,0, "umas 39 vezes". Confere.
4. Temperatura: 718 K − 273,15 = 444,85 °C, "cerca de 445 graus Celsius". Confere.
5. Massa em Terras: 13,2 × 317,8 = 4.195, "umas 4.200 Terras". Confere.
6. Gravidade: log g = 4,5 → 10^4,5 = 31.623 cm/s² = 316,2 m/s²; 316,2 ÷ 9,81 = 32,2, "umas 32 vezes a da Terra". Confere.
7. Movimento próprio: √(628,7² + 33,5²) = 629,6 mas/ano, cerca de 0,63″ por ano. Confere.
8. Horário de Brasília: 17h39 UT − 3 h = 14h39 de 7 de junho (tarde); 10h35 UT − 3 h = 7h35 de 8 de junho (manhã). Confere.
9. Espectros: 440 por visita × 2 visitas = 880. Confere.
10. Resolução: R ≈ 100 → Δλ ≈ λ ÷ 100, "um centésimo do comprimento de onda". Confere.
11. Cadência das curvas de amplitude: 9 pontos × 70 s = 630 s = 10,5 min, "uma medida a cada 10 minutos" (o artigo diz cerca de 10 min). Confere.
12. Lâmpada: amplitude = (máximo − mínimo) ÷ média = 1,9%; para média de 100 W, máximo − mínimo = 1,9 W, ou seja, de 99,05 a 100,95 W, "entre uns 99 e 101 watts". Confere.
13. Pressão a 90 m de profundidade: 1,013 bar + (1.025 kg/m³ × 9,81 m/s² × 90 m) ÷ 100.000 = 1,013 + 9,05 = 10,06 bar, "10 bar". Confere.
14. 0,1 bar na atmosfera-padrão: a 16 km, cerca de 10,3 kPa = 0,103 bar. Confere.
15. 3 × 10⁻³ bar na atmosfera-padrão: a 40 km, cerca de 2,87 hPa = 0,0029 bar. Confere.
16. Período final: mediana dos 21 períodos longos da Tabela 4 (p. 10) = 11,20 h; desvio-padrão populacional = 0,594 h (amostral, 0,609 h); bate com 11,20 ± 0,59 h. Confere.
17. Margem: 0,59 h × 60 = 35,4 min, "cerca de 35 minutos". Confere.
18. Voltas cobertas: 16,6 h ÷ 11,20 h = 1,48, "uma volta e meia" (o artigo: menos de duas rotações completas, p. 17). Confere.
19. Comparação com Júpiter: 11,20 h ÷ 9,925 h = 1,13, "um pouco mais que o de Júpiter". Confere.
20. Partida da luz: meados de junho de 2025 (2025,43) − 37,54 anos = 1987,89, cerca de novembro de 1987, "por volta do fim de 1987". Confere.
21. Harmônico de 2019: 11,57 h ÷ 2 = 5,79 h, compatível com 6,75 ± 1,58 h; e 11,20 h ÷ 3 = 3,73 h, perto do ritmo de cerca de 3,8 h chamado de terceiro harmônico. Confere.

## 6. Figuras

Cada imagem foi aberta e comparada com a legenda original e com a legenda em português; nenhuma legenda cita outra figura pelo número do artigo; os 16 créditos seguem o formato da ficha ("Crédito: Bull et al. (2026), The Astronomical Journal (aceito), arXiv:2612.12190 · CC BY 4.0"); os 16 marcadores aparecem na ordem do PDF.

1. fig01 (Figure 1, p. 5): espectro médio com colchetes e 21 faixas coloridas de 0,8 a 5,0 µm; legenda corrigida (item 11). Marcador depois do §14, que descreve as faixas de absorção. Posição correta.
2. fig02 (Figure 2, p. 6): 21 curvas empilhadas, falha perto de 8,3–8,6 h; legenda correta. Marcador depois do §15 (curvas de luz). Correta.
3. fig03 (Figure 3, p. 11): 21 painéis com o modelo de Fourier e os resíduos; legenda correta. Marcador depois do §17 (resultado dos ajustes de Fourier). Correta.
4. fig04 (Figure 4, p. 12): periodogramas de Lomb-Scargle sobrepostos, limiar de 1% e médias de 5,7 ± 0,1 e 11,6 ± 0,7 h; legenda correta. Marcador depois do §18. Correta.
5. fig05 (Figure 5, p. 12): BGLS; legenda corrigida (item 12). Marcador depois do §19. Correta.
6. fig06 (Figure 6, p. 13): Monte Carlo em 21 painéis; legenda corrigida (item 13). Marcador depois do §20. Correta.
7. fig07 (Figure 7, p. 14): ajustes por processos gaussianos às curvas sem correção; legenda correta (períodos entre cerca de 10 e 13 h, como na Tabela 4). Marcador depois do §22. Correta.
8. fig08 (Figure 8, p. 15): três grupos do k-means, de baixo para cima; legenda correta. Marcador depois do §23 (k-means), logo antes do §24, que descreve os grupos. Correta.
9. fig09 (Figure 9, p. 15): função de contribuição, eixo de pressão invertido, retângulos azul, magenta e laranja; legenda correta. Marcador depois do §25 (função de contribuição), antes do §26 (resultado em pressões). Correta.
10. fig10 (Figure 10, p. 16): espectro e amplitude por comprimento de onda; legenda correta (valores de 1,71%, 1,89%, 0,65% e 0,52% conferidos no texto, p. 16). Marcador depois do §28. Correta.
11. fig11 (Figure 11, pp. 18–20): dobras com 5,7 h e "P = 11.8 hr", três páginas reunidas; legenda correta e registra a divergência 11,4/11,8 h. Marcador depois do §34 (dobra de fase). Correta.
12. fig12 (Figure A1, p. 24): curva original e corrigida na fatia de 1,2 a 1,4 µm e termo de sistemática; legenda correta (amplitude do termo lida no gráfico). Marcador depois do §36. Correta.
13. fig13 (Figure B1, p. 26): gráfico de canto da fatia de 0,8 a 1,0 µm; legenda corrigida (item 10). Marcador depois do §37 (as três fatias ambíguas e os gráficos de canto), antes do §38, que descreve esse gráfico. Correta.
14. fig14 (Figure B2, p. 27): gráfico de canto da fatia de 1,6 a 1,8 µm, corcova longa mais alta; legenda correta. Marcador entre o §38 e o §39, que descreve essa fatia. Correta.
15. fig15 (Figure B3, p. 28): gráfico de canto da fatia de 1,8 a 2,0 µm, corcova curta mais alta; legenda correta. Marcador depois do §39. Correta.
16. fig16 (Figure B4, p. 29): modelos de 6,59/11,33 h, 5,87/10,59 h e 5,56/10,76 h praticamente sobrepostos; legenda correta. Marcador depois do §40. Correta.

## 7. Rodadas finais

Auditoria final feita em 11 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF (arXiv:2612.12190v1).

1. Numeração e contagens. Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (45 parágrafos, 5.865 palavras). A revisão de texto dividiu três parágrafos: o antigo §5 virou §5 e §6 (o par e a distância), o antigo §8 virou §9 e §10 (tipos espectrais e transição L/T) e o antigo §13 virou §15 e §16 (programa e visitas; fenda, coordenadas e apontamento). Na versão final, os antigos §6 e §7 são os §7 e §8; os antigos §9 a §12, os §11 a §14; do antigo §14 em diante, some 3 (o antigo §45 é o §48). Os marcadores de figura seguem depois dos mesmos trechos e na ordem do PDF. Nesta seção, os §N são os da versão final.

2. O que a revisão de texto mudou. Foram 63 trechos alterados, comparados frase a frase com a cópia anterior à revisão: divisão de frases longas, troca de verbos de atribuição, nova ordem das frases do §2 e cerca de 20 explicações novas para o leigo (curva de luz no §2; escala de metalicidade com o Sol em zero no §7; temperatura efetiva e log g em CGS no §8; número dentro de cada classe espectral no §9; cor J − K vermelha no §11; *retrieval* como a receita deduzida do bolo no §12; defasagem J/H no §13; categoria de observador geral e duração planejada no §15; trânsito planetário e sigla BIC no §19; “limitados em banda” no §24; *kernel* no §25; aquecimento Joule e ondas de gravidade no §34; *corner plots* e percentis 16, 50 e 84 nos §40 e §41). As 14 citações diretas ficaram idênticas. A comparação automática dos números das duas versões só mostrou a saída de duas menções a “12 horas” e de uma a “6 horas”, trocadas por “ritmo longo” (§38) e por “o ciclo curto e o longo” (§43), sem mudança de sentido.

   Resultado da conferência contra a fonte: três frases tinham mudado de sentido e foram corrigidas.
   a. §8. Estava (depois da revisão): “Com os modelos de atmosfera ATMO2020 e Sonora Bobcat, que simulam a luz emitida por objetos de cada temperatura e gravidade, o trabalho de Zhang estimou…”. Ficou: “Com a idade adotada e os modelos evolutivos ATMO2020 e Sonora Bobcat, que descrevem como objetos desse tipo esfriam e mudam ao longo do tempo, o trabalho de Zhang estimou…”. Motivo: o artigo diz “evolutionary models” e que as propriedades saíram da idade adotada de 150 a 800 milhões de anos (p. 3); a explicação acrescentada na revisão descrevia outro tipo de modelo. No mesmo parágrafo, “corpo ideal” virou “corpo negro ideal”, para a definição de temperatura efetiva ficar exata.
   b. §18. Estava: “o grupo montou as curvas de luz somando o brilho de 21 fatias de 0,2 micrômetro”. Ficou: “o grupo montou 21 curvas de luz, uma para cada fatia de 0,2 micrômetro entre 0,8 e 5,0 micrômetros, somando o brilho dentro de cada fatia”. Motivo: a frase revisada permitia ler que o brilho das 21 fatias fora somado numa curva só; o artigo integra o fluxo dentro de cada fatia (p. 4).
   c. §46. Estava: “o Space Today mostra outra frente desse trabalho, com o Webb vigiando o brilho de anãs marrons jovens em Órion”. Ficou: “o Space Today mostra outro estudo dessa linha de pesquisa, em que o Webb vigia o brilho de anãs marrons jovens em Órion”. Motivo: a frase dava a entender que o levantamento de Órion (matéria 02 desta edição) faz parte do trabalho de Bull e colegas; é outro estudo, e a ficha pede citá-lo sem misturar.

   Conferidas e mantidas, entre as frases que mudaram número, nome, relação de causa ou grau de certeza: §1, temperatura que “deve rondar” os 445 °C (estimativa de Zhang et al., p. 3); §3, Manjavacas ligada à AURA e a serviço da ESA no escritório da agência no STScI (afiliação 2, p. 1); §6, separação de 102″ e cerca de 1.173 UA, 39 vezes Sol–Netuno e 3,26 anos-luz por parsec (p. 2; seção 5); §13, defasagem “ainda incerta” (“tentative phase shift”, p. 3) e artigo de 2026 na *The Astrophysical Journal Letters* (lista de referências); §15, duração pensada para “de duas a três rotações” com base no período de 2019 (“aimed to cover a minimum of 2−3 rotational periods”, p. 3); §19, segunda e terceira ondas com períodos de aproximadamente metade e um terço da primeira (priores de ±20% em torno de P1/n, p. 7); §25, “o método que menos depende de um modelo prévio” (“model-independent period determination”, p. 9); §28, “pouco mais de 1 bar” ao nível do mar; §30, falha apontada pelos próprios autores (p. 21); §35, instabilidades termoquímicas “que seria movido por movimentos da atmosfera que transportam calor” (“predicted to be driven by atmospheric dynamics that transport heat”, p. 22; preserva a correção 6 da seção 2); §36, química fora de equilíbrio “possivelmente ligada” às instabilidades (“may also be tied”, p. 22); §38, processos gaussianos como “o método que detectou o ritmo longo em todas as fatias” (“produced a detection of the ∼12 hr period across all wavelength bins”, p. 17).

3. Postagem curta e kit. Cada número, nome, data e citação de post-blog.md, kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete, parágrafos do meta-texto e briefing) e editorial.json foi conferido contra a matéria e a fonte. Corrigido:
   a. Postagem, 4º parágrafo: “Um estudo liderado por Zhoujian Zhang” → “Um estudo de Zhang e colaboradores” (o prenome não está na fonte; pendência 10).
   b. Postagem, 4º parágrafo: “O sistema tem entre 150 e 800 milhões de anos” → “O sistema teria entre 150 e 800 milhões de anos” (é estimativa de Burgasser et al. 2010, adotada por Zhang et al., p. 3).
   c. Postagem, 8º parágrafo: “…em relação ao brilho médio, como uma lâmpada de 100 watts…” → “…em relação ao brilho médio; 1,9% é como uma lâmpada de 100 watts…” (a comparação vale para a maior amplitude, não para a faixa toda); “…em 2,35 micrômetros, com 1,89%, numa faixa de sinal fraco” → “…em 2,35 micrômetros (1,89%), este numa faixa de sinal fraco” (o sinal fraco é só o de 2,35 µm, p. 16).
   d. Postagem, 16º parágrafo: “A observação cobriu só uma volta e meia, o que deixa no período uma margem de uns 35 minutos” → “A observação cobriu só uma volta e meia, pouco para estreitar a margem de uns 35 minutos do período” (a margem é o desvio-padrão entre as fatias; o artigo diz que bases mais longas ajudariam a restringir o período, p. 17, sem atribuir a margem só à cobertura).
   e. kit.json, seo.titulo: aspas retas trocadas por curvas (‘em três andares’).
   f. kit.json, seo.linha_fina: “com nuvens e pontos quentes agindo juntos” → “com nuvens e pontos quentes provavelmente agindo juntos” (“likely present simultaneously”, conclusão, p. 23).
   g. kit.json, seo.contagem_palavras de 821 para 822; editorial.json, estimativa_palavras de 6208 para 6221, os números do validador.
   Conferido sem alteração: primeira campanha de monitoramento espectroscópico do Webb numa T tardia, 16,6 h, 0,6 a 5,3 µm, cadência de 70 s, 880 espectros, 21 curvas, amplitudes de 0,5% a 1,9%, picos de 1,71% em 1,25 µm e 1,89% em 2,35 µm, ritmos de cerca de 6 e 12 h, 11,20 ± 0,59 h, 11,57 h de 2026, Júpiter com 9 h 55 min, três famílias do *k-means* em 2 a 10, 1 a 2 e 0,1 a 1 bar, 16 km de altitude, faixa do CO entre 4,5 e 5,0 µm, T8.0, identificação de 2010, 11,51 pc e 37,5 anos-luz, 39 vezes Sol–Netuno, 13,2 massas de Júpiter e 4.200 Terras, 718 K e 445 °C, dez autores dos Estados Unidos, da Espanha e da China, Bull na Johns Hopkins, Manjavacas como pesquisadora principal. As duas citações da postagem (“periodogramas devem ser usados com cautela”, p. 17; “múltiplos mecanismos são necessários”, p. 22) são trechos fiéis de frases do artigo. Linha da revista e “Saiba mais” iguais às da ficha; o link é o DOI de fonte.json. A palavra-chave e as quatro secundárias aparecem no corpo. Tags de editorial.json e kit.json idênticas (30, em maiúsculas). fonte.json com veiculo_curto e licenca_curta publicáveis. Os 16 créditos trazem autor, ano, veículo com estágio e licença; nenhuma legenda em português cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina ou anotação de trabalho. Briefing: posições conferidas (antes dos parágrafos 1, 8 e 13 da postagem) e cenas compatíveis com a matéria, como concepção artística.

4. Alterado por último sem nova conferência: nada. As correções desta seção foram conferidas contra a fonte no momento em que foram feitas, e os validadores rodaram depois de todas elas.

Estado final: reportagem com 6.221 palavras, 48 parágrafos e 16 figuras; postagem com 822 palavras e 17 parágrafos no corpo; total de 846 palavras contando corpo, intertítulo (5), linha da revista (16) e “Saiba mais” (3); validadores fonte, figuras, materia, editorial, kit e post: os seis APROVADOS, com 0 erro e 0 aviso.
