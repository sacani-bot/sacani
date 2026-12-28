# VERIFICAÇÃO — matéria 02 (telescópio interferométrico AeSI na Lua) · edição Universe Today de 28 de dezembro de 2026

Checagem feita em 28 de dezembro de 2026 contra o relatório final da Fase I (arXiv:2503.02105v1, 128 páginas), a página da NASA sobre a Fase II, o anúncio dos 11 selecionados, o post do Universe Today e as páginas do ESO, da NASA e do arXiv citadas em `editorial.json`. "p. N" é a página do PDF do relatório, não a impressa no rodapé; "§ N" é o parágrafo da matéria, sem contar as figuras.

## 1. Quanto foi conferido

- `materia.md`: cerca de 230 afirmações (números, nomes, datas, atribuições, relações de causa e 13 trechos entre aspas).
- `figuras.json`: 15 figuras, com legenda, texto alternativo, crédito e posição, cerca de 60 afirmações.
- `editorial.json` e `fonte.json`: cerca de 30 dados.
- Saldo: 6 erros ou imprecisões corrigidos (5 no texto, 1 em legenda), 3 suavizações e 6 acréscimos.
- Validadores: `materia` (5.115 palavras, 46 parágrafos, 15 figuras), `editorial` e `figuras` aprovados, sem erros nem avisos.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. § 45. Estava: "O MoonLITE, proposta de outro grupo". Ficou: "O MoonLITE, proposta liderada por Gerard van Belle que tem Carpenter e a própria Rau entre os autores". Motivo: a lista de autores do arXiv:2408.01392 inclui Kenneth Carpenter e Gioia Rau, e van Belle assina o relatório do AeSI. Não é um grupo independente.
2. § 27. Estava: "Essa central é a peça mais pesada e a única que fica parada". Ficou: "Essa central é a única peça que fica parada". Motivo: a massa dos carrinhos não foi estimada (p. 89), e a comparação não tem base.
3. § 29. Estava: "No fim, só 6,6% da luz ultravioleta que entra acaba registrada", como se a perda viesse só das 13 reflexões. Ficou: "No fim, descontado também o que se perde em filtros e no detector, só 6,6%…". Motivo: as reflexões sozinhas deixariam 12%; o restante vem do dicroico, do filtro espacial e do detector (Tabela 3.1, p. 62).
4. § 46. Estava: "afastou vários dos riscos iniciais de viabilidade". Ficou: "afastou vários dos principais riscos de viabilidade". Motivo: a página da NASA diz "several first-order feasibility risks"; "first-order" indica importância, não ordem no tempo.
5. § 46. Estava: "apenas uma solução possível, e não a melhor". Ficou: "apenas uma solução possível, e não a solução ótima". Motivo: "only one solution and not an optimal solution" (p. 91).
6. Legenda da fig09. Estava: "se as duas somas são iguais, ela chega junta à central". Ficou: "se os dois percursos são iguais, ela chega ao mesmo tempo à central". Motivo: C é um trecho só, não uma soma (p. 51–52).

### Suavização

7. § 14. Estava: "linhas de base que chegam a 200 metros". Ficou: "que podem chegar a 200 metros". Motivo: o ESO dá 200 metros como máximo possível e informa, na mesma página, uso de até 140 metros.
8. § 19. Estava: "Os tremores lunares preocupam pouco". Ficou: "Os tremores de origem interna preocupam pouco, segundo o relatório, que ainda investiga as vibrações causadas por micrometeoritos e pela própria base". Motivo: a ressalva está na p. 37.
9. § 37. Estava: "o que pode encarecer a ajuda da base". Ficou: "o que pode dificultar a ajuda da base". Motivo: nenhuma fonte fala em custo; a dificuldade é inferência da redação a partir do critério de proximidade (p. 39).

### Completude

10. § 30. Acréscimo: "a equipe argumenta que o efeito não é um problema significativo". É a conclusão do relatório sobre a luz solar espalhada (p. 64), que faltava.
11. § 35. Acréscimo: a tabela de massas traz 1.060 quilos para a bateria da central, contra 1.806 no texto (p. 90 e 93). A soma das 16 baterias passou a indicar que usa o valor maior.
12. § 35. Acréscimo: capacidade da bateria de cada carrinho, 53,4 quilowatts-hora (p. 93).
13. § 37. Acréscimo: a contagem das 462 estrelas supõe luz de 200 nanômetros (p. 102).
14. § 38. Acréscimo: 143 estrelas ultrapassam 20 elementos (p. 102).
15. Legenda da fig14. Acréscimo: a latitude do gráfico é a eclíptica, com explicação curta.

### Contexto externo acrescentado

Nenhum, além da autoria do MoonLITE (item 1).

### Metadados

16. `editorial.json`: `estimativa_palavras` passou de 5032 para 5115. `fonte.json` conferido, sem mudança.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado em página institucional ou em artigo:

- Antares e π1 Gruis: distância, diâmetro, células e comparação com o Sol e Vênus (notícias do ESO de 23 de agosto e 20 de dezembro de 2017).
- CHARA, com 331 metros e 0,20 milissegundo de arco; telescópio da Chang'e-3, com 18 meses estáveis; Apollo 12 e Surveyor 3, a 180 metros (revisão de Gioia Rau, arXiv:2607.07746).
- VLTI (página do ESO); Betelgeuse em 2019 e 2020 (ESO e p. 25–26 do relatório).
- Poeira medida no Blue Ghost (apresentação da NASA Langley, dezembro de 2025).
- Artemis III em 2027, sem pouso, e Artemis IV em 2028 (NASA, 23 de outubro de 2026); acordo do reator (NASA, 13 de janeiro de 2026).

Confiança alta, conhecimento consolidado, sem consulta específica nesta etapa: ELT com 39 metros; abertura do Hubble, 2,4 metros; mínimo de Maunder; distância do ponto L2; Alfa Centauri dupla e ao lado do Cruzeiro do Sul; escala de maturidade tecnológica de 1 a 9; NPOI no Arizona; Chang'e-3 em 2013.

Confiança média: massa "de uma picape grande", carro elétrico de 55 quilowatts-hora, espessura de um fio de cabelo e ícone de aplicativo com mais de 900 pontos. São ordens de grandeza do cotidiano.

## 4. Pendências para o editor humano

1. MoonLITE: nenhuma fonte encontrada confirma a seleção para voo; a busca na internet também não trouxe resposta. A matéria diz isso.
2. Valores lidos em gráfico (Figura 3.43, p. 95): carga científica completa até cerca de 8 dias na central e 6 nos carrinhos. O texto do relatório só menciona noites de 2 a 3 dias (p. 93).
3. Inconsistências do relatório: bateria da central (1.806 contra 1.060 quilos); 462 estrelas no texto e 460 na Tabela 4.1; "a couple of times" (p. 47) e "four reconfigurations" (p. 51), com a matéria usando quatro; refletividade de 0,85 no texto e 0,8 na tabela; atmosfera terrestre com "~1 millisecond" (p. 10) e "a few milliseconds" (p. 60), com a matéria usando "poucos".
4. Inclinação do terreno: a matéria usa menos de 15 graus (p. 39); o item de comunicações pede de 0 a 5 graus (p. 97).
5. Resolução em relação ao Hubble: 100 vezes no relatório (p. 13), cerca de 200 vezes na entrevista de Rau ao Universe Today em 2024. A matéria usa 100.
6. O post estima "late 2030s at best" sem citar fonte. A data ficou fora da matéria.
7. O relatório da Fase I não passou por revisão por pares, e a revisão da área é de uma integrante da equipe. A matéria avisa nos dois casos.
8. VLTI: 200 metros é o máximo possível; a página do ESO fala em até 140 metros em uso, e a revisão de Rau, em até 200.
9. Datas do Artemis: valem as de 23 de outubro de 2026; podem mudar.
10. Inferências da redação: efeito de afastar o observatório do polo sobre a ajuda da base (§ 37); necessidade de energia noturna para as campanhas de um mês (§ 39, apoiada na p. 114).
11. Direitos das figuras: as 11 do relatório seguem a indicação de uso público do NTRS; a licença do arXiv é não exclusiva. A fig01 é reproduzida do post, com crédito a Kenneth Carpenter/NASA. As três do ESO são CC BY 4.0.
12. Versão conferida do relatório: v1, de março de 2025. Nenhum endereço usado nesta etapa foi recusado.

## 5. Contas refeitas

- Sol a 13 anos-luz: 1,39 milhão de km ÷ (13 × 9,46 trilhões de km) = 1,13 × 10⁻⁸ radiano = 2,3 milissegundos de arco. À distância da Lua: 1,13 × 10⁻⁸ × 384.400 km = 4,3 metros, um carro.
- 30 × 30 = 900 pontos.
- 500 m ÷ 39 m = 12,8, "quase 13 vezes".
- Pares: 15 × 14 ÷ 2 = 105; 30 × 29 ÷ 2 = 435.
- Área: 15 × π × 0,5² = 11,8 m²; Hubble, π × 1,2² = 4,5 m²; razão 2,6. Disco de 1 km: π × 500² = 785.398 m².
- Resolução: 250 nm ÷ 1.000 m = 2,5 × 10⁻¹⁰ radiano = 0,0516 milissegundo de arco; × 384.400 km = 9,6 cm.
- 4 parsecs × 3,26 = 13 anos-luz; 20 parsecs = 65; 2.000 parsecs = 6.520.
- Fio de cabelo: 80 micrômetros ÷ 4 nm = 20.000.
- Luz restante no ultravioleta: 0,85¹³ = 0,121; × 0,8 × 0,8 × 0,85 = 0,066, ou 6,6%.
- Sol espalhado: magnitude 19,4 contra 6; 10^(0,4 × 13,4) = cerca de 230 mil vezes.
- Temperatura: 35 K − 273 = −238 °C; 400 K − 273 = 127 °C.
- Sombras: 0,1 dia = 2,4 horas.
- Baterias: 220 ÷ 55 = 4 carros; 1.806 + 15 × 438 = 8.376 kg. Com 1.060 kg na central, seriam 7.630 kg.
- Alfa Centauri A: 1,22 × 1,39 milhão de km ÷ 80 = 21 mil km; duas Terras somam 25,5 mil km.

## 6. Figuras

| Figura | Legenda contra imagem e original | Posição |
|---|---|---|
| fig01 | confere | após § 2, apresentação do projeto |
| fig04 | confere | após § 6, π1 Gruis |
| fig02 | confere; linhas de base de 125, 250 e 500 m visíveis | após § 12, simulações |
| fig03 | confere; trilhos e outros dois telescópios ao fundo | após § 14, VLTI |
| fig05 | confere; o desenho não mostra as 30 naves, número que vem do texto (p. 12) | após § 17, Stellar Imager |
| fig06 | confere | após § 20, mudança do projeto |
| fig07 | confere | após § 21, carrinho |
| fig08 | confere | após § 22, formato alongado |
| fig09 | corrigida (item 6) | após § 23, elipse |
| fig10 | confere | após § 24, linha de atraso e sete espelhos |
| fig11 | confere; medidas legíveis na imagem | após § 27, central |
| fig12 | confere | após § 33, escolha do lugar |
| fig13 | confere; leitura aproximada das curvas | após § 35, baterias e noite |
| fig14 | completada (item 15) | após § 37, alvos perdidos no polo |
| fig15 | confere; deixa claro que não é interferometria | após § 41, Betelgeuse |

Nenhum marcador precisou mudar de lugar.

## 7. Rodadas finais

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem de fatos (5.115 palavras, 46 parágrafos). A numeração dos parágrafos continua valendo; a contagem de palavras mudou depois.
- Revisão de texto: mudou frases em cerca de 35 dos 46 parágrafos, quase sempre para trocar conectivos, evitar repetições e unir frases curtas. As frases alteradas foram comparadas uma a uma com a versão anterior; as que trazem número, nome, causa ou grau de certeza foram confrontadas com o relatório, a página da NASA ou a revisão de Rau. Uma tinha mudado de sentido: § 14, "a técnica tem meio século" passou a "a ligação de telescópios separados tem meio século", porque a interferometria óptica é anterior aos anos 1970 e o que data dessa década é a combinação de telescópios separados.
- Reportagem, fora da revisão: § 36, o reator fica "talvez instalado atrás de um morro", porque o relatório diz "perhaps over a nearby hill" (p. 114).
- Postagem: a frase sobre os 6,6% do ultravioleta atribuía toda a perda às 13 reflexões; agora menciona também os filtros e o detector (p. 61–62). Os demais números, nomes, datas e as duas citações conferem. O "Saiba mais" é o endereço de `fonte.json`.
- Kit: título SEO, alternativos, linha fina, meta-descrição, slug, meta-texto e briefing conferem com a fonte e tratam o AeSI como estudo, sem missão aprovada. Só a contagem de palavras foi atualizada (816 → 825).
- Figuras: o crédito da fig03 ganhou o ano (2009, data de publicação na página do ESO), em `figuras.json` e no blog. São 15 figuras, com a imagem do post entre elas.
- Origem: nenhum parágrafo da reportagem ou da postagem é tradução corrida do post do Universe Today. A fala de Gioia Rau é atribuída à entrevista ao site em 2024; a frase de Andy Tomaswick, ao próprio autor do post.
- Alterado por último: as três frases e o crédito citados acima, conferidos contra a fonte no momento da troca, sem segunda leitura independente.
- Pendências: nenhuma nova; vale a lista da seção 4.

Estado final: reportagem com 5.158 palavras, 46 parágrafos e 15 figuras; postagem com 825 palavras e 18 parágrafos no corpo, 835 palavras contando intertítulo e "Saiba mais" (sem linha da revista); os seis validadores (fonte, figuras, matéria, editorial, kit e postagem) aprovados, sem erros nem avisos; HTML do blog aprovado com 4 figuras, com um aviso: a imagem de abertura tem 1.186 pixels de largura, o tamanho do original.

Revisão final da edição: a faixa de temperatura da superfície lunar (238 °C negativos a 127 °C) passou a ser atribuída ao relatório, porque a matéria 05 traz, da NASA, 150 °C no equador ao meio-dia.

Estado final: reportagem com 5.161 palavras, 46 parágrafos e 15 figuras; postagem com 825 palavras e 18 parágrafos no corpo, 835 palavras contando intertítulo e "Saiba mais" (sem linha da revista); os seis validadores (fonte, figuras, matéria, editorial, kit e postagem) aprovados, sem erros nem avisos; HTML do blog aprovado com 4 figuras, com um aviso: a imagem de abertura tem 1.186 pixels de largura, o tamanho do original.
