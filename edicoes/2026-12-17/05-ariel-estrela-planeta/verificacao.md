# VERIFICAÇÃO — matéria 05 (Ariel e a conexão entre estrela e planeta) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026, frase a frase. A base foi o PDF de Nicolas B. Cowan, "Ariel: the Star–Planet Connection", revisão convidada para os anais do Simpósio 408 da IAU, na versão 1 do arXiv (arXiv:2612.19346v1, 7 páginas, enviada em 11 de dezembro de 2026). Também foram conferidas a página do texto no arXiv (data, comentários e licença), a nota do Astrobiology.com, a única figura da fonte e duas páginas da ESA guardadas pela apuração (notícia de 12 de novembro de 2020 e ficha da missão de 22 de julho de 2022). "p. N" é a página N desse PDF.

## 1. Quanto foi conferido

- materia.md: cerca de 270 afirmações. Entram números, unidades, faixas de comprimento de onda, datas, nomes de pessoas, instituições, missões e instrumentos, atribuições e as 22 citações entre aspas (21 de Cowan, traduzidas do texto, e 1 de Theresa Lüftinger, traduzida do comunicado da ESA de 2020), além da tradução do título de uma seção.
- figuras.json: cerca de 15 afirmações, na legenda, no texto alternativo e no crédito. A legenda foi comparada com a imagem e com a legenda original.
- editorial.json e fonte.json: cerca de 30 afirmações. Entram título, linha fina, chamada, datas, estágio, licença, autor, afiliações e o papel de cada fonte.
- Total: cerca de 315 afirmações.
- Saldo:
  - 9 erros e imprecisões corrigidos, todos no texto;
  - 11 suavizações;
  - 4 acréscimos de completude (um deles exigiu dividir um parágrafo);
  - 1 contexto externo acrescentado;
  - 2 ajustes de metadados (legenda e contagem de palavras).
  - Nenhuma afirmação ficou sem apoio: o que não está no texto de Cowan é contexto externo e aparece na seção 3.
- Validadores: os quatro passaram antes e depois das correções.
  - materia.md: APROVADO, com 5.847 palavras (eram 5.720), 47 parágrafos (eram 46) e 1 figura no texto, sem erro nem aviso.
  - figuras.json: APROVADO, com 1 figura.
  - editorial.json: APROVADO, com estimativa_palavras regravada em 5.847.
  - fonte.json: APROVADO.

## 2. Correções (como estava → como ficou)

Os parágrafos estão numerados na versão final, sem contar o marcador de figura.

### Erros e imprecisões

1. §26, por que os Júpiteres quentes transitam com frequência.
   - Estava: "Por serem grandes e de atmosfera estufada pelo calor, esses planetas transitam com frequência e dão sinais fortes."
   - Ficou: "Por terem órbitas curtas, esses planetas transitam com frequência, e por serem grandes e de atmosfera estufada pelo calor dão sinais fortes."
   - Motivo: relação de causa errada. A frequência dos trânsitos vem do período orbital curto, não do tamanho; o tamanho e a atmosfera estufada explicam a força do sinal. A fonte só diz que os Júpiteres quentes são "fáceis" de observar (p. 3).
2. §26, tradução de "accelerating effort".
   - Estava: "Um esforço que Cowan chama de acelerado, liderado pelo Centro de Ciência da Ariel da NASA"
   - Ficou: "Um esforço que, segundo Cowan, ganha ritmo, liderado pelo Centro de Ciência da Ariel da NASA"
   - Motivo: "accelerating" quer dizer que o esforço está crescendo, não que é rápido (p. 3).
3. §29, albedo de Bond.
   - Estava: "o albedo de Bond, fração de toda a energia recebida que o planeta devolve ao espaço"
   - Ficou: "o albedo de Bond, fração de toda a energia recebida que o planeta reflete de volta ao espaço"
   - Motivo: em equilíbrio, o planeta devolve ao espaço toda a energia que recebe, refletida ou irradiada como calor. O albedo de Bond é só a parte refletida. O termo está na figura (p. 3).
4. §15, alcance da frase "breve visão geral".
   - Estava: "O texto de Cowan se apresenta como “uma breve visão geral para orientar o astrônomo interessado”."
   - Ficou: "Depois de citar essa documentação, Cowan diz oferecer “uma breve visão geral para orientar o astrônomo interessado”."
   - Motivo: a frase vem logo depois da lista de documentos sobre a nave, a carga útil e a ciência e se refere a esse resumo técnico, não ao texto inteiro (p. 2).
5. §14, número especial da RASTI.
   - Estava: "e em números especiais das revistas *Experimental Astronomy* e RASTI, esta da Real Sociedade Astronômica britânica e ainda por sair."
   - Ficou: "num número especial da revista *Experimental Astronomy* e num outro, ainda por sair, da RASTI, revista da Real Sociedade Astronômica britânica."
   - Motivo: a versão anterior dava a entender que a revista RASTI ainda vai sair. O que está por sair é o número especial ("a forthcoming special issue", p. 2).
6. §21, chamada da ESA para alvos adicionais.
   - Estava: "a observar dentro dos levantamentos principais"
   - Ficou: "a observar dentro dos levantamentos primários da Ariel"
   - Motivo: em §19 a matéria chama de "Levantamentos Principais" os Core Surveys, de nível 2. A chamada vale para os "main Ariel surveys" em geral (p. 2), e o mesmo nome causava confusão.
7. §24, segundo passo da escolha de alvos.
   - Estava: "O segundo é maximizar o número de planetas observados, a alavanca do levantamento ao longo desses eixos, ou as duas coisas."
   - Ficou: "O segundo é maximizar o número de planetas observados ou a alavanca do levantamento ao longo desses eixos, ou ainda as duas coisas."
   - Motivo: a vírgula fazia "a alavanca" parecer um aposto, como se fosse outro nome para o número de planetas. O original diz "the number of planets observed and/or the survey leverage" (p. 3).
8. §4 e §47, "instrumento".
   - Estava: "com o mesmo instrumento e do mesmo jeito" (§4); "registrado por um único instrumento" (§47)
   - Ficou: "com o mesmo telescópio e do mesmo jeito" (§4); "registrado por um único telescópio" (§47)
   - Motivo: a Ariel tem três fotômetros e três canais de espectrografia (p. 2). Um "único instrumento" contradiz §16 e §17.
9. §45, expressão final.
   - Estava: "O texto termina com a expressão que dá nome ao simpósio."
   - Ficou: "O texto termina com uma expressão que ecoa o nome do simpósio."
   - Motivo: o simpósio se chama "Unravelling the joint lives of Stars and Exoplanets" (p. 1). O texto fecha com "illuminating the joint lives of stars and their planets" (p. 5). A expressão ecoa o nome, mas não é a mesma.

### Suavização

1. §3, natureza do texto.
   - Estava: "Uma revisão de anais não traz observações novas nem análises inéditas, e esta não anuncia descoberta alguma."
   - Ficou: "Uma revisão como esta não traz observações novas nem análises inéditas, e o texto não anuncia descoberta alguma."
   - Motivo: generalização absoluta sobre todo texto de anais. A afirmação vale para este texto (resumo, p. 1).
2. §9, "ocultações".
   - Estava: "Cowan agrupa trânsitos e eclipses sob o nome de ocultações."
   - Ficou: "Ao estimar a produção diária da missão, Cowan fala em ocultações, termo que, no contexto, cobre trânsitos e eclipses."
   - Motivo: o texto não define o termo; ele só aparece em "four occultations or one phase curve per day" (p. 5). O sentido é inferência da reportagem (ver pendência 6).
3. §10, limite do tempo de observação.
   - Estava: "Todas essas técnicas esbarram num limite que nenhum orçamento resolve."
   - Ficou: "Todas essas técnicas esbarram num limite que o tamanho do telescópio não resolve."
   - Motivo: a fonte diz "regardless of its collecting area" (p. 1). Dinheiro para outro telescópio resolve o problema, e foi isso que Cowan e colegas propuseram em 2015.
4. §25, alvos difíceis.
   - Estava: "Os cem planetas seguintes exigem, cada um, mais trânsitos que os primeiros."
   - Ficou: "Os cem planetas seguintes exigem, em média, mais trânsitos que os primeiros."
   - Motivo: a frase explica o "more than double" (p. 3), mas a fonte não diz que vale para cada planeta.
5. §27, autoria do diagrama.
   - Estava: "que Cowan desenhou num diagrama."
   - Ficou: "que Cowan resume num diagrama."
   - Motivo: o texto não diz quem desenhou a figura (p. 3).
6. §37, efeito da fonte de luz do trânsito.
   - Estava: "O problema mais traiçoeiro vem das manchas e fáculas que o planeta não cobre"
   - Ficou: "Um problema mais sutil vem das manchas e fáculas que o planeta não cobre"
   - Motivo: Cowan não faz essa hierarquia; apresenta o TLSE com "on the other hand" (p. 4).
7. §39, erupções.
   - Estava: "que fazem a estrela brilhar muito mais durante minutos ou horas"
   - Ficou: "que fazem o brilho da estrela subir de repente durante minutos ou horas"
   - Motivo: o salto de brilho é grande no ultravioleta e em raios X, mas pequeno no visível em muitas erupções. "Muito mais" exagerava. É contexto externo.
8. §40, erupções e química.
   - Estava: "e a radiação das erupções altera a química das atmosferas que se pretende interpretar."
   - Ficou: "e a radiação das erupções pode alterar a química das atmosferas que se pretende interpretar."
   - Motivo: a fonte diz "may actually change" (p. 5).
9. §42, correção da rotação.
   - Estava: "como propuseram Cowan e colegas em 2012." / "impõe vínculos adicionais a esses parâmetros e estreita as distribuições"
   - Ficou: "segundo um trabalho de Cowan e colegas de 2012." / "pode impor vínculos adicionais a esses parâmetros e estreitar as distribuições"
   - Motivo: a fonte só cita Cowan et al. (2012), sem dizer que o trabalho propôs o método, e escreve "can provide additional constraints" (p. 5).
10. §43, conta de 4 × 6 horas.
    - Estava: "o que bate com as 6 horas típicas de cada evento."
    - Ficou: "o que, na conta da reportagem, bate com as 6 horas típicas de cada evento."
    - Motivo: a conferência é da reportagem, não de Cowan (pp. 1 e 5).
11. §46, tarefas até o lançamento.
    - Estava: "Antes disso, é preciso confirmar candidatos do TESS, manter as efemérides em dia, ampliar o catálogo estelar, estudar o efeito da SNR nos espectros de emissão e testar em escala de população os modelos de manchas, fáculas e erupções."
    - Ficou: "Até lá, há trabalho em curso para confirmar candidatos do TESS, manter as efemérides em dia e ampliar o catálogo estelar, e há lacunas apontadas por Cowan, como o efeito da SNR nos espectros de emissão e o teste, no nível da população, das fórmulas de escurecimento de limbo."
    - Motivo: Cowan não diz que tudo isso deve ficar pronto antes de 2030. O teste no nível da população que ele pede é o das parametrizações do escurecimento de limbo (p. 4). Para as erupções, ele não pede teste populacional.

### Completude

1. §16, faixa total.
   - Estava: (ausente)
   - Ficou: "No conjunto, resume Cowan, ela combina fotometria óptica em várias bandas e espectroscopia no infravermelho, cobrindo de 0,5 a 7,8 micrômetros."
   - Motivo: o dado central do resumo, 0,5–7,8 µm (p. 1), não aparecia como faixa única.
2. §28, caminho do diagrama.
   - Estava: "Seguindo as setas, a lista de candidatos alimenta o desenho dos levantamentos, que gera uma amostra de referência, observações simuladas e um calendário, com perguntas sobre a posição de cada alvo no céu e a data do lançamento."
   - Ficou: "Seguindo as setas, a caracterização dos sistemas passa pelo filtro da observabilidade, que depende do fluxo de luz da estrela e dos limites de guiagem, e forma a amostra de candidatos. Ela alimenta o desenho dos levantamentos, que gera uma amostra de referência, observações simuladas e um calendário, com perguntas sobre a posição de cada alvo no céu, as efemérides e a data do lançamento, até chegar a uma missão de referência."
   - Motivo: os quadros "Observability" (Stellar Flux, Guiding Limits) e "Design Reference Mission" e a pergunta "Ephemerides?" da figura (p. 3) não apareciam. Com o acréscimo, o parágrafo passou de 160 palavras e foi dividido em dois (§28 e §29) depois de "ficam no meio da cadeia".
3. §31, catálogo estelar.
   - Estava: "obtém, publica e reúne parâmetros uniformes para as estrelas da amostra, e o projeto ExoClock"
   - Ficou: "obtém, publica e reúne parâmetros uniformes para as estrelas da amostra, que depois entram nas versões seguintes da MCS, e o projeto ExoClock"
   - Motivo: dado da fonte omitido (p. 4).
4. §43, finalidade do catálogo.
   - Estava: "o que já motiva um catálogo estelar padronizado."
   - Ficou: "o que já motiva um catálogo estelar padronizado, para refinar a amostra de alvos e ajudar a interpretar os espectros."
   - Motivo: dado da fonte omitido (p. 5).

### Contexto externo acrescentado

1. §12, derrota do EChO.
   - Estava: "perdeu em 2014 a disputa por uma vaga no programa científico Cosmic Vision, da ESA, que ficou com a Plato"
   - Ficou: "perdeu em fevereiro de 2014 a disputa pela terceira vaga de missão de classe média, a M3, do programa científico Cosmic Vision, da ESA, que ficou com a Plato"
   - Motivo: precisão. Assim fica claro por que a Ariel é a M4. A data é a do comunicado da ESA, que escolheu a Plato em 19 de fevereiro de 2014; foi conferida por busca na web.

### Metadados

1. figuras.json, legenda_pt.
   - Estava: "confirmar candidatos" / "como a relação entre massa e composição." / "da redução dos espectros à modelagem estatística conjunta."
   - Ficou: "verificar e confirmar candidatos" / "como a relação entre massa e metalicidade, o teor de elementos mais pesados que hidrogênio e hélio." / "da redução à modelagem hierárquica, que ajusta ao mesmo tempo cada planeta e a população."
   - Motivo: a figura diz "Vet Candidate Planets", "Mass-metallicity relation" e "Data Reduction" (p. 3). A redução é dos dados e vem antes dos espectros. Metalicidade não é o mesmo que composição.
2. editorial.json, estimativa_palavras.
   - Estava: 5714
   - Ficou: 5847
   - Motivo: número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conferido em página da ESA guardada pela apuração (notícia de 12 de novembro de 2020 e ficha da missão de 22 de julho de 2022):

- §12: a pergunta do Cosmic Vision ("quais são as condições para a formação de planetas e o surgimento da vida"), a adoção ("passo que libera a construção") e a Ariel como quarta missão de classe média (notícia de 2020).
- §13: a Ariel como "primeira missão dedicada a medir a composição química e a estrutura térmica de exoplanetas, ligando-as ao ambiente da estrela hospedeira" (notícia de 2020).
- §1 e §14: órbita em torno de L2, a 1,5 milhão de km da Terra, do lado oposto ao Sol, e cobertura do céu inteiro a cada três meses (ficha de 2022). As duas páginas davam lançamento em 2029.
- §15: espelho primário elíptico de 1,1 por 0,7 metro (ficha de 2022).
- §16: os canais fotométricos fazem parte do módulo FGS, e dois deles também servem de sensores de guiagem (ficha de 2022).
- §17: o nome do AIRS, espectrômetro infravermelho (ficha de 2022).
- §18: precisão de 10 a 100 partes por milhão na queda de brilho (notícia de 2020 e ficha de 2022).
- §26: as atmosferas bem misturadas dos planetas mornos e quentes (notícia de 2020).
- §43: cerca de mil exoplanetas, "de rochosos a gigantes gasosos" (ficha de 2022; a notícia de 2020 fala em cerca de mil atmosferas, de superterras a gigantes gasosos).
- §46: citação de Theresa Lüftinger, traduzida do comunicado de 2020, em que o nome aparece grafado "Lueftinger". A frase original continua ("in turn helping us to better understand our own cosmic neighbourhood"), e o corte não suprime condição.

Confiança alta, conhecimento consolidado; nos casos marcados, conferido também por busca na web:

- §5: 51 Pegasi b, anunciado em 1995 por Michel Mayor e Didier Queloz, suíços, que dividiram metade do Nobel de Física de 2019.
- §7: sódio em HD 209458 b, com o Hubble, por Charbonneau e colegas em 2002; primeira luz térmica de exoplanetas, com o Spitzer, em 2005.
- §7: Sing et al. (2016), *Nature* 529, 59, com dez Júpiteres quentes (busca: ADS e ESA/Hubble). O artigo saiu na internet em dezembro de 2015, na edição de janeiro de 2016. Eric Agol, coautor de Cowan em 2011.
- §9: Knutson e colegas, primeiro mapa de temperatura de um exoplaneta (HD 189733 b, Spitzer, 2007).
- §11: o TESS foi lançado em abril de 2018.
- §12: o EChO disputou a vaga M3 e perdeu para a Plato em fevereiro de 2014 (busca: comunicado da ESA).
- §13: Giovanna Tinetti é da University College London. A fonte diz só "(UK)".
- §17: o NIRSpec da Ariel não tem relação com o instrumento homônimo do Webb. As bandas da água perto de 1,4 µm, do metano em 3,3 µm e do CO₂ em 4,3 µm. A definição de R.
- §21: anãs marrons, de cerca de 13 a 80 massas de Júpiter.
- §22: o Webb foi lançado em 25 de dezembro de 2021, numa parceria da NASA com a ESA e a CSA. O espelho de 6,5 m tem cerca de 25 m² (25,4 m², segundo a NASA).
- §25: os Júpiteres quentes têm órbitas de poucos dias e temperaturas que em geral passam de 1.000 K.
- §30: Urano e Netuno são proporcionalmente mais ricos em carbono que Júpiter e Saturno. A inversão térmica é como a da estratosfera terrestre, aquecida pelo ozônio.
- §36: A. V. R. Silva (2003) e A. Valio (2025) são a mesma pesquisadora, Adriana Valio, do CRAAM, na Universidade Presbiteriana Mackenzie, em São Paulo (busca: referências que registram as variantes do nome e páginas institucionais).
- §38: Rackham et al. (2018) tratam de planetas de anãs M; o título do artigo fala em "M-dwarf Transiting Planets".
- §39: TRAPPIST-1, anã ultrafria a cerca de 40 anos-luz, com sete planetas de tamanho próximo ao da Terra.
- §40: Segura et al. (2010), na *Astrobiology*, simularam uma erupção intensa sobre um planeta parecido com a Terra em órbita de anã M.
- Explicações didáticas que não estão na fonte: trânsito, espectros de transmissão e de emissão, eclipse secundário, curva de fase, SNR, recuperação espectral, temperatura de equilíbrio, escurecimento de limbo, manchas, fáculas, TLSE, erupções, obliquidade, parâmetro de incômodo, distribuição a posteriori, modelagem hierárquica, ferramentas agênticas, GO e DDT, comissionamento, "straw-man", espelho fora do eixo e sensibilidade do olho humano (0,4 a 0,7 µm).

Confiança média:

- Nomes completos deduzidos das iniciais das referências e da área de pesquisa: Mark (R.) Swain, do FINESSE (§11); Quentin Changeat (§22); Jennifer (A.) Burt (§26); Camilla Danielski (§33); Benjamin (V.) Rackham (§38); Antígona Segura (§40). São pesquisadores conhecidos nesses temas, mas os nomes não foram conferidos artigo por artigo.
- §40: "Boa parte dos planetas rochosos ao alcance dos telescópios atuais gira em torno de estrelas desse tipo". É uma generalização correta para os planetas rochosos temperados observáveis pelo Webb, mas não foi quantificada.

## 4. Pendências para o editor humano

1. Estágio de publicação: o texto é a versão 1 de um preprint de anais. O texto final dos anais do Simpósio 408 pode mudar e ainda não tem DOI próprio; o cabeçalho do PDF traz só um marcador de modelo ("00.0000/X000000000000000X"). Versão conferida: arXiv:2612.19346v1, de 11 de dezembro de 2026.
2. DOI do arXiv: a página do arXiv marcava o DOI 10.48550/arXiv.2612.19346 como "pending registration". A checagem não abriu o doi.org; segundo o dossiê, o endereço já redirecionava em 18 de dezembro.
3. Inconsistência da fonte sobre o espelho: o resumo fala em espelho de 1 metro e o corpo (p. 2), em área equivalente a um círculo de 0,9 m. A matéria explica as duas medidas com a ficha da ESA (elipse de 1,1 por 0,7 m), e a conta da seção 5 é coerente.
4. Datas de lançamento: o resumo diz 2031; a p. 2, "towards the end of 2031". As páginas da ESA consultadas são de 2020 e 2022 e diziam 2029. A página atual da missão na ESA não foi consultada.
5. Número de alvos: Cowan fala em "centenas" de gigantes (p. 5); a ESA, em cerca de mil exoplanetas, nas páginas de 2020 e 2022. A matéria atribui cada número à sua fonte e não afirma que a meta mudou. A matéria 05 de 13 de dezembro usa "uns mil", atribuído à ESA, e não há contradição.
6. Inferências da redação a conferir:
   - em §9 e §43, "ocultações" cobrindo trânsitos e eclipses; parte da literatura usa "occultation" só para o eclipse secundário, mas no contexto de "quatro ocultações ou uma curva de fase por dia" a leitura ampla é a mais provável. Atualização da rodada final: a própria notícia da ESA de 2020 usa "occultation" no sentido estrito, para a passagem por trás da estrela; a leitura ampla continua a mais provável, porque o maior levantamento previsto é o de trânsitos, mas é inferência. A postagem curta repetia a leitura ampla no parágrafo 16 ("passagens na frente ou atrás da estrela"); na revisão final da edição, a definição passou a "em que um astro encobre o outro", que vale nas duas leituras;
   - em §42, "É aqui que entram as três bandas fotométricas descritas lá atrás", ligando a "fotometria óptica simultânea" (p. 5) às bandas VISPhot, FGS1 e FGS2 (p. 2); a FGS2 já fica no infravermelho próximo;
   - em §6, "para que as diferenças medidas venham dos próprios planetas";
   - em §2, "cinco páginas de exposição" é a conta 7 − 2 das páginas informadas no arXiv.
7. Contexto confirmado só por resumo de busca na web: Adriana Valio e a Mackenzie (§36), a data da escolha da Plato (§12) e os dez Júpiteres quentes de Sing et al. (§7). As páginas não foram abertas.
8. Valores lidos em gráficos: nenhum número foi tirado da figura. As cores dos quadros (lilás, azul, verde, laranja) e os tipos de seta citados em §27, §28 e na legenda foram lidos na imagem.
9. Licença e direitos da figura: a versão do arXiv está sob CC BY 4.0; a página do arXiv aponta para creativecommons.org/licenses/by/4.0. A figura é do próprio texto e é reproduzida com o crédito pedido. A ilustração da sonda que abre o post do Astrobiology.com (ariel.jpg) não foi usada, porque sua origem e seu crédito não foram confirmados.
10. Endereços: o Astrobiology.com não foi aberto, porque o site bloqueou a sessão. Valeram o texto e o HTML do post salvos pela apuração. As páginas da ESA foram lidas nas cópias salvas pela apuração.
11. Erros tipográficos do original ("can be be masked", "runs out of easy target", "an Ariel surveys", p. 3–4) não afetam as citações da matéria, que parafraseia esses trechos.
12. Linha da revista da postagem curta: a ficha da edição pedia "O texto é uma revisão convidada para os anais do Simpósio 408 da União Astronômica Internacional e está disponível no arXiv." O validador só reconhece a linha que começa por "O estudo foi", "O estudo está" ou "O estudo será", e a postagem usa "O estudo foi escrito como revisão convidada para os anais do Simpósio 408 da União Astronômica Internacional e está disponível no arXiv." O conteúdo é o mesmo. Se o editor preferir a redação da ficha ao colar no blog, o total cai de 846 para 845 palavras.

## 5. Contas refeitas

1. Trânsito de um Júpiter diante do Sol (§8): (raio de Júpiter / raio do Sol)² = (69.911 km / 695.700 km)² = 0,1005² ≈ 0,0101, ou seja, cerca de 1%. Confere.
2. Área do espelho elíptico (§15): π × (1,1/2) × (0,7/2) = 3,1416 × 0,55 × 0,35 ≈ 0,605 m², ou "cerca de 0,60 m²". Diâmetro do círculo de mesma área: √(1,1 × 0,7) = √0,77 ≈ 0,877 m, ou "uns 0,88 m". É coerente com o 0,9 m de Cowan. Confere.
3. Comparação com a porta (§15): uma porta comum de 0,80 × 2,10 m tem 1,68 m², e 0,605 / 1,68 ≈ 0,36, "pouco mais de um terço". Com uma porta de 0,90 m (1,89 m²), daria 0,32, cerca de um terço. Aceitável.
4. Webb contra Ariel (§22): um círculo de 0,9 m tem π × 0,45² ≈ 0,636 m², ou "0,64 m²". Com 25 m², 25 / 0,636 ≈ 39,3; com 25,4 m², 25,4 / 0,636 ≈ 39,9. É coerente com o "40×" de Cowan. Confere.
5. Resolução (§17): com R = 20 em 1,5 µm, Δλ = 1,5 / 20 = 0,075 µm. Confere.
6. Precisão de 10 a 100 ppm (§18): 10 × 10⁻⁶ × 100.000 = 1 pessoa; 100 × 10⁻⁶ × 100.000 = 10 pessoas. Confere.
7. Cronograma (§20): 6 meses de comissionamento + 24 de transmissão + 12 de emissão + 3 de referência + 3 de ciência complementar = 48 meses = 4 anos. Confere com a missão primária de 4 anos (p. 2).
8. Kelvin para Celsius (§25): 1.000 K − 273,15 = 726,85 °C, ou "cerca de 730 graus Celsius". Confere.
9. Erro herdado do raio estelar (§32): Rp = R★ × √(profundidade do trânsito). Com a profundidade fixa, um erro relativo de 5% em R★ vira o mesmo erro de 5% em Rp. Confere.
10. Produção diária (§43): 4 ocultações × 6 horas = 24 horas, coerente com a duração típica de 6 horas (p. 1). Confere.
11. Produção anual (§44): 4 × 365 = 1.460 ocultações num ano inteiro. É conta da reportagem, apresentada como tal, num ano ideal sem curvas de fase nem pausas.
12. Prazo das listas de alvos (§46): lançamento perto do fim de 2031, menos 1 ano, dá por volta do fim de 2030. Confere com a regra "um ano antes do lançamento" (p. 2).
13. "Três décadas" (§5): de 1995 a 2026 são 31 anos. Confere.
14. "Três anos depois" (§7): de 2002 a 2005, 3 anos. Confere.
15. Micrômetro (§16): 1 µm = 0,001 mm. Confere.

## 6. Figuras

- fig01 (Figure 1, p. 3), fluxo de trabalho científico da Ariel. A imagem está inteira e é legível: tem os 16 quadros, os rótulos das setas e as setas cheias e tracejadas.
- Texto alternativo: confere. São 16 quadros: 1 lilás, 3 azuis (Exoplanet Theory, Survey Design, Population-Level Trends), 3 verdes (Data Reduction, Data Analysis, Hierarchical Modelling), 1 laranja (Ariel Observations) e 8 brancos.
- Legenda: comparada com a legenda original e com a imagem. Três ajustes, descritos na seção 2, Metadados. O resto confere:
  - lilás para a caracterização dos sistemas (o original usa roxo para "Target Characterization");
  - azul para o desenho dos levantamentos, a teoria e as tendências;
  - verde para o uso dos dados;
  - laranja para as observações da Ariel, no meio da cadeia;
  - setas tracejadas nas ligações de ida e volta.
  - A legenda não cita outra figura pelo número.
- Crédito: "Crédito: Cowan (2026), anais do Simpósio 408 da IAU, arXiv:2612.19346 · CC BY 4.0". É o formato pedido pela ficha, com autor, ano, veículo e estágio, identificador e licença.
- Marcador [[FIGURA:fig01]]: está depois de §27, que apresenta o diagrama e suas cores, e antes de §28 a §30, que seguem as setas e explicam os quadros. A posição está correta e não foi mudada.

## 7. Rodadas finais

Auditoria de fechamento feita em 18 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit. Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.847 palavras, 47 parágrafos). Os números de parágrafo continuam valendo, porque nenhuma rodada posterior juntou nem dividiu parágrafos. As contagens mudaram e estão na linha "Estado final", no fim desta seção.

### O que a revisão de texto mudou

- A revisão mexeu em 44 dos 47 parágrafos (só §24, §29 e §33 ficaram intactos), com cerca de 200 trocas pontuais, e levou a reportagem de 5.847 para 6.009 palavras.
- O grosso foi de estilo. Frases longas foram partidas, e siglas ganharam a forma por extenso (IAU, SNR, DDT, TOIs, FGS, FINESSE). Termos em inglês foram para o itálico. Entraram explicações curtas: desvio Doppler, curva de luz, albedo, recuperação espectral, inclinação linear. A analogia da película e dos azulejos foi reescrita.
- Todas as frases alteradas com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram comparadas, uma a uma, com o PDF e com as páginas da ESA guardadas pela apuração. Conferem, entre outras:
  - a edição dos anais por G. Buldgen, A. Vidotto e A. Miglio (§2);
  - "mais de duas décadas" de estudo de atmosferas, de 2002 a 2026 (§7);
  - "a duração da observação é ditada pela velocidade orbital" (§10, "depends on", p. 1);
  - "Foi esse gargalo que levou Cowan e colegas" (§11, "This motivated", p. 1);
  - os 18 pesquisadores da Equipe Científica (§13);
  - os dois canais fotométricos que também servem de sensores de guiagem (§16, ficha da ESA);
  - 0,075 µm para R = 20 em 1,5 µm (§17);
  - a estabilidade de 10 horas como requisito e a de 72 horas como meta (§18);
  - o cronograma de 6 meses, 2 anos, 1 ano e 2 × 3 meses (§20);
  - a conta 25/0,64 ≈ 39 (§22);
  - a palavra "mais" em itálico no original, conferida na imagem da p. 3 (§25);
  - "fica simples", para "straightforward" (§31);
  - "provavelmente afinaria" (§34) e "pode ajudar a delimitar" (§36), que não passam do grau de certeza da fonte.
- As suavizações e correções da checagem (seção 2) sobreviveram à revisão, com uma exceção, corrigida abaixo.
- Três frases mudaram de sentido e foram corrigidas nesta rodada:
  1. §43, conta das 24 horas.
     - Estava: "Com as 6 horas típicas de cada evento, a conta fecha nas 24 horas do dia."
     - Ficou: "Pela conta da reportagem, com as 6 horas típicas de cada evento, as quatro ocultações preenchem as 24 horas do dia."
     - Motivo: a revisão tirou a atribuição "na conta da reportagem", que a checagem tinha posto (seção 2, suavização 10). Depois de "Nas estimativas de Cowan", a conta parecia dele.
  2. §13, primeira missão dedicada.
     - Estava: "Na apresentação oficial, a Ariel é também a primeira missão dedicada"
     - Ficou: "Na apresentação oficial da ESA, a Ariel aparece também como a primeira missão dedicada"
     - Motivo: a versão conferida dizia "A ESA apresenta a Ariel como". A revisão transformou a apresentação da agência em afirmação da reportagem e tirou o nome da ESA.
  3. §39, anãs vermelhas.
     - Estava: "e são comuns nas anãs M ativas, conhecidas como anãs vermelhas."
     - Ficou: "e são comuns nas anãs M, as chamadas anãs vermelhas, sobretudo nas mais ativas."
     - Motivo: a frase dava a entender que só as anãs M ativas se chamam anãs vermelhas. Toda anã M é anã vermelha.
- Duas correções não vieram da revisão:
  1. §1, duração do trânsito.
     - Estava: "Durante umas seis horas, a silhueta escura bloqueia uma fração mínima da luz"
     - Ficou: "Durante algumas horas, a silhueta escura bloqueia uma fração mínima da luz"
     - Motivo: as 6 horas de Cowan são a duração típica de uma sequência de observação de trânsito ou eclipse (p. 1), que inclui o tempo antes e depois da passagem. O trânsito de um Júpiter quente, em si, dura em geral de 2 a 3 horas (contexto, conhecimento consolidado). §10 continua com as 6 horas, atribuídas a Cowan.
  2. §23, apóstrofo.
     - Estava: "Director's"
     - Ficou: "Director’s"
     - Motivo: apóstrofo curvo.

### Postagem curta e kit

- Postagem curta: todos os números, nomes, datas e as duas citações foram conferidos contra a matéria e o PDF. Conferem:
  - lançamento no fim de 2031, seleção em março de 2018 e adoção em novembro de 2020;
  - 1,5 milhão de km, da ESA, e "quase quatro vezes a distância até a Lua", pela conta 1.500.000 / 384.400 ≈ 3,9;
  - espelho de 1 metro, faixa de 0,5 a 7,8 µm, três bandas e três espectrógrafos;
  - 6 horas e de 1 a 3 dias, as 40 vezes a área coletora e o cronograma de 4 anos;
  - TRAPPIST-1 citada como exemplo de anã vermelha, estrela pequena e fria (a distância ficou só na reportagem);
  - as duas citações, fiéis à p. 4 e à p. 5;
  - as ressalvas e o lançamento em 2029 nas páginas da ESA.
  O "Saiba mais" é igual ao DOI de fonte.json. A palavra-chave "missão Ariel" e as quatro secundárias aparecem no texto. As aspas são curvas, e o estágio é o de revisão convidada para anais, sem dados novos.
- Três correções na postagem:
  1. Parágrafo 8.
     - Estava: "Cada trânsito ou eclipse típico leva 6 horas"
     - Ficou: "Observar um trânsito ou eclipse típico leva 6 horas"
     - Motivo: o mesmo de §1. As 6 horas são da observação, não da passagem.
  2. Parágrafo 10.
     - Estava: "Cowan prevê 6 meses de testes"
     - Ficou: "Cowan esboça 6 meses de testes"
     - Motivo: o cronograma é um "straw-man", esboço (p. 2).
  3. Parágrafo 16.
     - Estava: "Cowan propõe aprendizado de máquina e inteligência artificial para dar conta do volume."
     - Ficou: "Cowan cita aprendizado de máquina e inteligência artificial como saídas para o volume."
     - Motivo: Cowan enumera saídas de outros trabalhos (Yip e colegas; Panek e colegas, p. 5). A proposta não é dele.
- Linha da revista: mantida como "O estudo foi escrito como revisão convidada…", porque o validador exige o começo "O estudo foi". Ver pendência 12.
- Kit (kit.json): título SEO, alternativos, linha fina, meta-descrição, manchete, meta-texto e briefing foram conferidos. Nenhum promete mais que a fonte. As posições do briefing (antes dos parágrafos 1, 6 e 13) conferem com a postagem.
  - meta_texto, parágrafo 1:
    - Estava: "telescópio da ESA"
    - Ficou: "telescópio da Agência Espacial Europeia"
    - Motivo: sigla sem explicação.
  - meta_texto, parágrafo 2:
    - Estava: "manchas, fáculas, erupções e rotação"
    - Ficou: "manchas, regiões brilhantes, erupções e rotação"
    - Motivo: termo técnico sem explicação.
  - seo.contagem_palavras: de 816 para 817.
  - As aspas simples retas do título SEO ('régua e ruído') foram mantidas, porque essa é a convenção do formato para o título SEO e o blog as aceita.
- Metadados (editorial.json):
  - linha_fina:
    - Estava: "Em revisão para os anais de um simpósio da IAU, Nicolas Cowan, da McGill, detalha o plano da missão, com lançamento previsto para o fim de 2031"
    - Ficou: "Em revisão para um simpósio da União Astronômica Internacional, Nicolas Cowan, da McGill, detalha o plano da missão, prevista para voar no fim de 2031" (150 caracteres)
    - Motivo: sigla sem explicação.
  - chamada_redes: "simpósio da IAU" passou a "simpósio da União Astronômica Internacional" (333 caracteres).
  - estimativa_palavras: de 6.009 para 6.019.
- Conferidos sem mudança:
  - tags_blog e tags_maiusculas são idênticas, com 30 itens em maiúsculas;
  - veiculo_curto e licenca_curta estão presentes e são publicáveis;
  - o crédito da figura traz autor, ano, veículo e estágio, identificador e licença;
  - a legenda não cita figura pelo número;
  - nenhum arquivo da pasta traz caminho de máquina, e-mail ou anotação de trabalho.

### Alterado por último sem nova conferência independente

As correções desta seção (§1, §13, §23, §39 e §43 da reportagem, parágrafos 8, 10 e 16 da postagem, meta-texto, linha fina e chamada para redes) foram feitas e conferidas contra a fonte pelo próprio auditor, mas não passaram por uma segunda leitura independente. A postagem curta e o kit foram escritos depois da checagem, e esta auditoria foi a única conferência deles.

Estado final: reportagem com 6.019 palavras, 47 parágrafos e 1 figura; corpo da postagem com 817 palavras e 18 parágrafos; total da postagem, contando intertítulo, linha da revista e "Saiba mais", de 847 palavras; validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.

Revisão final da edição: (1) post-blog.md, parágrafo 8: “já revelou milhares de planetas em trânsito” → “já reuniu milhares de candidatos a planeta”. A frase de Cowan (“The TESS mission has revealed thousands of planets”, p. 1) aparecia como fato da redação, sem atribuição. O próprio Cowan chama esses alvos de “candidate planets” (p. 3), e a matéria 06 desta edição dá 8.175 candidatos, 1.028 deles confirmados. (2) materia.md, §11: “constata o texto” → “afirma o texto”, para manter a citação da p. 1 atribuída sem que a redação endosse o número. (3) post-blog.md, parágrafo 14: “comuns em anãs vermelhas como TRAPPIST-1, a cerca de 40 anos-luz” → “comuns em anãs vermelhas, estrelas pequenas e frias, como TRAPPIST-1”. O termo não era explicado na primeira menção, como pede o prompt 03. A distância é contexto da redação, ausente da p. 5, e saiu para a explicação caber no teto de 850 palavras; continua na reportagem (§39). (4) post-blog.md, parágrafo 16: “ocultações, passagens na frente ou atrás da estrela” → “ocultações, em que um astro encobre o outro”. Cowan não define o termo (p. 5, “four occultations or one phase curve per day”), e a notícia da ESA de 2020 o usa no sentido estrito; a definição genérica vale nas duas leituras (pendência 6). (5) materia.md, §12: “A vaga ficou com a Plato, caçadora de planetas” → “A vaga ficou com o PLATO, sigla em inglês de trânsitos planetários e oscilações de estrelas, um caçador de planetas”. A grafia passa a ser a da matéria 06 desta edição e a da edição de 7 de dezembro, no masculino e em caixa-alta, com a sigla explicada na primeira vez. Cowan não cita a missão, que entra como contexto. (6) editorial.json, linha_fina: “Em revisão para um simpósio […], prevista para voar no fim de 2031” → “Numa revisão para um simpósio […], que deve voar no fim de 2031” (147 caracteres). “Em revisão” podia ser lido como texto sob avaliação, e a fonte é uma revisão convidada para anais (p. 1 e campo de comentários do arXiv); o lançamento confere com a p. 2. (7) Contagens regravadas: editorial.json, estimativa_palavras de 6.019 para 6.030; kit.json, seo.contagem_palavras de 817 para 816. Para não ficarem desatualizados, mudaram também a pendência 6, a pendência 12 (com a linha da ficha, o total cai agora de 846 para 845) e o item sobre TRAPPIST-1 na lista “Postagem curta e kit” desta seção. Todos os achados confirmados foram aplicados, cada problema uma vez. As páginas da matéria e a página única da edição precisam ser montadas de novo.

Estado final: reportagem com 6.030 palavras, 47 parágrafos e 1 figura; corpo da postagem com 816 palavras e 18 parágrafos; total da postagem, contando intertítulo, linha da revista e "Saiba mais", de 846 palavras; validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.
