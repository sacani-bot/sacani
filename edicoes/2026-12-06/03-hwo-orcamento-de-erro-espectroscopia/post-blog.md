[IMAGEM 1]

Num telescópio espacial do porte do Habitable Worlds Observatory (HWO), pensado para procurar vida em planetas como a Terra, uma óptica duas vezes mais estável elevaria de 38,8% para 65,5% a parcela de observações simuladas em que o oxigênio de uma Terra gêmea é detectado, segundo um novo estudo.

A conta expõe o limite da busca por vida em exoplanetas, os planetas de outras estrelas. Juntar luz não basta: as sobras de luz estelar oscilam juntas em várias cores, e esse ruído compartilhado pode esconder, ou até imitar, a marca de uma molécula.

O HWO é um projeto da NASA, a agência espacial americana, recomendado pelo Astro2020, levantamento decenal de astronomia publicado em 2021. Seria um telescópio de cerca de seis metros para buscar bioassinaturas, indícios químicos de vida, em uns 25 planetas potencialmente habitáveis, ainda sem construção aprovada.

O autor é Slava G. Turyshev, do Jet Propulsion Laboratory (JPL, o Laboratório de Propulsão a Jato), em Pasadena, na Califórnia. Conhecido por estudar a anomalia das sondas Pioneer, ele enviou o artigo ao arXiv, repositório público de artigos científicos, em 1º de dezembro de 2026.

Na luz visível, um planeta como a Terra brilha cerca de dez bilhões de vezes menos que sua estrela, como um segundo diante de quase 317 anos. A 32,6 anos-luz, a separação entre os dois no céu equivale a uma moeda de 1 real vista a uns 56 quilômetros.

Primeiro é preciso apagar a estrela com um coronógrafo, conjunto de máscaras que barra sua luz. Como nenhum espelho é perfeito, sobram manchas de luz estelar, os speckles, que mudam com a cor e com deformações da óptica medidas em picômetros, centésimos do diâmetro de um átomo.

Essas sobras não erram cada uma por si: desviam-se juntas ao longo do espectro, a luz decomposta em cores. O desafio central não é só acumular sinal, mas “controlar, calibrar e propagar corretamente os resíduos correlacionados”, escreveu Turyshev no artigo.

Ele propõe um orçamento de erros, planilha que reparte a imprecisão tolerável entre as fontes de ruído, centrado na covariância, que mede quanto duas cores erram juntas. Pense em 29 termômetros numa sala: onde o ar-condicionado sopra, eles esfriam juntos e desenham um vale falso no gráfico.

No teste, Turyshev simulou um espelho de seis metros mirando um par Sol–Terra sintético a 10 parsecs, os mesmos 32,6 anos-luz, em duas visitas de 48 horas, com 12 de intervalo. Entre elas, o telescópio gira, o que distingue as manchas presas à óptica do planeta preso ao céu.

O espectrógrafo divide em 29 fatias o trecho em torno da banda A do oxigênio, faixa escura perto de 760 nanômetros, bilionésimos de metro. Em cada uma, o detector registra do planeta cerca de 141 elétrons por visita, um a cada vinte minutos, e menos onde o oxigênio absorve.

## Um tremor com cara de oxigênio

[IMAGEM 2]

O teste foi montado para ser difícil. A perturbação simulada da óptica tem um pico de resposta perto de 762 nanômetros, sobreposto de propósito a parte da banda: é um tremor cuja assinatura nas cores lembra a da molécula.

Com a covariância completa, o erro-padrão, a incerteza típica da amplitude da banda (1 com oxigênio, 0 sem ele), fica em 0,487; as simulações medem 0,483. Tratando cada cor como independente, o erro real sobe para 0,785, embora a conta formal prometa só 0,613.

Considerar as correlações corta o erro em 38%, e ignorá-las faz o analista subestimar a própria incerteza em 22%. Pior: com um limiar feito para dar alarme falso em uma de cada cem observações sem a banda, a análise simplificada erra em 3,35% delas, mais que o triplo.

Com limiares recalibrados, a análise completa reconheceu o oxigênio em 38,39% das observações simuladas que o continham num lote de testes, mais que o dobro dos 14,82% da simplificada. Tornar a óptica duas vezes mais estável baixa o erro-padrão para 0,369, redução de 24%.

Numa conferência com 160 mil simulações sem oxigênio e 160 mil com ele, a 1% de alarmes falsos, a detecção sobe de 38,8% para 65,5%, de menos de quatro para mais de seis em cada dez. Como a perturbação simulada não tem unidade física, Turyshev não converte o ganho em especificação de engenharia.

[IMAGEM 3]

Na prática, a covariância seria estimada com espectros de regiões vizinhas sem planeta, e um anel estreito perto da estrela comporta só 17, poucos para 29 canais. Supondo referências com o ruído do alvo, o melhor atalho testado, que ajusta um padrão de cor, conserva 71% do ganho da análise completa (erro-padrão de 0,574).

Os números valem para a atmosfera simplificada, a resposta óptica e a sequência de observação do estudo, não para um instrumento escolhido, e a amplitude da banda “não tem conversão direta para abundância de oxigênio ou pressão atmosférica”, escreveu Turyshev no artigo.

Se o telescópio sair do papel, cada elétron vindo de uma Terra distante terá de ser pesado contra o tremor da própria máquina, e o artigo de Turyshev tenta deixar essa balança pronta antes do primeiro olhar.

O estudo está disponível no repositório de preprints arXiv, ainda sem revisão por pares.

Saiba mais: https://doi.org/10.48550/arXiv.2612.02525
