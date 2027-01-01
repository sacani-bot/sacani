[IMAGEM 1]

Programas de inteligência artificial treinados com parte de um banco de 1.689 simulações já imitam o clima de exoplanetas, mundos fora do Sistema Solar, com erro médio menor do que a diferença entre dois modelos climáticos de referência, segundo um novo estudo.

Isso importa porque a busca por vida depende do clima. O oxigênio na atmosfera de um planeta distante pode vir de organismos ou da simples quebra da água pela luz da estrela, e separar as duas hipóteses exige saber como aquele mundo funciona.

O banco se chama ThousandWorlds, “mil mundos” em inglês, mas nenhum deles foi observado. São planetas de computador, cobertos por um oceano global e com rotação travada: um lado vive em dia permanente e o outro, em noite sem fim, como a Lua, que mostra sempre a mesma face à Terra.

A equipe tem sete autores, de universidades do Reino Unido e dos Estados Unidos. O primeiro é Edward Stevenson, da Universidade de Cambridge, e o grupo inclui pesquisadores de Oxford, Bristol, Exeter, Colorado em Boulder e Purdue. O trabalho foi aceito na NeurIPS 2026, conferência de inteligência artificial.

[IMAGEM 2]

As simulações saem de modelos climáticos globais, parentes dos programas de previsão do tempo. Eles dividem o planeta em células e calculam, passo a passo, temperatura, umidade, ventos, nuvens e radiação. Cada resultado do banco reúne até 53 mapas, em grade de 32 por 64 pontos.

O problema é o preço. Uma única simulação consome tipicamente de 10 mil a 1 milhão de horas de trabalho de um núcleo de processador. No limite superior, um núcleo sozinho levaria cerca de 114 anos para terminar a conta, mais do que uma vida humana.

Daí o interesse pelos emuladores, programas que aprendem com simulações prontas e estimam o resultado de uma nova. Funcionam como o cozinheiro que provou mil pratos e adivinha o sabor de uma receita pelos ingredientes, sem acender o fogão. Quando ela foge do que ele conhece, o palpite piora.

Faltava o livro de receitas. As simulações existiam, mas “estão espalhadas por estudos em formatos incompatíveis”, escreveram os autores no artigo. A equipe juntou resultados de cinco modelos, rodou 424 simulações sob medida para preencher lacunas e pôs tudo no mesmo padrão, com acesso aberto.

Os planetas do núcleo do banco têm de 0,7 a 1,75 vez o raio da Terra e giram uma vez a cada 1 a 200 dias. A pressão na superfície vai de metade a cinco vezes a terrestre, aproximadamente, e o gás carbônico, de zero a 100% do ar.

## Dez métodos na mesma prova

Com os dados prontos, a equipe pôs dez métodos para prever climas que não tinham visto no treino. Venceu o GPLFR, baseado em processos gaussianos, técnica estatística que supõe que planetas parecidos têm climas parecidos e informa a margem de incerteza de cada previsão.

Ele superou as redes neurais do teste, o tipo de programa por trás de boa parte da inteligência artificial atual. Na média das variáveis, seu erro ficou em 46% do cometido por quem chutasse sempre o clima médio do treino. O método foi criado por parte dos próprios autores.

A prova mais reveladora usou planetas simulados por dois modelos de referência, o UM, britânico, e o ExoCAM, americano. Os dois discordam entre si, como institutos de meteorologia que dão previsões diferentes para a mesma cidade. O erro do GPLFR equivaleu, em média, a 67% dessa discordância.

Errar menos do que os modelos divergem não garante acertar o clima real. O gabarito da prova também é uma simulação, e, se os modelos falharem juntos, o emulador falhará com eles. Nenhum termômetro mediu esses mundos.

[IMAGEM 3]

O banco vai de planetas totalmente congelados a estufas úmidas, carregadas de vapor, e alguns deles são bem mais difíceis de imitar. Num dos casos, o erro na temperatura da superfície chegou a cerca de cinco vezes a discordância entre os dois modelos de referência para o mesmo planeta.

Na temperatura da superfície, o melhor método erra 9,9 °C, mais ou menos a distância entre uma tarde amena e uma de calor forte. O valor “é grande o bastante para afetar avaliações de habitabilidade”, escreveram os autores no artigo. Perto do ponto de congelamento, pode separar mar de gelo.

Há outras ressalvas. Ficaram de fora planetas secos, de órbita alongada ou sem rotação travada, e cerca de dois terços das simulações vêm de um modelo mais simples, o ExoPlaSim. Os testes reúnem no máximo 128 simulações, número pequeno para desempatar métodos de desempenho parecido.

Mesmo assim, os autores avaliam que os emuladores provavelmente já servem para mapear tendências e escolher alvos de observação. A ideia é varrer muitos planetas possíveis com rapidez e guardar os supercomputadores para os casos que merecem a conta completa.

O convite agora está aberto a quem quiser baixar os dados, testar ideias novas e ajudar a prever o tempo em lugares onde ninguém ainda precisou de guarda-chuva.

O estudo foi aceito na conferência NeurIPS 2026 e está disponível no arXiv.

Saiba mais: https://doi.org/10.48550/arXiv.2606.18338
