# VERIFICAÇÃO — matéria 06 (inteligência artificial e quasares no J-PAS) · edição Universe Today de 29 de dezembro de 2026

Checagem feita em 29 de dezembro de 2026 contra o PDF do artigo de López-Cano et al. (The Astrophysical Journal 1008, 189, 16 páginas), a reportagem da Agência FAPESP em português (24/11/2026) e o post do Universe Today (13/12/2026). "p. N" é a página do PDF. Os parágrafos (§) são contados sem os marcadores de figura.

## 1. Quanto foi conferido

- Matéria: cerca de 200 afirmações em 46 parágrafos. Legendas e créditos: cerca de 60, em 11 imagens. Metadados: cerca de 30.
- Saldo: 6 erros ou imprecisões corrigidos (3 na matéria, 3 em legendas), nenhuma suavização e 5 acréscimos de completude.
- Validadores: matéria, editorial e figuras APROVADOS, sem erros nem avisos (4.592 palavras, 46 parágrafos, 11 figuras no texto).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §27. Estava: o F1 é "uma média que só sobe quando as duas sobem juntas". Ficou: "uma média que castiga o desequilíbrio e só fica alta quando as duas são altas". Motivo: pela fórmula (p. 7), o F1 pode subir com a queda de uma das medidas. É o que ocorre no próprio estudo: nos quasares distantes, a completude caiu de 92,3% para 85,5% e o F1 subiu de 0,40 para 0,68 (p. 8 e 10).
2. §18. Estava: "uma amostra fiel desse céu". Ficou: "na mesma proporção desse catálogo". Motivo: a amostra herda a seleção de alvos do DESI (p. 5), como a própria matéria diz no §40.
3. §45. Estava: "Instituto de Astronomia da USP". Ficou: "Instituto de Astronomia, Geofísica e Ciências Atmosféricas da USP". Motivo: nome completo da instituição (p. 1).
4. Legenda de fig04. Estava: o método combinado "avança nos dois eixos dos quasares e empata com os demais em estrelas e galáxias". Ficou: "supera, nos dois eixos dos quasares, os outros treinos testados no céu real e quase empata com eles em estrelas e galáxias; os quadrados azuis são a prova feita em simulações". Motivo: nos quasares distantes, a prova em simulações fica um pouco acima, 0,698 contra 0,680 (p. 9 e 15).
5. Legenda de fig01. Estava: "as quedas verticais são filtros sem medida". Ficou: "nas galáxias e nas estrelas, as quedas verticais são filtros sem medida". Motivo: no painel dos quasares distantes também há uma queda forte à esquerda, presente na curva simulada, que não tem lacunas de cobertura (p. 4 e 5).
6. Legenda de fig08. Estava: "Os polígonos encolhem quando a luz rareia". Ficou: "Nas duas faixas mais fracas, embaixo, os polígonos encolhem, sobretudo no eixo das estrelas". Motivo: a mudança não é contínua; nos quasares distantes, a faixa de 19 a 21 vai melhor do que a de 17 a 19 (p. 15).

### Suavização

Nenhuma.

### Completude

7. §2. Acrescentado o envio do artigo em março (p. 1).
8. §21. Acrescentadas as camadas de 512, 128 e 64 unidades do codificador (p. 13).
9. §22. Acrescentada a explicação de "semissupervisionada" (p. 2).
10. §24. Acrescentado o papel de I. Pérez-Ráfols, da Universidade Politécnica da Catalunha, na associação entre J-PAS e DESI (p. 1 e 12).
11. §45. O modelo de linguagem também serviu para sugestões de estilo (p. 11).

### Contexto externo acrescentado

Nenhum.

### Metadados

12. editorial.json: estimativa de palavras atualizada para 4.592. fonte.json: sem alteração; os 31 autores foram contados.

## 3. Contexto externo mantido (não está na fonte)

**Confiança alta**
- Natureza dos quasares, origem do nome e identificação de 3C 273 por Maarten Schmidt em 1963; significado do desvio para o vermelho; escala de magnitudes e limite do olho nu perto de 6; largura da Lua cheia de cerca de 30 minutos de arco. Conhecimento consolidado, não pesquisado de novo.
- Observatório a 1.957 metros, no Pico del Buitre (Agência FAPESP; altitude e província confirmadas em resumo de busca).
- JST250 com cerca de 2,5 metros: resumo de busca, com base nas páginas do CEFCA, dá 2,55 metros de abertura.
- WEAVE no telescópio William Herschel, em La Palma: resumo de busca, com base em artigos do projeto.
- DESI com 5 mil fibras, posicionadores robóticos e dez espectrógrafos, num telescópio de 4 metros no Arizona: Agência FAPESP.

**Confiança média**
- §4: disco que "pode brilhar mais do que todas as estrelas em volta" e massas de milhões ou bilhões de sóis. Formulação geral, sem fonte específica.
- §41: papel histórico dos trabalhos de Fan, Richards e Bovy. O artigo os cita (p. 3); a ordem no tempo vem das datas das referências.

## 4. Pendências para o editor humano

1. Valor lido em gráfico: desvio máximo de cerca de 4,4 no teste real (§6), leitura aproximada da figura da p. 13. A idade de 1,4 bilhão de anos é conta da redação.
2. Idade da luz em z = 2,1: a matéria segue a Agência FAPESP (10,6 bilhões de anos; Universo com 3,2 bilhões). O post do Universe Today dá 10,4 e 10,6. A conta refeita dá de 10,4 a 10,7, conforme os parâmetros cosmológicos.
3. Inconsistência da fonte: na p. 8, o texto diz que 1,2%, 9,2% e 0,9% das estrelas são tomadas por quasares distantes; a matriz da mesma página dá 0,7%, 8,6% e 0,8%. A matéria usa a matriz.
4. Inconsistência da fonte: a precisão do modelo só de simulações é 25,3% na matriz (p. 8) e 24,8% no Apêndice B (p. 13 e 14). As contagens (204 em 807) sustentam 25,3%.
5. Inconsistência da fonte: o radar da p. 9 mostra, para o treino só com dados reais, valores nos quasares visualmente abaixo dos da matriz. A legenda não cita números do radar.
6. A queda de completude é de "∼6%" no texto (p. 10) e de 6,8 pontos pela matriz. A matéria dá os dois valores da matriz.
7. A confusão com galáxias aparece como z ≲ 0,3 na p. 7 e z de 0,0 a 0,5 na p. 14. A matéria usa 0,5.
8. Número de filtros: o artigo soma 57 (p. 2); a Agência FAPESP fala em 56. A matéria diz "54 filtros estreitos (...), além de alguns mais largos".
9. Inferências da redação, já atribuídas no texto: a leitura de que a dificuldade restante vem dos limites das 55 medidas (§34) e as contas com a matriz. As ressalvas do §40 sobre falta de margens de erro e de comparação com outras técnicas são observações da reportagem.
10. Direitos: a foto do JST250 (fig10) não tem licença aberta informada; entra com crédito e "direitos reservados". As demais imagens são CC BY 4.0.
11. JST250 e WEAVE foram confirmados só por resumo de busca. O endereço www.j-pas.org consta como sem resposta na apuração e não foi consultado.
12. Estágio: artigo publicado em 2 de setembro de 2026; versão conferida, a da revista. O trabalho paralelo de Martínez-Solaeche consta como aceito na Astronomy & Astrophysics no registro do arXiv (2604.00661).

## 5. Contas refeitas

- Esticamento da luz: 1 + 2,1 = 3,1. Lyman-alfa: 1.216 × 3,1 = 3.770 angstroms.
- História cósmica: 3,2 ÷ 13,8 = 23%.
- Idade em z = 2,1: 3,1 bilhões de anos, com luz viajando há 10,7 bilhões (H0 = 67,7; Ωm = 0,31) ou 10,4 bilhões (H0 = 70; Ωm = 0,3). Em z = 4,4: 1,37 e 1,35 bilhão de anos.
- Versões por fonte simulada: (3.145.173 + 673.813 + 674.105) ÷ 1.505.722 = 2,98.
- Classes simuladas: 1.067.357 + 352.263 + 59.335 + 26.767 = 1.505.722.
- Abertura e Lua: 3 segundos ÷ 1.800 segundos = 1/600.
- Quasares distantes na amostra real: 746 ÷ 52.016 = 1,43%; em 200 poltronas, 2,9.
- Divisões: 15.597 + 15.597 + 20.797 = 51.991; 52.016 − 25 = 51.991.
- Brilho: 22,5 − 6 = 16,5 magnitudes; 10^(0,4 × 16,5) = 3,98 milhões.
- Raridade no teste: 189 + 21 + 6 + 5 = 221; 14.777 ÷ 221 = 67.
- Resposta "galáxia" para tudo: 9.029 ÷ 14.777 = 61%.
- Só simulações: 204 + 93 + 93 + 417 = 807 candidatos; 603 errados; 204 ÷ 807 = 25,3%; 204 ÷ 221 = 92,3%.
- Só dados reais: 166 + 82 + 82 + 62 = 392; 166 ÷ 392 = 42,3%; 166 ÷ 221 = 75,1%.
- Combinado: 189 + 41 + 66 + 39 = 335; 146 errados; 189 ÷ 335 = 56,4%; 189 ÷ 221 = 85,5%; (189 + 41) ÷ 335 = 68,7%.
- Troca: 204 − 189 = 15 acertos a menos; 603 − 146 = 457 alarmes falsos a menos.
- Quasares próximos tomados por galáxias: 82 ÷ 678 = 12,1%.
- Autores com vínculo brasileiro: López-Cano, Abramo, Nakazono, Alcaniz, Carneiro, Daflon, Dupke, Mendes de Oliveira, Roig e Sodré = 10 de 31.

## 6. Figuras

As 11 imagens foram abertas e comparadas com as legendas. Nenhum marcador precisou mudar de lugar.

- fig01: legenda corrigida (item 5). Junto da explicação da assinatura luminosa (§13).
- fig02: confere, com os totais das caixas. Junto das contagens da amostra real (§18).
- fig03: confere, inclusive 417 e 39. Junto da leitura das tabelas de acertos e erros (§30).
- fig04: legenda corrigida (item 4). Junto do placar geral (§28).
- fig05: confere. Junto da confusão com galáxias (§36).
- fig06: confere. Junto da fronteira de 2,1 (§37).
- fig07: confere, com 0,923, 0,253, 0,855 e 0,564. Junto da troca entre completude e precisão (§32).
- fig08: legenda corrigida (item 6). Junto do efeito do brilho (§39).
- fig09: confere; objeto e crédito verificados na página do ESO. Antes da explicação do que é um quasar (§4).
- fig10: confere com a reportagem da Agência FAPESP. Antes do parágrafo do observatório (§12).
- fig11: confere; crédito e data verificados na página do NOIRLab. Depois da apresentação do DESI (§14).

## 7. Rodadas finais

- **Numeração.** Os números de parágrafo e as contagens das seções anteriores são os da versão conferida na checagem (4.592 palavras, 46 parágrafos). A revisão de texto dividiu o antigo §45 e deslocou trechos; a versão final tem 47 parágrafos.
- **Revisão de texto.** A revisão reescreveu cerca de 35 frases: trocou parte dos "cerca de" por equivalentes, cortou repetições e metáforas sobrando, levou a lista de contribuições dos autores (antes no §24) para perto do fim e criou uma frase sobre o peso dos enganos nas classes raras (§24). Cada trecho com número, nome, causa ou grau de certeza foi comparado de novo com o artigo e com a reportagem da Agência FAPESP em português. Nenhum mudou de sentido. A frase nova do §24 é sustentada pela função de perda balanceada (p. 6); a conclusão sobre as estrelas (§33) mantém o "predominantemente" do artigo (p. 8); a leitura sobre a dificuldade restante (§34) continua atribuída à reportagem.
- **Citações.** As cinco falas dadas à Agência FAPESP são literais em relação ao original em português. As quatro citações do artigo foram conferidas como tradução. Não há fala dada ao Universe Today, e nenhum parágrafo é tradução corrida do post.
- **Postagem.** Uma correção: o índice F1 "só sobe quando a busca acha muito e erra pouco" virou "só é alto quando a busca acha muito e erra pouco", porque no próprio estudo o F1 subiu enquanto a completude caía (o mesmo erro da correção 1, que tinha voltado). Os demais números, nomes e a citação conferem.
- **Kit e metadados.** Título SEO, alternativos, linhas finas, meta-descrição, slug, meta-texto e briefing conferem com a fonte, sem correção. A contagem de palavras da postagem foi atualizada para 791. As 30 tags são idênticas nos dois arquivos.
- **Imagem.** fig02 foi extraída de novo do PDF em resolução maior, porque a anterior tinha 1.022 pixels de largura, abaixo do pedido para o blog. O conteúdo é o mesmo.
- **Alterado por último, sem nova conferência independente.** A frase do F1 na postagem e a nova extração de fig02.

- **Revisão final da edição:** quatro lentes de conferência independentes, sem erro confirmado nesta matéria.

Estado final: reportagem com 4.642 palavras, 47 parágrafos e 11 figuras; postagem com 791 palavras e 18 parágrafos no corpo, 810 palavras contando intertítulo, linha da revista e "Saiba mais"; os seis validadores APROVADOS, sem erros nem avisos; HTML do blog APROVADO, com quatro imagens.
