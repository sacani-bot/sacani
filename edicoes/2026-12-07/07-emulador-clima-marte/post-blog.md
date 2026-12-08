[IMAGEM 1]

Um programa de inteligência artificial chamado Mars 2.0, treinado para imitar um modelo climático do Marte antigo, roda em 27 segundos um ano simulado que o modelo calcula em umas oito horas num núcleo de processador e erra pouco fora do treino, embora achate as estações, segundo um novo estudo.

Isso importa porque a história do clima de Marte segue em disputa. Para saber se o planeta de 3,7 bilhões de anos atrás era quente e úmido, com chuva e rios, ou frio e gelado, com degelos breves, é preciso simular muitas combinações de atmosfera e órbita.

As pistas são vales ramificados, fotografados pela sonda Mariner 9 em 1971 e 1972, e lagos secos. Para os autores, são talvez a evidência mais robusta de um clima muito diferente, mas os dois cenários produzem vales quase idênticos.

O trabalho, aceito num workshop da NeurIPS, conferência de inteligência artificial, está no arXiv, repositório aberto de artigos. Assinam Kartik Karpenko, da Los Altos High School, escola de ensino médio da Califórnia, Karthik Kashinath e Thorsten Kurth, da NVIDIA, e James W. Head III, da Brown University.

Cada cenário se testa com modelos climáticos globais, que dividem a atmosfera em caixas e resolvem as equações do ar, da luz e do calor. O deste estudo, o Generic Planetary Climate Model, gasta um expediente inteiro num núcleo de processador por ano marciano, de 687 dias terrestres.

O Mars 2.0 é uma rede neural, programa que aprende padrões com exemplos, e age como um aprendiz diante de um mestre. Não conhece as equações, só os resultados do modelo, e aprende a prevê-los em passos de seis horas marcianas, cada um partindo do anterior.

A prova usa a obliquidade, a inclinação do eixo de rotação, que regula a força das estações. A da Terra, estabilizada pela Lua, oscila entre 22,1° e 24,5°. A de Marte, hoje de 25,2°, já variou dezenas de graus, criando climas diferentes.

A equipe simulou um Marte com 1 bar de gás carbônico, quase a pressão do nível do mar terrestre, e um Sol jovem com 75% do brilho atual, em cinco inclinações. A rede treinou só com 25° e 33,5°, e as outras três ficaram para o exame final.

Para dar nota, rodaram uma simulação gêmea, com a atmosfera levemente perturbada. Pelo efeito borboleta, as duas divergem no tempo do dia a dia, mas mantêm o clima. Se a rede erra tanto quanto a gêmea, a razão entre os erros fica perto de 1.

No terreno conhecido, o Mars 2.0 se portou como mais uma gêmea, com razão de 0,99 a 1,03 a 25° e de 1,06 a 1,10 a 33,5°. O ciclo anual da temperatura da superfície saiu só 1% a 3% mais amplo.

## A prova fora do treino

[IMAGEM 2]

A primeira prova inédita foi a interpolação, a 29,25°, no meio das inclinações conhecidas, como ler entre duas marcas de uma régua. A razão subiu para 1,22 a 1,27, e o ciclo anual saiu 2% a 5% mais amplo, perto do treino.

Mais dura foi a extrapolação, além do fim da régua, a 37,75° e 42°. A razão ficou entre 1,24 e 1,31, mas a rede amorteceu em 6% a 9% o ciclo anual da temperatura. “Esse amortecimento é o sinal mais claro de erro de extrapolação”, escreveram os autores no artigo.

A última prova foi o Marte atual, com pressão umas 170 vezes menor, órbita alongada e temperatura do ar guiada pela poeira. A referência foi a OpenMARS, reanálise que combina modelo e dados de sondas para reconstruir o tempo marciano de 1999 a 2015.

Após um ajuste fino, um retreino curto com 1,68 ano marciano da OpenMARS, pouco mais de três anos terrestres, o equivalente a 8% do primeiro treino, a rede rodou estável por 5,97 anos marcianos. Errou 1% na amplitude do ciclo anual da temperatura e 0,4 grau na fase, menos de um dia marciano.

[IMAGEM 3]

O ponto cego é a poeira, que a rede não representa. Como só a luz do Sol muda ano a ano em suas entradas, ela repete anos quase idênticos e não viu a tempestade global de poeira de 2007, que derrubou a energia dos robôs Spirit e Opportunity.

Numa placa gráfica A100, a rede é cerca de 1.070 vezes mais rápida que o modelo num núcleo, um café expresso contra um expediente inteiro. Pelas contas da reportagem, um ciclo completo de inclinação do eixo, de uns 120 mil anos terrestres, caberia em menos de 20 dias, contra 58 anos do modelo.

O trabalho passou pela avaliação de um workshop, mais leve que a de uma revista, e vale para uma única configuração do modelo. Como a atmosfera real do Marte antigo é desconhecida, “nossa análise se limita a avaliar a generalização entre estados climáticos simulados”, escreveram os autores no artigo.

O próximo passo é um ciclo inteiro de inclinação, e atmosferas com outros gases, como o hidrogênio, talvez venham depois, em busca do que aqueceu o Marte antigo o bastante para a água correr.

O estudo foi aceito no workshop Sim2Science da conferência NeurIPS 2026 e está disponível no arXiv.

Saiba mais: https://doi.org/10.48550/arXiv.2612.00007
