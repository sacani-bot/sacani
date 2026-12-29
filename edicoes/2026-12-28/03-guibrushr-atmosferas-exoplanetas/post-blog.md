[IMAGEM 1]

Um programa gratuito junta numa só janela de computador as etapas para ler atmosferas de exoplanetas, os planetas de outras estrelas, e, testado com o gigante WASP-77Ab, chegou a valores de água, monóxido de carbono e razão carbono/oxigênio compatíveis com os já publicados, segundo um novo estudo.

A composição dessas atmosferas, sobretudo a metalicidade, fração de elementos mais pesados que o hélio, e a razão carbono/oxigênio, guarda pistas de onde e como cada planeta se formou. Dados do solo e do espaço se completam, mas analisá-los juntos costuma pedir uma corrente de programas separados.

O GUIBRUSHR, sigla em inglês de Interface Gráfica de Usuário para Recuperação Bayesiana Usando Espectroscopia em Alta Resolução, é apresentado por 16 pesquisadores. À frente estão Francesco Amadori, principal desenvolvedor, e Paolo Giacobbe, criador do projeto, do Observatório Astrofísico de Turim, do Instituto Nacional de Astrofísica da Itália (INAF).

Assinam também cientistas da Itália, da Áustria e dos Estados Unidos. O artigo foi enviado ao repositório arXiv em 24 de dezembro de 2026 e, segundo o registro do arXiv, está publicado no Open Journal of Astrophysics.

O programa apaga a marca da atmosfera terrestre, garimpa a assinatura das moléculas do planeta e estima, por estatística, sua composição e temperatura. É, “até onde sabemos”, a primeira ferramenta a reunir essas etapas, com dados de várias resoluções, “numa única interface gráfica”, escreveram os autores no artigo.

O WASP-77Ab é um Júpiter quente, gigante gasoso que dá uma volta na estrela em pouco mais de 32 horas e, travado por maré, mostra sempre a mesma face para ela. O calor recebido lhe dá temperatura de equilíbrio de 1.715 kelvin, mais de 1.400 graus Celsius.

Para o teste, a equipe reanalisou dados públicos. Em 14 de dezembro de 2020, o espectrógrafo IGRINS, do telescópio Gemini South, no Chile, registrou 79 espectros em 4,7 horas; em 24 e 25 de agosto de 2022, o Telescópio Espacial James Webb (JWST) observou o planeta por 6,4 horas.

[IMAGEM 2]

O IGRINS decompõe a luz e revela as linhas finas que cada molécula absorve, com resolução de cerca de 45.000, como medir uma quadra de 45 metros ao milímetro. Só que a atmosfera da Terra e a estrela deixam marcas muito mais fortes que as do planeta.

O planeta corre a cerca de 192 quilômetros por segundo, mais de seis vezes a velocidade orbital da Terra, pelas contas da reportagem. Pelo efeito Doppler, o mesmo da sirene de uma ambulância que passa, suas linhas escorregam a cada exposição, enquanto as da Terra e da estrela ficam quase paradas.

A análise de componentes principais apaga o que se repete em todas as exposições, como o vidro embaçado em fotos tiradas de um ônibus. A correlação cruzada compara o resto com um molde de milhares de linhas previstas, como reconhecer uma música num estádio lotado conhecendo a partitura.

## Um teste com gabarito

Na correlação cruzada, o sinal do planeta ficou 9,4 vezes acima do ruído com um molde só de água e 9,5 vezes com água e monóxido de carbono. Moldes com dez vezes a metalicidade do Sol deram picos ainda mais altos.

Quem escolhesse pelo pico ficaria com uma atmosfera rica em metais, mas a estimativa estatística completa, que compara o formato das linhas, aponta metalicidade abaixo da solar. “A correlação cruzada não é adequada à seleção de modelos”, escreveram os autores no artigo.

Só com o IGRINS, a abundância da água deu −3,85 em escala logarítmica, cerca de 1,4 molécula a cada 10 mil pelas contas da reportagem, e a do monóxido de carbono, −3,64. Michael Line e colegas tinham obtido −3,93 e −3,77 em 2021, e os autores falam em total compatibilidade.

Do espaço, o NIRSpec, espectrógrafo infravermelho do JWST, mede o brilho do planeta em relação à estrela, informação que a limpeza dos dados do solo apaga. Sozinho, ele deu valores compatíveis com a reanálise de Peter Smith e colegas, de 2024, e acima dos de August e colegas, de 2023.

[IMAGEM 3]

Na rodada combinada, a água ficou em −3,94, o monóxido de carbono em −3,71, a razão C/O em 0,63 e a metalicidade em −0,42, cerca de 38% da solar pelas contas da reportagem. Smith e colegas tinham obtido −4,02, −3,91, 0,57 e −0,53, e os autores veem ampla compatibilidade.

Juntos, os dados estreitaram as margens de erro; a da água caiu para 0,09, contra 0,12 a 0,20 nas análises separadas. O GUIBRUSHR é software livre, em linguagem Python, disponível no repositório do INAF e no índice de pacotes PyPI.

A validação cobre um único planeta e só a luz do lado diurno, e há simplificações declaradas, como supor independentes os dados do solo e do espaço. Na versão 1.0, admitem os autores, pequenos erros ainda não identificados não podem ser excluídos.

A ferramenta já está sendo preparada para o ANDES, espectrógrafo planejado para o Extremely Large Telescope, de 39 metros, em construção no Chile, e para a missão ARIEL, da Agência Espacial Europeia, que deve estudar as atmosferas de cerca de mil exoplanetas.

O estudo foi publicado no Open Journal of Astrophysics e está disponível no arXiv.

Saiba mais: https://doi.org/10.48550/arXiv.2612.40685
