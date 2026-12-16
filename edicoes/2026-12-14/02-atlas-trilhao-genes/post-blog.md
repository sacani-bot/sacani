[IMAGEM 1]

A empresa britânica Basecamp Research afirma ter tornado 84 vezes mais rápida a busca que classifica em famílias conhecidas as proteínas do seu Atlas do Trilhão de Genes, usando versões do HMMER, programa de código aberto de comparação de sequências, otimizadas pela fabricante de chips NVIDIA.

O ganho importa porque o projeto quer reunir um trilhão de genes até o fim de 2027. Para saber se uma proteína achada numa amostra é novidade, é preciso compará-la com tudo o que a biologia já catalogou, e elas se contam aos bilhões.

Sediada em Londres, a Basecamp usa inteligência artificial (IA) para desenhar medicamentos. Ela diz coletar amostras, com equipes e parceiros, em florestas tropicais, fontes termais vulcânicas e debaixo do gelo da Antártida, em mais de 30 países dos sete continentes, sob acordos de consentimento e repartição de benefícios.

O anúncio saiu em 7 de dezembro de 2026 no site da empresa e teve parte republicada em 14 de dezembro pelo Astrobiology.com, site de astrobiologia. É material institucional, de uma companhia em busca de parceiros comerciais, e os números não passaram por revisão por pares.

O acervo genético da empresa, o BaseData, tinha cerca de 10 bilhões de genes em janeiro de 2026. Ele alimenta o EDEN, família de modelos de fundação, sistemas de IA treinados com dados amplos e adaptados a tarefas diversas, como desenhar remédios.

O atlas é construído em colaboração com PacBio, Ultima Genomics, NVIDIA e Anthropic, segundo a Basecamp. A primeira fase mira 100 bilhões de sequências de proteína previstas até o fim de 2026, e a seguinte, 1 trilhão de genes até o fim de 2027.

O alvo final é um quatrilhão de tokens de nucleotídeos, as unidades de DNA que um modelo de IA lê. Impresso em Times New Roman corpo 12, diz a empresa, o atlas encheria 400 bilhões de folhas A4, uma pilha de 15 folhas sobre cada metro quadrado da Grande Londres.

Tudo começa na metagenômica, que sequencia todo o DNA de uma amostra, sem cultivar os organismos. Programas remontam os genomas a partir de fragmentos, como páginas rasgadas de livros misturados, e acham os quadros abertos de leitura, trechos que, traduzidos no computador, viram proteínas previstas.

A anotação de proteínas procura ligá-las a famílias conhecidas. O catálogo Pfam resume cada família num modelo oculto de Markov, um perfil estatístico dos aminoácidos mais frequentes em cada posição. Comparar duas sequências é procurar um parente com uma foto só; o HMMER usa o álbum da família inteira.

“Como cartógrafos, precisamos saber o que já foi mapeado para saber o que é novo”, escreve a Basecamp. As proteínas sem correspondência no catálogo, que podem ser parentes muito distantes, novidades biológicas ou erros da predição, viram candidatas prioritárias para análises de sequência, de estrutura e de laboratório.

## Três versões, as mesmas respostas

[IMAGEM 2]

O teste comparou três versões do mesmo código do HMMER 3.4: a padrão, uma da NVIDIA otimizada para CPU, o processador central, e outra para GPU, a placa gráfica. Todas vasculharam a mesma seleção aleatória de 1,5 milhão de proteínas previstas, 1% das cerca de 150 milhões vindas de 603 amostras do atlas.

A CPU funciona como um cartório com poucos atendentes experientes; a GPU, como um salão com milhares de guichês simples, todos carimbando papéis iguais em paralelo. A versão para GPU rodou numa única NVIDIA H200, placa para centros de dados, com 64 linhas de execução de CPU.

Segundo a empresa, a versão para CPU foi 42 vezes mais rápida que a padrão, e a da GPU dobrou o ganho: 84 vezes. A versão padrão levava cerca de 17 horas; pela conta da reportagem, a busca cairia para uns 24 minutos na CPU otimizada e 12 na GPU.

A rapidez só vale se as respostas não mudarem, e a Basecamp afirma que as três versões devolveram exatamente as mesmas correspondências de famílias. Isso pode encurtar, diz a empresa, a espera entre sequenciar uma amostra de campo e identificar suas famílias de proteínas.

No teste de escala, com o conjunto inteiro de 150 milhões de proteínas, quatro placas H200 levaram 5,7 horas, contra uns 72 dias estimados para a versão padrão. Numa regra de três da empresa, 10 bilhões de quadros de leitura, o porte do BaseData, levariam 16 dias, contra 13 anos.

O teste ainda não tem confirmação independente, mediu só a etapa de busca e usou versões da NVIDIA, parceira interessada no resultado. A empresa espera reduzir o processamento do atlas de mais de 20 anos para menos de dois, mas não diz se a meta de 2026 foi cumprida.

[IMAGEM 3]

A ligação com a astrobiologia vem da nota do editor do Astrobiology.com, Keith Cowing, na republicação. Para ele, ampliar essa capacidade na genômica da Terra pode preparar para entender a de outros mundos. “Não precisamos saber apenas como funcionam as biotas alienígenas, mas também como evoluíram”, escreveu.

O prazo da primeira fase termina com o ano, e o próximo balanço da Basecamp vai mostrar se a coleta em campo consegue acompanhar o ritmo da nova ferramenta de catalogação.

Saiba mais: https://www.basecamp-research.com/news-research/basecamp-research-building-the-trillion-gene-atlas-with-nvidia
