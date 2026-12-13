[IMAGEM 1]

Um filtro que compara sete feixes do radiotelescópio FAST, a antena chinesa de 500 metros, reduziu 761.896 alarmes do feixe apontado para a estrela K2-18 a 5.257 trilhas para inspeção, e nenhuma virou candidata crível a tecnoassinatura, um sinal produzido por tecnologia, segundo um novo estudo.

O resultado sobre K2-18 é nulo; o interesse está no método. Buscas de tecnoassinaturas em rádio produzem montanhas de candidatos, e a interferência de origem humana, de satélites, radares e aviões, é a principal adversária. O artigo propõe uma peneira com regras explícitas e perdas medidas.

K2-18 é uma anã M, estrela menor e mais fria que o Sol, a 38,03 parsecs, cerca de 124 anos-luz. Seu planeta K2-18 b, descoberto em 2015 pela missão K2 do telescópio espacial Kepler, da NASA, tem uns 2,37 raios terrestres e órbita de 32,94 dias.

A fama do planeta vem da atmosfera: em 2023, uma equipe de Cambridge relatou com o telescópio James Webb um indício fraco de sulfeto de dimetila, molécula produzida na Terra sobretudo por organismos marinhos, leitura contestada por outros grupos. O artigo trata esses estudos como independentes de sua busca.

A escuta em rádio pergunta outra coisa: se chegou de lá, nos minutos observados, certo tipo de sinal artificial. Como o FAST não separa os planetas da estrela, a resposta vale para o sistema inteiro, incluindo o candidato a segundo planeta, K2-18 c.

O trabalho é de oito pesquisadores da Universidade de Dezhou e da Universidade Normal de Pequim, com Zhen-Zhao Tao como primeiro autor. Parte do grupo faz SETI, a busca por inteligência extraterrestre, com o FAST há anos, já comparando feixes para separar o alvo do resto do céu.

O FAST, sigla em inglês de Radiotelescópio Esférico de Abertura de Quinhentos Metros, ocupa uma depressão de calcário em Guizhou. Seu receptor tem 19 feixes, como 19 ouvidos voltados para pontos vizinhos do céu, cada um cobrindo uns 3 minutos de arco, um décimo do diâmetro da Lua cheia.

O feixe central, M01, apontou para K2-18, e seis vizinhos, fora do alvo, serviram de referência. Pense num técnico de som que, num estádio lotado, quer flagrar um sussurro no palco: o que soa em todos os microfones costuma vir dos alto-falantes; interessa o que só o principal capta.

[IMAGEM 2]

Um sinal de banda estreita concentra a energia em poucos hertz, coisa rara na natureza. Se transmissor e antena aceleram um em relação ao outro, a frequência escorrega aos poucos, como a sirene da ambulância que passa; é a deriva de frequência, um efeito Doppler.

As escutas ocorreram em 9 de maio, 10 de julho e 18 de julho de 2025, somando uns 40 minutos de céu. Os 500 megahertz vasculhados viraram 67.108.864 canais de 7,45 hertz; pelas contas da reportagem, quase 27 mil deles cabem num canal de FM.

## A peneira de sete feixes

O programa de busca BLISS registrou 761.896 detecções só no feixe central, das quais 635.973 ficaram depois do corte das bordas da banda. Uma pré-seleção descartou tudo o que tinha par num feixe de referência, com frequência e deriva parecidas, e sobraram 169.476.

Vem então a novidade: o método compara cada trilha restante com um teto tirado dos seis vizinhos e calcula duas pontuações, o excesso de energia ao longo dela e sua persistência no tempo. Um algoritmo de agrupamento por densidade, o HDBSCAN, reúne candidatos de pontuações parecidas em famílias.

Regras fixas, que mantêm ou descartam cada família inteira, deixaram no fim 5.257 trilhas, um corte de 99,31% contando as bordas. É como reduzir o público de quase dez Maracanãs lotados ao de um ginásio com uns 5 mil lugares, que uma pessoa consegue percorrer rosto por rosto.

Encolher a lista é fácil; difícil é medir quanto do sinal procurado vai junto. A equipe agiu como inspetores de aeroporto que escondem objetos de teste nas malas e injetou 3.000 sinais sintéticos numa cópia dos dados do feixe central, mil por sessão, antes da busca automática.

Dos 3.000 sinais plantados, 2.815 chegaram ao fim, ou 93,83%. Nas sessões de julho, julgadas com regras criadas em maio, a recuperação foi de 95,75%. Comparado a julgar cada candidato sozinho, o agrupamento reduziu os candidatos retidos na cópia de teste de 13.882 para 8.122, perdendo só duas recuperações.

[IMAGEM 3]

Restou o olho humano. Um dos autores examinou as 5.257 trilhas nos sete feixes, e a inspeção “não encontrou nenhum candidato de banda estreita crível com deriva de frequência aproximadamente linear”, escreveram os autores no artigo. Uma busca independente com o programa turboSETI chegou ao mesmo resultado.

O artigo aponta limites. Os 93,83% valem para sinais relativamente fortes, postos só no feixe central, e nada dizem sobre sinais fracos, perto do limiar de detecção. “Três observações curtas não podem excluir emissão intermitente ou de outro modo não testada”, escreveram os autores no artigo.

Com o código público, falta submeter a peneira, como reconhecem os autores, a sinais mais fracos e espalhados pela banda inteira, e K2-18 continua à espera de escutas mais longas.

O estudo foi aceito para publicação na revista The Astronomical Journal e está disponível no arXiv.

Saiba mais: https://doi.org/10.48550/arXiv.2612.05154
