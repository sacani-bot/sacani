# VERIFICAÇÃO — ExoMOD I. Um modelo direto para a arquitetura orbital dos sistemas multiplanetários do Kepler

Matéria 06 da edição de 5 de dezembro de 2026 · checagem feita em 6 de dezembro de 2026

Material conferido: `materia.md`, `figuras.json` (com as 14 imagens abertas uma a uma), `editorial.json`, `fonte.json` e `dossie.md`, contra `paper.pdf` (50 páginas: texto integral lido na extração `paper.txt`; Tabelas 1 a 7 conferidas diretamente no PDF, p. 33–36; Figuras 1 a 14 conferidas nos recortes, p. 37–50), `abs.html` (página do arXiv salva) e `astrobiology_post.txt`. Não há material suplementar. Convenção: "p. N" é a página do PDF, que coincide com a numeração impressa. Os números de parágrafo se referem à versão corrigida da matéria (45 parágrafos).

## 1. Resumo

- Afirmações conferidas: cerca de 600 — 518 na matéria (números, unidades, incertezas, datas, nomes, instituições, atribuições e relações de causa e efeito, entre elas 23 trechos entre aspas), 56 nas 14 legendas e cerca de 30 em `editorial.json` e `fonte.json`.
- Nenhum número tirado do artigo estava trocado: todos os valores, incertezas, unidades e sinais das Tabelas 1 a 7 e do texto conferem. Os 23 trechos entre aspas são traduções fiéis de frases existentes (seção 5).
- Todas as contas da redação foram refeitas e conferem (seção 4).
- Correções: 17 (seção 2). São uma afirmação geometricamente errada, uma atribuição de autoria incompleta, leituras mais fortes ou mais fracas do que a fonte sustenta, e formulações de status e data de publicação que a fonte não permite.
- Acréscimos de completude: 20 (seção 3). A matéria passou de 43 para 45 parágrafos e de 5.560 para 6.257 palavras (contagem do validador).
- Validadores ao final: `materia` APROVADO (6257 palavras, 45 parágrafos, 14 figuras, 0 erro, 0 aviso), `editorial` APROVADO, `figuras` APROVADO, `fonte` APROVADO.

## 2. Correções (como estava → como ficou)

1. Geometria dos trânsitos (parágrafo 5). Estava: "Se as órbitas forem coplanares como discos de vinil empilhados, quem vê um de perfil vê todos, e detectar um planeta externo garante os internos". Ficou: "Se as órbitas forem coplanares como discos de vinil empilhados, detectar um planeta externo garante os internos". Motivo: a garantia só vale de fora para dentro; ver transitar um planeta interno não garante o externo, cuja faixa de visibilidade é mais estreita. A fonte diz apenas que a detecção do externo assegura os internos (p. 2). Na frase seguinte, "inclinados entre si" virou "muito inclinados entre si" (a fonte fala em inclinações mútuas "very large", p. 2).
2. Autoria das métricas (parágrafo 27). Estava: "três métricas criadas em 2020 por Gregory Gilbert e Daniel Fabrycky para descrever sistemas inteiros". Ficou: "três métricas que descrevem sistemas inteiros, derivadas das que Gregory Gilbert e Daniel Fabrycky propuseram em 2020; as duas primeiras foram adaptadas de massas para raios pelo grupo de He". Motivo: Gilbert e Fabrycky definiram partição e monotonicidade de massas; as versões para raios estão nas Eqs. 35–37 de He et al. (2020), como diz a p. 17.
3. Comparação bayesiana dos modelos de base (parágrafo 22). Estava: "termina em empate técnico (...) razões de 1,6 a 37 para 1, pouco para um veredicto". Ficou: "não elege um vencedor (...) razões de 1,6 a 37 para 1, margens que o artigo trata como parecidas". Motivo: uma razão de 37 para 1 não é empate; o juízo de que as evidências são "similar" é dos autores (p. 15; Tabela 1, p. 33) e passou a ser atribuído a eles.
4. Solitários do modelo de Zipf (parágrafo 38). Estava: "Entre o M228 e o M235 as diferenças são pequenas: o modelo de Zipf tem menos solitários com período acima de 100 dias". Ficou: "O M228 e o M235 coincidem em quase tudo e divergem em dois pontos: no modelo de Zipf, que a comparação de evidências desfavorece, é menor a proporção de solitários com período acima de 100 dias". Motivo: a fonte fala em "relatively low proportion" (p. 22), e a Fig. 12 (p. 48) mostra contagens absolutas parecidas acima de 100 dias, com muito mais solitários de período curto no M235.
5. Períodos intrínsecos (parágrafo 11). Estava: "Nos períodos as duas concordam". Ficou: "Na distribuição de períodos do conjunto dos planetas as duas concordam". Motivo: os dois modelos concordam nos períodos de todos os planetas, dos múltiplos e nas razões de período, mas diferem nos solitários (p. 22; Fig. 12).
6. Data e status de publicação (parágrafo 2). Estava: "ainda no prelo e disponível desde 28 de agosto de 2026 no repositório arXiv". Ficou: "no prelo segundo o registro do repositório arXiv, que recebeu o texto em 28 de agosto de 2026". Motivo: 28 de agosto é a data de envio da versão v1 (`abs.html`: "[v1] Fri, 28 Aug 2026 17:23:47 UTC"), não necessariamente a de divulgação; e "ainda no prelo" afirmava em dezembro um status que só o comentário de agosto sustenta.
7. Aceitação (parágrafo 1). Estava: "um estudo recém-aceito". Ficou: "um estudo aceito". Motivo: a fonte não informa a data de aceitação.
8. Verbo do resultado central (parágrafo 3). Estava: "abriga em média cerca de 2,4 planetas". Ficou: "deve abrigar em média cerca de 2,4 planetas". Motivo: a fonte escreve "should host" (p. 1, 23 e 26); é estimativa de modelo.
9. Peso do achado sobre solitários e múltiplos (parágrafo 23). Estava: "Há um achado lateral". Ficou: "Há um achado que os autores levam ao resumo do artigo". Motivo: a diferença entre as distribuições de período está no resumo (p. 1) e é a conclusão 2 (p. 26).
10. Fração de AMD (parágrafo 33). Estava: "os sistemas do Kepler gastariam em média perto de 62% do teto". Ficou: sem "em média". Motivo: no modelo, a mesma fração é aplicada a todos os sistemas (Eq. 15, p. 10; p. 20); não há média sobre uma distribuição.
11. Simulações de Carrera (parágrafo 33). Estava: "simulações de formação planetária publicadas em 2018 por Daniel Carrera e colegas exibem pico em torno de 0,5". Ficou: "o grupo de He relatou que, nas simulações (...) a fração tem pico em torno de 0,5, com cauda para valores maiores". Motivo: a medida é de He et al. (2020) sobre as simulações de Carrera et al. (2018), e a fonte menciona a cauda (p. 21).
12. Planetas não registrados (parágrafo 39). Estava: "haveria perto de uma centena que o Kepler não tinha como ver". Ficou: "haveria perto de uma centena que o Kepler não registrou, quase todos porque, vistos daqui, não passam diante de suas estrelas". Motivo: 2,3% dos planetas transitam e 1,0% são detectados (p. 24); uma parte dos não registrados transita e escapa por falta de sinal.
13. Eficiência de detecção (parágrafo 18). Estava: "a queda de eficiência que o telescópio sofre em sistemas com vários planetas". Ficou: "a queda na probabilidade de detecção já apontada em sistemas com vários planetas". Motivo: a nota 6 (p. 11) fala em probabilidade de detecção reduzida (Zink et al. 2019), não em perda do telescópio.
14. Efeito de borda no eta-Terra (parágrafo 43). Estava: "Se, como sugere um estudo de 2022 liderado por Sarah Millholland, os sistemas rarearem além dessa borda e não houver planeta algum acima de 300 dias, o eta-Terra do M228 despenca de 17% para 5%". Ficou: "Se, como indica um estudo de 2022 também liderado por Millholland, os sistemas do Kepler se confinarem a períodos abaixo de 100 a 300 dias e não houver planeta algum além dos 300, o eta-Terra do M228 despenca, numa conta esquemática, de 17% para 5%". Motivo: a fonte dá a faixa de 100–300 dias e qualifica a conta como feita "crudely" e "schematically" (p. 25 e 27). A primeira frase do parágrafo passou a dizer o que a fonte conclui: o número depende mais do modelo que da definição de zona habitável (p. 25).
15. Legenda da Fig. 1 (`figuras.json`). Estava: "a única correlação visível é a faixa inclinada entre a quebra de período (4) e o expoente αP (5)". Ficou: "a correlação que os autores destacam é a faixa inclinada (...)". Motivo: o texto diz que não há outras correlações aparentes (p. 15), mas a imagem (p. 37) mostra também uma inclinação suave entre os parâmetros (1) e (2).
16. Chamada para redes (`editorial.json`). Estava: "O telescópio Kepler registrou 2.761 planetas em 107.983 estrelas parecidas com o Sol". Ficou: "No recorte de um novo estudo, o telescópio Kepler registrou (...)". Motivo: 2.761 é a amostra filtrada do estudo (p. 4), não o total da missão.
17. Fontes (`editorial.json`). Estava: "sem DOI, volume ou páginas da revista até 6 de dezembro de 2026". Ficou: "sem DOI, volume ou páginas da revista conhecidos na apuração de 6 de dezembro de 2026". Motivo: a apuração não tem como afirmar que o DOI não existe. O campo `estimativa_palavras` foi atualizado de 5510 para 6257.

## 3. Acréscimos de completude

1. Parágrafo 6: distribuições usadas em trabalhos anteriores (Rayleigh, duas categorias de inclinação; dicotômica, Poisson, Zipf) — p. 2.
2. Parágrafo 8: as anãs F, G e K são tratadas sem distinção; o modelo herda o registro dos trimestres de observação — p. 4–5.
3. Parágrafo 9: cortes de Mulders (0,5–6 R⊕; 2–400 dias) e de He (0,5–10 R⊕; 3–300 dias); razão de manter o DR25 — p. 3–4 e nota 1.
4. Parágrafo 10: Sandford et al. apontaram que a distribuição dicotômica não é necessária — p. 6.
5. Parágrafo 12: expoentes tabelados da lei de raios (−1,5 e −8,0; Tabela 2, p. 33); alternativa log-normal testada e abandonada (nota 3, p. 7).
6. Parágrafo 13 (novo, desmembrado do 12): por que o vale de raios ficou de fora; distribuições de raio de solitários e múltiplos quase idênticas — p. 7.
7. Parágrafo 16: segunda condição do AMD crítico, a sobreposição de ressonâncias — p. 10.
8. Parágrafo 17: planeta único recebe inclinação zero e excentricidade de Rayleigh com σe = 0,25; resultados insensíveis — p. 11 e Tabela 2.
9. Parágrafo 18: fórmulas de duração de Millholland et al. (2021) e rampa de Fressin et al. (2013) — p. 11.
10. Parágrafo 19 (novo, desmembrado do antigo 18): comparação com Monte Carlo via cadeias de Markov, quatro estatísticas do ajuste, método dos trabalhos anteriores, verossimilhança de Poisson por caixas — p. 12–14.
11. Parágrafo 20: grades de 10 × 20 e 10 × 36 (nota 10, p. 15) e raio de suavização de 0,01 a 0,05 (nota 8, p. 14).
12. Parágrafo 21: expoente βP = −0,796 (+0,023/−0,027) e correlação entre quebra e inclinação — p. 15 e Tabela 2.
13. Parágrafo 25: espaçamentos médios do M220, M221 e M222 (29,29; 27,68; 30,01) e a separação "perfeita" entre solitários e múltiplos no M220 — p. 18 e Tabelas 4–6.
14. Parágrafo 26: os resultados apoiam Tremaine e Dong (2012) — p. 19.
15. Parágrafo 29: dispersão relativa do espaçamento entre 0,34 e 0,39 nos quatro modelos de base — Tabelas 2, 4, 5 e 6.
16. Parágrafo 30: limiar de complexidade de 0,1 na seleção dos sistemas regulares — p. 18.
17. Parágrafo 32: o fator único aplicado a todos os sistemas daria complexidades baixas demais — p. 19–20.
18. Parágrafo 40: número médio de companheiros não detectados (2,0 no M219 a 1,5 no M222); advertência sobre a dependência do modelo de multiplicidade; "> 95%" das conclusões — p. 6, 24 e 26.
19. Parágrafo 44: o eta-Terra poderia ser maior com definição mais otimista ou menor eficiência em sistemas múltiplos — p. 25.
20. Parágrafo 44: bolsa Juan Carlos Torres de Yahalomi no MIT — p. 1 e 28.

## 4. Contas refeitas (todas conferem)

- Probabilidade de trânsito R☉/a para uma estrela como o Sol: 11,4% (3 dias), 5,1% (10 dias), 2,5% (30 dias), 0,53% (300 dias); Vênus: 0,64%.
- Profundidade de trânsito da Terra diante do Sol: 84 partes por milhão; inverso, 11.924 ("quase doze mil").
- 107.983 / 2.761 = 39,1 estrelas por planeta; soma das contagens por multiplicidade = 2.761.
- 1.591/657 = 2,42; 432/198 = 2,18.
- Chen e Kipping: 1,437 × 2^1,70 = 4,67 e 1,437 × 4^1,70 = 15,2 massas terrestres; as duas equações se encontram em 2,04 massas terrestres em 1,23 R⊕.
- Raio de Hill: dois planetas de 5 massas terrestres a 27 raios de Hill ficam com razão de períodos de 1,99.
- Fatores de Bayes: e^0,5 = 1,65; e^2,9 = 18; e^3,6 = 37; e^7,1 = 1.212; e^17,1 = 2,7 × 10⁷; e^17,4 = 3,6 × 10⁷.
- 10⁷ / 107.983 = 92,6 ("quase cem vezes").
- 2,2 a 2,6 planetas × 107.983 = 238 mil a 281 mil; 2.761 corresponde a 1,0% a 1,15% desse total; 87 a 101 planetas no modelo por planeta registrado.
- Zona habitável do Sol: √(1/1,1) = 0,953 UA e √(1/0,53) = 1,374 UA; períodos de 340 e 588 dias.
- Kepler-102: razões sucessivas de 1,34, 1,46, 1,57 e 1,70; média de 1,52.
- Tabela 3: 15 sistemas (3 com cinco planetas, 4 com quatro, 8 com três); extremos conferidos (1,47 no KOI-168; 3,22 e 0,001 no KOI-282; 0,093 no KOI-271).
- Sistema Solar no domínio do estudo: Mercúrio 0,38 R⊕; Vênus 0,95 R⊕ e 224,7 dias (seis trânsitos em quatro anos); Terra 365 dias; Netuno 3,9 R⊕; Saturno 9,1 R⊕.
- Treze anos entre maio de 2013 e dezembro de 2026.

## 5. Citações entre aspas (todas confirmadas)

Os 23 trechos da versão original e o trecho acrescentado ("perfeita", p. 18) correspondem a frases da fonte: p. 1 e 26 ("probably retained a memory"), p. 2 (pergunta da introdução), p. 4 ("a number of semi-arbitrary choices"), p. 3 nota 1 ("This is not ideal"), p. 10 nota 4 ("only approximate"), p. 13 ("Clearly, some sort of smoothing is needed"), p. 15 ("cannot rule out any of them"), p. 16 ("probably"), p. 17 ("just as observed"; "but perhaps not fully"; "the most difficult parameter to match"), p. 19 ("It is notable"; "relatively simple"; "capable of accurately reproducing"; "suggests certain homogeneity"), p. 20 ("ideally correlated"), p. 21 ("If this interpretation is correct"; "could have retained a memory"), p. 18 ("may have"), p. 24 (regra prática dos 50%), p. 25 ("A better observational characterization").

## 6. Contexto externo mantido

Confiança alta, confirmado em busca na web em 6 de dezembro de 2026:

- Kepler: lançamento em março de 2009; aposentadoria anunciada em 30 de outubro de 2018, por falta de combustível (comunicado da NASA); campo ativo de 115 graus quadrados e mais de 150 mil estrelas selecionadas (artigo da SPIE sobre o telescópio e página de primeira luz da NASA). A NASA também cita 100 ou 105 graus quadrados, conforme o critério.
- Kepler-102 (KOI-82): cinco planetas confirmados, períodos de 5,29 a 27,45 dias (exoplanet.eu e TEPCat).
- AMD: conceito introduzido por Jacques Laskar em 1997, em estudo sobre o caos e o espaçamento dos planetas internos (registro no ADS).
- Fressin, Torres, Charbonneau et al. (2013) e Hsu, Ford, Ragozzine e Ashby (2019): autores e prenomes (arXiv e ADS).
- André Izidoro: doutorado na Universidade Estadual Paulista e pesquisa na Universidade Rice sobre migração e ruptura de cadeias ressonantes (notícias da Rice). A nacionalidade brasileira é conhecimento consolidado, não consta das páginas consultadas.

Confiança alta, conhecimento consolidado, sem consulta externa:

- Fim da fase principal do Kepler em maio de 2013; DR25 como processamento final da missão primária.
- Dados do Sistema Solar; Netuno e Plutão em 3:2; Io, Europa e Ganimedes em 4:2:1; quinta justa e oitava.
- Primeiro planeta em torno de estrela parecida com o Sol, 1995 (51 Pegasi b).
- Vale de raios entre cerca de 1,5 e 2 R⊕ (Fulton et al. 2017).
- Definições didáticas: trânsito, raio de Hill, AMD, amostragem aninhada e evidência, teste de Kolmogorov-Smirnov, gráfico de cantos, zona habitável, variações do tempo de trânsito, lei de Zipf, distribuição de Poisson, regimes da relação de Chen e Kipping.
- Prenomes de autores citados só por sobrenome na fonte: Gijs Mulders, Matthias He, Emily Sandford, Jingjing Chen, Wei Zhu, Gregory Gilbert, Daniel Fabrycky, Sarah Millholland, Daniel Carrera, Scott Tremaine, Subo Dong.
- XRP como programa de pesquisa em exoplanetas da NASA.

Confiança média, inferência da redação mantida:

- Abertura e fechamento com o Sol visto por um "Kepler alienígena" e a frase "O Sistema Solar (...) pertenceria à minoria" (parágrafo 40): não estão na fonte. Os cortes são os do estudo e as contas conferem; a "minoria" é coerente com a Fig. 12, em que os sistemas com um único planeta no domínio são minoritários, mas é leitura da redação.
- "com órbitas mais alinhadas, quem vê um planeta tende a ver os irmãos" (parágrafo 25): explicação da redação para o déficit de solitários do M220. A fonte só registra que a tensão cresce com fração de AMD de 0,3 (p. 15).

## 7. Legendas e posição das figuras

As 14 imagens foram abertas e comparadas com a legenda original e com `legenda_pt`. Só a legenda da Fig. 1 foi alterada (correção 15). Conferidos em cada figura: modelo e cores, grandezas e unidades dos eixos, ordem das fileiras, significado das curvas verdes (Figs. 2, 9, 10 e 11) e a afirmação de destaque. Os 14 marcadores estão junto do parágrafo que trata do assunto; nenhum foi movido. Com o desmembramento do antigo parágrafo 12, o marcador da Fig. 13 ficou depois do novo parágrafo 13 e antes do parágrafo que descreve a figura.

## 8. Pendências para o editor humano

1. Status de publicação. A única evidência é o comentário "ApJ, in press" de agosto de 2026. Não foi possível conferir se o artigo já saiu na revista. Se saiu, trocar "aceito" e "no prelo" por "publicado" na matéria, na linha fina, nos créditos das 14 figuras e em `fonte.json`, e incluir DOI, volume e páginas.
2. Licença das figuras. A licença do arXiv não é Creative Commons e não autoriza terceiros a reproduzir as figuras; a regra 6.3 da skill manda não embutir imagem sem permissão. O crédito adotado segue a pauta. A decisão de embutir, ou de pedir autorização aos autores, é da redação.
3. Sinal dos expoentes. As Eqs. 3–4 e 9–10 escrevem as leis com sinal negativo no expoente, e as tabelas listam valores negativos. A matéria cita os valores como "expoentes tabelados" (−1,5 e −8 no parágrafo 12; −0,796 no parágrafo 21), sem convertê-los em palavras. A Fig. 13 é compatível com contagem proporcional ao raio elevado a −1,5. Se preferir não expor a ambiguidade, basta retirar os três números.
4. Lapsos da fonte que a matéria contorna. As Tabelas 4 e 6 listam fração de AMD de 1,0 para o M220 e o M222, contra 0,3 nas legendas, na Tabela 1 e no texto (usado 0,3). A incerteza da fração de AMD do M228 aparece como +0,12/−0,10 no texto (usado), ±0,12 nas conclusões e +0,119/−0,099 na Tabela 7. A legenda original da Fig. 11 repete "R1 > 2 R⊕" para as duas curvas verdes, e a da Fig. 13 termina truncada.
5. Contagens por multiplicidade. São de planetas, não de sistemas; 657 e 129 não são múltiplos de 2 e de 4, e a fonte não explica. A matéria não converte esses números em sistemas, e convém manter assim em títulos e chamadas.
6. Linguagem estatística. No parágrafo 23, "probabilidades de 33% e 34% de que modelo e catálogo provenham da mesma distribuição" reproduz a formulação da fonte (p. 16), que é uma leitura livre do valor p.
7. Nacionalidade de André Izidoro e frase sobre o Sistema Solar na "minoria": contexto da redação (seção 6); confirmar se a casa quer mantê-los.
8. Extensão dos parágrafos. Sete parágrafos têm entre 160 e 165 palavras (8, 9, 10, 27, 32, 43 e 44); qualquer acréscimo neles aciona o aviso do validador, que começa em 166.

## 9. Rodadas finais (6 de dezembro de 2026)

Os números de parágrafo e as contagens de palavras das seções anteriores são os da versão conferida na checagem. Depois dela o material passou pelas etapas abaixo; o estado final está no último item.

- Revisão de estilo da reportagem: 65 trechos reescritos para cumprir as regras de redação (conectivos proibidos, tamanho dos parágrafos, termos explicados no primeiro uso). Uma nova conferência dessas frases contra a fonte foi iniciada e interrompida a pedido do editor; se algum dado causar estranheza, vale o que está no artigo.
- Auditoria da postagem curta e do kit: todas as afirmações da postagem, do bloco de SEO, do meta-texto e do briefing de imagens foram conferidas contra a reportagem e contra a fonte, e as correções foram aplicadas.
- Revisão final de formato (texto, figuras, metadados e navegação do site), com os seguintes ajustes nesta matéria:
  - legenda da fig09: referência cruzada corrigida («As mesmas cinco comparações feitas para o modelo M219, agora para o modelo auxiliar M228»);
  - citação da fonte completada com o DOI do arXiv;
  - reportagem: «sub-Netunos» passou a ser explicado («planetas maiores que a Terra e menores que Netuno»);
  - postagem curta: palavras-chave usadas literalmente (exoplanetas, telescópio Kepler, planetas por estrela, modelo ExoMOD, sistemas multiplanetários) e cortes para o limite de 850 palavras (saiu a chance de 0,6% de um observador distante ver Vênus em trânsito);
  - linha fina reduzida a uma linha, chamada para redes encurtada e tags unificadas com as do kit.
- Os cortes e ajustes da postagem curta feitos nessa última revisão não passaram por nova conferência contra a fonte.
- Estado final: reportagem com 6.414 palavras em 50 parágrafos e 14 figuras; postagem curta com 825 palavras em 18 parágrafos (850 com o intertítulo, a linha da revista e o «Saiba mais»). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros.
