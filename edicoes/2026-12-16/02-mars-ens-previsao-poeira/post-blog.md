[IMAGEM 1]

Um programa de inteligência artificial chamado Mars-ENS prevê o tempo e a poeira em Marte até 10 sóis, os dias marcianos, e erra menos que referências simples em 95% das combinações de variável e prazo, mas só antecipa tempestades globais de poeira já vistas no treino, segundo um novo estudo.

A previsão do tempo em Marte é uma necessidade prática. A densidade do ar, os ventos e a poeira definem a segurança do pouso, e a temperatura, a pressão e o vento junto ao chão governam o calor e a energia das sondas no solo.

A poeira é o maior perigo. Todo ano marciano surgem tempestades de poeira regionais, e em alguns elas se fundem num evento global que cobre a maior parte do planeta por meses. Em 2018, uma delas elevou acima de 8 a profundidade óptica, medida de quanto a poeira bloqueia a luz, no local do jipe-robô Curiosity.

Nesse céu, pelas contas da reportagem, só 0,03% da luz solar direta chega ao chão, um raio em 3 mil. A mesma tempestade calou o Opportunity, da NASA, movido a energia solar, que transmitiu pela última vez em 10 de junho de 2018.

O Mars-ENS é obra de um único pesquisador, Minjong Cheon, do Departamento de Ciência da Computação da Korea National Open University, em Seul, na Coreia do Sul. Ele depositou o trabalho no arXiv, repositório aberto de artigos científicos, em 13 de dezembro de 2026.

A rede neural aprendeu com a OpenMARS, reanálise que reconstitui o tempo passado num modelo físico corrigido com dados de orbitadores da NASA. A grade tem 5 graus, 296 quilômetros no equador pelas contas da reportagem, e 35 níveis de altura.

[IMAGEM 2]

Na Terra, serviços meteorológicos rodam várias versões ligeiramente diferentes de cada previsão, porque “uma previsão única não traz nenhuma informação sobre a própria confiabilidade”, escreveu Cheon no artigo. A média dessas versões costuma errar menos que cada uma, e a distância entre elas mede a incerteza.

O Mars-ENS gera um conjunto de 50 versões, chamadas membros, com uma única rede e o dropout, técnica que desliga ao acaso 10% dos neurônios artificiais a cada passo. É como consultar 50 vezes o mesmo especialista, cada vez com um pedaço diferente da memória apagado.

Com 20 milhões de parâmetros, os números que ajusta ao aprender, a rede treinou em 7,7 horas numa placa gráfica e entrega as 50 previsões em uns três segundos. Para o teste final, Cheon lacrou dois anos marcianos, de 2017 a 2021, como uma prova que o aluno não pode espiar.

Somadas as 1.062 previsões, o conjunto quase sempre bateu a persistência, que aposta que nada muda, e a climatologia, que repete a média da época. O erro na pressão foi de 3,1 pascals a um sol e 8,5 a dez sóis, 1,4% da pressão média marciana, pelas contas da reportagem.

## A tempestade que a rede não viu

Fora das grandes tempestades, o conjunto apontou onde a poeira tendia a aumentar, com área sob a curva ROC, nota de acerto em que 0,5 equivale a um palpite às cegas e 1 à perfeição, de 0,74 a 0,85. A tempestade de 2018, guardada para a prova, foi outra história.

As tempestades de 2001 e 2007 estavam no treino, e nelas o modelo acompanhou a poeira de perto. Em 2018, numa previsão iniciada durante o crescimento, manteve a profundidade óptica média perto do valor inicial, 0,39, enquanto a reanálise subia para cerca de 1,5 em 10 sóis.

Quando recebeu a poeira da reanálise a cada passo, o Mars-ENS reproduziu o solo esfriando de dia e a média atmosfera aquecendo, com erros, nas camadas médias e altas, de 18% a 33% menores que os da previsão sem essa ajuda. A rede aprendeu como o ar reage à poeira.

Faltava saber se ela prevê o crescimento em si. Cheon retreinou o modelo do zero duas vezes, uma sem o ano da tempestade de 2001 e outra sem o de 2007, e testou cada versão na tempestade que faltava. Nas oito previsões testadas, o crescimento sumiu.

Por dentro da rede, um autoencoder esparso, ferramenta que separa a atividade interna em poucos ingredientes, ligou o crescimento previsto a 10 de 2.048 características. Algumas só se acendiam no ano de uma tempestade de treino, como se parte das pistas fosse a data no cabeçalho da prova.

[IMAGEM 3]

Com só três tempestades globais na reanálise, “escores que incluem uma tempestade vista no treino medem memória em vez de previsão”, escreveu o autor no artigo. Daí a importância da prova lacrada.

O artigo é um preprint de autor único, sem revisão por pares, e quase tudo foi medido contra a reanálise, com a pressão da sonda InSight como única medida de chão. O conjunto é confiante demais, e o código só sai após a publicação.

A próxima tempestade global, que um dia voltará a envolver Marte numa temporada de poeira do sul, será o exame sem gabarito capaz de mostrar se máquinas assim aprenderam a prever ou apenas a lembrar.

O estudo foi divulgado no arXiv e ainda não passou por revisão por pares.

Saiba mais: https://doi.org/10.48550/arXiv.2612.20405
