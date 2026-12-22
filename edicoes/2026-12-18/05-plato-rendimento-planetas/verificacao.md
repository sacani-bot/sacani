# VERIFICAÇÃO — matéria 05 (previsão de planetas da missão PLATO) · edição de 18 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o PDF do artigo de Albanese et al. (arXiv:2612.25319v1, 17 páginas, versão no formato da Astronomy & Astrophysics), o registro do arXiv, a ficha da missão no site da ESA, o registro atual do artigo de Eschen et al. (arXiv:2610.13686v2) e as nove figuras abertas uma a uma; "p. N" é a página do PDF, que coincide com o "Article number, page N" impresso no rodapé.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações conferidas (números, unidades, incertezas, datas, nomes, afiliações, instrumentos, relações de causa e efeito e as 15 citações entre aspas).
- figuras.json: cerca de 75 afirmações (9 legendas, 9 textos alternativos, 9 créditos, rótulos e páginas).
- editorial.json e fonte.json: cerca de 20 afirmações (título, linha fina, chamada, fontes, estágio, licença, identificadores).
- Total aproximado: 425 afirmações.
- Saldo: 12 erros ou imprecisões corrigidos, 9 suavizações, 6 acréscimos de completude, 1 acréscimo de contexto externo, 2 ajustes de metadados e formato. Nenhum número central (totais, zona habitável, recorte das estrelas G, limiar S/N ≥ 10) estava errado.
- Todas as 15 citações diretas são traduções fiéis de frases existentes no PDF, sem condição suprimida.
- Validadores, depois das correções: materia APROVADO (5.763 palavras, 46 parágrafos, 9 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada em editorial.json com 5.763.

## 2. Correções (como estava → como ficou)

Os números de parágrafo seguem o texto final, sem contar os marcadores de figura.

### Erros e imprecisões

1. Parágrafo 1. Estava: "A nave [...] ficou pronta em outubro de 2025 e aguarda um lançamento previsto para o início de 2027." Ficou: "teve a construção concluída em outubro de 2025, informa a agência, e passa pelos testes finais à espera de um lançamento que o artigo prevê para o início de 2027." Motivo: a ESA diz que a construção terminou em outubro de 2025 e que a sonda está em testes finais; "pronta" exagera, e as duas informações vêm de fontes diferentes (ficha da ESA; artigo, p. 1).
2. Parágrafo 1. Estava: "tomaram o catálogo real de 80.157 estrelas". Ficou: "tomaram 80.157 estrelas reais do catálogo". Motivo: o catálogo do LOPS2 tem muito mais estrelas; 80.157 é a amostra final depois dos filtros (p. 3).
3. Parágrafo 4. Estava: "foi aceito pela revista [...] em 14 de dezembro, segundo o registro no arXiv e o próprio PDF". Ficou: "foi aceito para publicação na revista [...], segundo o registro no arXiv e o próprio PDF, que traz as datas de recebimento, 5 de outubro de 2026, e de aceite, 14 de dezembro." Motivo: o registro do arXiv só diz "Accepted for publication"; as datas estão apenas no PDF (p. 1).
4. Parágrafo 12. Estava: "Só o campo sul tem catálogo pronto". Ficou: "O catálogo usado no estudo cobre só o campo sul". Motivo: o artigo não diz que não há catálogo para outros campos; diz que o catálogo do estudo é o do LOPS2 e que o campo norte não foi modelado (pp. 6 e 10).
5. Parágrafo 13. Estava: o Gaia "mediu posição, distância e brilho de cerca de 1,8 bilhão de estrelas". Ficou: a DR3 "traz posição e brilho de cerca de 1,8 bilhão de fontes, a grande maioria estrelas, e a distância de cerca de 1,5 bilhão delas". Motivo: 1,8 bilhão é o total de fontes; paralaxes (distâncias) existem para cerca de 1,47 bilhão (contexto externo; ver seção 3). Não está no artigo, que só diz que o PIC se baseia no Gaia DR3 (p. 3).
6. Parágrafo 19. Estava: "Uma sub-Terra tem dimensões próximas das de Marte, com 0,53 raio terrestre". Ficou: "Marte, com 0,53 raio terrestre, ficaria entre as sub-Terras menores". Motivo: a classe vai de 0,5 a 0,75 raio terrestre (Tabela 1, p. 4); Marte fica no limite de baixo, não representa a classe.
7. Parágrafo 24. Estava: "vencem os quatro anos contínuos, com cerca de 251, contra 163 e 75". Ficou: "contra 163 da 3+1 e 75 da 2+2". Motivo: a ordem ficava ambígua (a frase anterior listava 2+2, 3+1 e 4 anos); valores somados das células da figura de raio e período (p. 8).
8. Parágrafo 26. Estava: "Na zona habitável, o placar se inverte." Ficou: "Na zona habitável, o pódio muda." Motivo: a ordem não se inverte; a 2+2 sobe ao primeiro lugar, mas a 3+1 continua à frente dos 4 anos (85,2 contra 84,8). O artigo diz "This ranking differs" (p. 8).
9. Parágrafo 28. Estava: "Quem alimenta esses números são as anãs M." Ficou: "Entre os menores, quem alimenta esses números são as anãs M." Motivo: o artigo atribui às anãs M a maior parte das detecções de planetas do tamanho da Terra e de sub-Terras (pp. 1 e 7), não do total na zona habitável; pela leitura da figura por tipo espectral, as anãs M somam cerca de 46% dos planetas pequenos na zona habitável nos 4 anos.
10. Parágrafo 40. Estava: "Magliano e colegas acharam 48 candidatos de trânsito único do TESS em estrelas do catálogo do PLATO, pelo menos quatro deles no LOPS2." Ficou: "Cruzando os candidatos de trânsito único do TESS com o catálogo do PLATO, Magliano e colegas identificaram 48 desses eventos, dos quais pelo menos quatro devem ser observados no LOPS2." Motivo: fidelidade ao texto: "identifying 48 mono-transit events, of which at least four are expected to be observed in LOPS2" (p. 9).
11. Parágrafo 41. Estava: "Estimativas posteriores trataram de planetas menores que 2 raios terrestres [...] Para a 2+2, deram de 6 a 280 detecções no relatório de 2017 [...]". Ficou: "as estimativas reunidas por Cabrera e colegas, como o artigo as resume, cobrem uma faixa larga. Para a 2+2, deram de 6 a 280 [...]". Motivo: "posteriores" incluía o próprio relatório de 2017 na lista; e os intervalos são os compilados por Cabrera et al. (2026), "As summarized by Cabrera et al. (2026)" (pp. 8 e 9).
12. Parágrafo 46. Estava: "A previsão indica quanto tempo a sonda terá de olhar para que a resposta chegue em duas quedas de brilho de poucas dezenas de partes por milhão". Ficou: "A previsão ajuda a decidir como a sonda deve dividir o tempo para que a resposta possa chegar em duas quedas de brilho de menos de cem partes por milhão". Motivo: o estudo compara estratégias, não determina tempo necessário (p. 10); e o trânsito de uma Terra diante de uma estrela como o Sol é de cerca de 84 partes por milhão (conta na seção 5), não "poucas dezenas".

### Suavização

13. Parágrafo 1. Estava: "a missão já foi cumprida do começo ao fim, em três versões, dentro de um computador". Ficou: "a missão já foi encenada, em três versões, dentro de um computador". Motivo: só o campo sul foi simulado; o campo norte e os campos das fases curtas entram por escala (pp. 6 e 10).
14. Parágrafo 6. Estava: "A fase científica nominal dura quatro anos, extensível até 8,5 anos, e o programa de simulação PlatoSim já mostrou que a missão produz curvas de luz estáveis". Ficou: "com consumíveis para extensões até 8,5 anos, e simulações de ponta a ponta com o programa PlatoSim já mostraram que a missão é capaz de produzir curvas de luz estáveis". Motivo: o texto fala em capacidade demonstrada por simulação ("demonstrated the capability") e em extensões possíveis pelos consumíveis (p. 2).
15. Parágrafo 11. Estava: "dedica o último ano a fases de dois meses". Ficou: "dedica o ano restante a fases de dois meses". Motivo: o artigo não diz em que ordem as fases seriam feitas (p. 2).
16. Parágrafo 38. Estava: "Dar a população de uma massa solar a estrelas mais pesadas poderia, assim, superestimar os pequenos e subestimar os gigantes nas F e G, com impacto incerto na zona habitável." Ficou: "Se essas tendências continuarem acima de uma massa solar, dar a população [...] poderia superestimar os pequenos e subestimar os gigantes nas F e G, com impacto incerto nas detecções, sobretudo na zona habitável." Motivo: a condição "If these trends extend beyond 1.0 M⊙" tinha sido suprimida; o impacto incerto é sobre os rendimentos, "particularly in the HZ" (p. 11).
17. Parágrafo 39. Estava: "as erupções criam ambientes de radiação intensa". Ficou: "as erupções podem criar ambientes de radiação intensa". Motivo: "stellar flares can produce" (p. 11).
18. Parágrafo 42. Estava: "A referência mais próxima é o trabalho de Matuszewski e colegas". Ficou: "Uma referência importante, segundo os autores, é o trabalho de Matuszewski e colegas". Motivo: o artigo diz "an important reference" (pp. 1 e 8); "a mais próxima" era juízo da reportagem.
19. Parágrafo 45. Estava: "nas palavras do resumo". Ficou: "nas palavras do resumo que abre o PDF". Motivo: a frase citada está no resumo do PDF (p. 1); o resumo publicado no arXiv tem outra redação ("These results inform PLATO observing strategy planning and follow-up prioritization").
20. editorial.json, chamada_redes. Estava: "A sonda PLATO, da ESA, só sobe em 2027". Ficou: "A sonda PLATO, da ESA, tem lançamento previsto para 2027". Motivo: lançamento é previsão ("scheduled for launch in early 2027", p. 1; "Planned launch: 2027", ESA).
21. figuras.json, fig01 e fig09. Estava (fig01): "A completeza passa de 10% nas órbitas mais curtas, de até cerca de dois dias"; (fig09): "As anãs M de baixa massa rendem mais por estrela, cerca de 0,01." Ficou (fig01): "Pela leitura do gráfico, a completeza passa de 10% nas órbitas mais curtas, de um a dois dias"; (fig09): "cerca de 0,01 detecção nas estratégias 2+2 e de 4 anos". Motivo: em 2 dias as curvas ficam perto de 10% (a dos Júpiteres, um pouco abaixo) e o valor é leitura de gráfico (p. 6); na 3+1 os maiores valores das anãs M de 0,3 massa solar ficam em cerca de 0,005 (pp. 16 e 17).

### Completude

22. Parágrafo 9. Acrescentado: "Como a contagem depende do ponto da órbita em que o planeta está quando a vigília começa, os autores sortearam esse ponto de partida para cada planeta e só contaram trânsitos inteiros dentro da janela." Fonte: época inicial t0 sorteada de modo uniforme e Eq. (3) (p. 5).
23. Parágrafo 15. Acrescentado "ou um pouco fora do campo de visão" às estrelas sem cobertura de câmera. Fonte: p. 3.
24. Parágrafo 16. Acrescentado: "A faixa de massa mais alta, de 0,85 a 1,26 massa solar, tem massa média de cerca de 1,10 massa solar, puxada pelas estrelas F e pelas G mais quentes." Fonte: p. 3. Para caber no limite do parágrafo, a frase final virou "Ao todo, são 144 grupos, que combinam quatro tipos espectrais, nove faixas de brilho e quatro de massa."
25. Parágrafo 35 (novo, desmembrado do 34). Estava: "Na população inteira, a 3+1 segue à frente." Ficou: "O limiar mais alto não muda o desenho geral. Refeita com S/N igual ou maior que 10 para a população inteira, a conta mostra queda em todas as estratégias e classes, maior entre os planetas menores, mas a 3+1 continua com o maior total, embora o artigo não publique esses números." E, após a citação, "para quem o resultado não depende só de sinais colados ao limiar de referência". Fonte: pp. 10 e 12. O parágrafo 34 passaria de 160 palavras e foi dividido.
26. Parágrafo 37. Acrescentado: "Há caminhos para atenuar o problema, citados no próprio artigo. Canocchi e colegas mostraram, em 2023, que uma boa filtragem da atividade estelar melhora bastante a recuperação dos trânsitos, e Krenn e colegas, em 2024, destacaram o peso da variabilidade de curta escala na busca de trânsitos de planetas parecidos com a Terra." A frase seguinte passou a "Nenhum dos dois efeitos cabe nas margens de Poisson" para não ficar ambígua. Fonte: p. 11.
27. Parágrafo 40. Acrescentado que o PLATO pode "ajudar a achar novos planetas de período longo", além de refinar período e natureza dos candidatos do TESS. Fonte: p. 9.

### Contexto externo acrescentado

28. Parágrafo 13. Gaia DR3: 1,8 bilhão de fontes com posição e brilho e cerca de 1,5 bilhão com distância (paralaxe). Confirmado por busca na web (página da ESA sobre o conteúdo da DR3: 1.811.709.771 fontes; 1.467.744.818 com astrometria completa). Ver item 5.

### Metadados

29. editorial.json: estimativa_palavras passou de 5485 para 5763, número do validador.
30. materia.md: o parágrafo sobre o limiar S/N ≥ 10 foi dividido em dois (total de parágrafos de texto: 46, dentro do limite de 50); nenhum parágrafo passa de 159 palavras.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:

- Ficha da missão no site da ESA (atribuída à ESA no texto, conferida no arquivo da página): escolha como M3 do Cosmic Vision em fevereiro de 2014; Ariane 6; órbita em torno de L2 do sistema Sol-Terra, a 1,5 milhão de km; mais de 200 mil estrelas; imagens a cada 25 segundos; OHB System AG como contratante principal; câmeras e unidades eletrônicas feitas pela ESA com o Consórcio da Missão Plato, liderado pelo DLR; construção concluída em outubro de 2025 e testes finais; James Webb da NASA, da ESA e da agência canadense; Ariel com lançamento previsto para 2029; a pergunta "Does a second Earth exist in the Universe?".
- Gaia DR3 de junho de 2022 (13 de junho), com 1,8 bilhão de fontes e cerca de 1,5 bilhão de distâncias: busca na web, página da ESA sobre a DR3.
- Os 26 telescópios são "pequenos": cada câmera tem pupila de entrada de 12 cm (busca na web, artigos técnicos do PlatoSim e da carga útil).
- Profundidade de trânsito, probabilidade geométrica, duração de trânsito, S/N ilustrativo, área do céu: contas refeitas (seção 5).
- Escala de magnitudes (5 magnitudes = fator 100), olho humano até cerca de magnitude 6, ordem F-G-K-M por temperatura, anãs M como as estrelas mais comuns da Galáxia, log g solar de cerca de 4,44, temperatura do Sol de cerca de 5.780 K (5.772 K no valor nominal da IAU; 5.780 K é a referência das equações do artigo, p. 6): conhecimento consolidado.
- Zona habitável conservadora do Sol começando um pouco por dentro da órbita da Terra e terminando além da de Marte: na formulação de Kopparapu et al. (2013), cerca de 0,99 a 1,70 unidade astronômica; Marte está a 1,52.
- Vale de raios identificado em 2017 nos dados do Kepler (Fulton et al. 2017), separando planetas rochosos menores de planetas com envelope de hidrogênio e hélio: conhecimento consolidado.
- A Terra faz o Sol oscilar a cerca de 9 cm/s: conta refeita (seção 5).
- Michel Mayor e Didier Queloz, 51 Pegasi b, 1995; Kepler em operação de 2009 a 2018: conhecimento consolidado.
- Raio de Marte de 0,53 raio terrestre; estatística de Poisson (flutuação de cerca de √N); terceira lei de Kepler; lei de Stefan-Boltzmann; efeito Doppler: conhecimento consolidado.
- Arquivo de Exoplanetas da NASA acima de 6 mil planetas confirmados em setembro de 2025: confirmado por busca na web (anúncio da NASA e do JPL de 17 de setembro de 2025; ver pendência 1).

Confiança média:

- "O PLATO herda uma linhagem que começou em 1995": recorte editorial; os primeiros planetas fora do Sistema Solar foram achados em 1992 em torno de um pulsar, e o texto especifica corretamente "o primeiro planeta achado em torno de uma estrela parecida com o Sol".
- "Na prática, indica aos observatórios em solo em que tipo de estrela esperar os candidatos mais disputados" (parágrafo 45): inferência da reportagem a partir das seções 4.2 e 5.2.
- Analogias da reportagem (moeda e holofote, farol, rifa, pescador e rede): recursos editoriais, conferidos contra o sentido dos resultados.

## 4. Pendências para o editor humano

1. O marco de 6 mil exoplanetas confirmados (setembro de 2025) foi confirmado só pelo resumo de busca; a contagem atual, de dezembro de 2026, não foi conferida.
2. Os números do Gaia DR3 (1,8 bilhão de fontes; cerca de 1,5 bilhão com distância) e a pupila de 12 cm das câmeras do PLATO também foram confirmados só por resumo de busca.
3. Valores lidos em gráficos e apresentados no texto como leitura aproximada da reportagem: completeza acima de 10% em órbitas de um a dois dias e abaixo de 1% perto de cem dias (figura de completeza, p. 6); barras de cerca de 16.700 detecções em estrelas G, 11.700 em F, 3.200 em K e 2.300 em anãs M na 2+2 (figura por tipo, massa e magnitude, p. 9); cerca de 26,6 dos 37,5 planetas do tamanho da Terra na zona habitável da 2+2 em anãs M, perto de 70%, e dois a três planetas do tamanho da Terra na zona habitável de estrelas G em qualquer estratégia (figura por tipo espectral, p. 10); cerca de 64% dos planetas do tamanho da Terra na zona habitável da 2+2 em estrelas de magnitude 14 ou mais (figura por magnitude, p. 15). Os números das células das figuras de raio e período (p. 8), das matrizes de ocorrência e rendimento (p. 15) e do rendimento por estrela (pp. 16 e 17) estão impressos nas figuras; as somas são da reportagem.
4. Inconsistências da fonte, registradas e não resolvidas: (a) as seções 3.1 e 3.2 (p. 4) falam em "left panel" e "right panel" da figura das matrizes, que tem os painéis em cima e embaixo; a legenda da reportagem segue a figura; (b) a queda das sub-Terras com S/N ≥ 10 é "approximately 63%" no artigo (p. 10) e 62,4% pela conta com os números arredondados; o texto atribui o 63% ao artigo; (c) a legenda da figura da população NG75 fala em "red dotted box", mas o gráfico tem linhas tracejadas que atravessam o quadro (p. 15); (d) a legenda da figura de rendimento por estrela diz "Each row corresponds to the NGPPS stellar-mass population", mas cada população ocupa um bloco de quatro linhas (p. 16); (e) a expressão "terrestrial-sized HZ planets around G-type stars" (pp. 1, 10 e 12) se refere ao recorte de 0,75 a 2 raios terrestres, que é quase todo de super-Terras; o texto não fala em "21 Terras"; (f) a incerteza de 60,9 ± 7,8 (S/N ≥ 10) aparece só nas conclusões (p. 12), e na seção 5.3 o valor vem sem incerteza (p. 10); (g) o dossiê da matéria registra o menor valor da população de uma massa solar na 2+2 como 1e-05 por estrela, mas a figura mostra 2,4e-05 (pp. 16 e 17); o texto ("cerca de 0,00002") está certo.
5. Estágio de publicação: aceito para publicação na Astronomy & Astrophysics, sem volume, página nem DOI da revista; a consulta ao doi.org com o padrão de DOI da A&A para o manuscrito aa63426-26 não achou registro. Quando o artigo sair, convém atualizar fonte.json e a linha da revista. O artigo de Eschen et al. aparece como aceito na MNRAS na versão 2 do arXiv (13 de dezembro de 2026); o próprio Albanese et al. o cita como "MNRAS, in press".
6. Licença e direitos das figuras: a versão do arXiv tem a licença não exclusiva de distribuição do arXiv 1.0, sem Creative Commons; as nove figuras entram como reprodução para fins jornalísticos, com crédito aos autores. A licença que a A&A dará à versão publicada não foi conferida.
7. Inferências da redação a conferir: "os três roteiros empatam dentro da margem estatística" (o artigo diz que as incertezas se sobrepõem, p. 9); "também com faixas sobrepostas" no recorte das estrelas G (conta da reportagem, seção 5; o artigo não comenta a sobreposição nesse recorte); "a comparação direta engana" (o artigo diz que as diferenças de premissas limitam comparações numéricas, p. 8); "Na prática, indica aos observatórios em solo em que tipo de estrela esperar os candidatos mais disputados".
8. A ordem das fases da estratégia 3+1 (fase longa primeiro, fases curtas depois) não é dita pelo artigo; o texto usa "o ano restante".
9. Formulações diferentes do lançamento: "early 2027" (este artigo), "spring 2027" (Eschen et al.), "Planned launch: 2027" (ESA). A ESA escreve "Plato"; o artigo e o Space Today, "PLATO". A ficha da ESA exibe data de publicação de 23 de maio de 2022, mas traz informações de 2025.
10. Endereços: nenhum endereço deixou de abrir nesta checagem. O site Astrobiology.com não foi aberto, por instrução da produção; o post foi conferido pela cópia salva.
11. Versão conferida: arXiv:2612.25319v1, enviada em 15 de dezembro de 2026 (PDF de 17 páginas com cabeçalho "A&A proofs: manuscript no. aa63426-26"; a data "December 17, 2026" no alto é de composição do arquivo). Uma versão posterior no arXiv ou a versão final da revista pode mudar números ou redação das citações.
12. O ruído usado é o típico do início da vida útil, "more realistic [...] than strictly conservative mission requirements" (p. 5); a degradação ao longo da missão não é discutida pelo artigo, o que pode pesar a favor de números otimistas. Observação da checagem, não ressalva dos autores.
13. Explicações acrescentadas pela revisão de texto, depois da checagem, que não estão no artigo e vêm de conhecimento consolidado, sem busca: as oscilações estelares como vibrações que permitem sondar o interior das estrelas (parágrafo 5 da versão final); o ponto L2 "do lado oposto ao Sol, onde a gravidade dos dois corpos e o movimento orbital se equilibram" (7); o Sol como estrela G2, com 5.780 K, "uns 5.500 graus Celsius", e a subdivisão dos tipos espectrais de 0 a 9 (14); as atmosferas primárias "capturadas do disco de gás" e as secundárias "formadas depois" (40); a fotometria de abertura secundária como a que "mede o brilho também em recortes adicionais da imagem" (37), explicação simplificada da redação. A auditoria final conferiu que nenhuma delas contradiz a fonte (seção 7).
14. Postagem curta: "umas 10 mil luas cheias" é conta da redação, não do artigo (área aparente da Lua cheia, com diâmetro médio de cerca de 0,52 grau, de 0,21 grau quadrado; 2.132 ÷ 0,211 = cerca de 10.100). A chamada para redes (editorial.json) ficou com 348 caracteres, acima dos 340 da convenção e abaixo dos 400 a partir dos quais o validador avisa.
15. Numeração: as seções 1 a 6 usam a numeração da versão conferida na checagem (46 parágrafos); a versão final tem 47, e a correspondência está na seção 7.

## 5. Contas refeitas

- Área do céu: 2.132 ÷ 41.253 graus quadrados = 0,0517, ou cerca de 5%.
- Trânsito da Terra diante do Sol: (6.371 km ÷ 695.700 km)² = 0,009158² = 8,39 × 10⁻⁵ = cerca de 84 partes por milhão = 0,0084%.
- Trânsito de Júpiter diante do Sol: (69.911 ÷ 695.700)² = 0,1005² = 0,0101, perto de 1%.
- Terra diante de uma anã M de 0,3 raio solar: (6.371 ÷ 208.710)² = 9,32 × 10⁻⁴ = cerca de 930 partes por milhão; 932 ÷ 84 = 11,1, "onze vezes mais funda".
- Duração do trânsito central de uma Terra em órbita de um ano em torno de uma estrela igual ao Sol: t = P × R ÷ (π × a) = 8.766 h × 0,004650 ÷ 3,1416 = 12,98 h, "umas 13 horas".
- S/N dessa Terra com ruído de 45 ppm em uma hora e dois trânsitos (Eq. 2, p. 4): (83,9 ÷ 45) × √(12,98 × 2) = 1,864 × 5,095 = 9,49, "cerca de 9,5".
- Probabilidade geométrica de trânsito da Terra: R☉ ÷ 1 UA = 695.700 ÷ 149.597.871 = 0,00465 = 0,47%, ou 1 em 215.
- Rifa: 1.000 × 1% = 10 ganhadores esperados.
- Magnitudes: 16 − 11 = 5 magnitudes = fator 100 no brilho.
- Tabela A.1 (p. 14): G = 413 + 37.607 = 38.020; K = 3 + 77 + 5.599 + 1.592 = 7.271; M = 1.159 + 6.378 + 1.816 = 9.353; F = 25.513; soma = 80.157. Porcentagens: 25.513 ÷ 80.157 = 31,8%; 38.020 ÷ 80.157 = 47,4%; 7.271 ÷ 80.157 = 9,1%; 9.353 ÷ 80.157 = 11,7%.
- Magnitude 13 ou menor: 53 + 497 + 2.035 + 7.410 + 27.489 + 33.529 = 71.013; 71.013 ÷ 80.157 = 88,6%.
- Magnitudes 14 a 16: 963 + 3.586 + 4.595 = 9.144 estrelas, das quais anãs M = 905 + 3.567 + 4.566 = 9.038, ou 98,8% ("quase todas").
- Estrelas acima de uma massa solar: (25.485 + 25.701) ÷ 80.157 = 51.186 ÷ 80.157 = 63,9%.
- Grupos: 4 tipos × 9 faixas de magnitude × 4 faixas de massa = 144.
- Marte: 3.389,5 km ÷ 6.371 km = 0,53 raio terrestre.
- Matrizes da população NG75 (p. 15), somando as 130 células arredondadas: rendimento = 25,3 detecções por 100 estrelas ("cerca de 25"); ocorrência = 1.146 planetas por 100 estrelas ("mais de mil").
- Razões entre totais: 72.420 ÷ 33.870 = 2,14 ("2,1 vezes"); 72.420 ÷ 19.090 = 3,79 ("3,8 vezes").
- Tabela 2 (p. 6), somas das linhas: 2+2 = 1.073 + 9.894 + 9.499 + 10.360 + 3.048 = 33.874; 3+1 = 2.546 + 28.500 + 25.070 + 13.520 + 2.787 = 72.423; 4 anos = 556 + 5.152 + 4.855 + 6.156 + 2.367 = 19.086 (diferenças de arredondamento explicadas pelo artigo, p. 6).
- Figura de raio e período (p. 8), até 50 dias: 2+2 = 30.706 de 33.873 = 90,7% ("cerca de 91%"); 3+1 = 70.474 de 72.416 = 97,3%; 4 anos = 17.012 de 19.089 = 89,1%.
- Mesma figura, faixa de 250 a 500 dias: 2+2 = 65,3 + 517 + 84,0 + 11,2 + 2,1 = 679,6; 3+1 = 35,8 + 295 + 54,6 + 8,5 + 1,9 = 395,8; 4 anos = 35,8 + 296 + 60,3 + 10,9 + 2,9 = 405,9. Faixa acima de 500 dias: 2+2 = 6,4 + 60,2 + 7,5 + 0,51 + 0,15 = 74,8; 3+1 = 13,5 + 130 + 18,3 + 1,3 + 0,30 = 163,4; 4 anos = 19,8 + 197 + 30,9 + 2,5 + 0,55 = 250,8.
- Dois anos num só campo: 33.870 ÷ 2 = 16.935; 19.090 ÷ 16.935 = 1,127, "só 13% a mais".
- Tabela 3 (p. 8): 54,0 + 37,5 + 10,9 = 102,4 (102); 44,9 + 30,8 + 9,5 = 85,2; 46,5 + 28,2 + 10,1 = 84,8.
- Sobreposição na zona habitável: 102 ± 10 vai de 92 a 112; 85,2 ± 9,2 vai de 76,0 a 94,4; 84,8 ± 9,2 vai de 75,6 a 94,0. Recorte das estrelas G: 21,0 ± 4,6 vai de 16,4 a 25,6; 18,6 ± 4,3, de 14,3 a 22,9; 16,5 ± 4,1, de 12,4 a 20,6.
- Poisson: √100 = 10.
- Planetas do tamanho da Terra em anãs M, 2+2 (leitura): 26,6 ÷ 37,5 = 70,9%, "perto de 70%".
- Peso das anãs M no total de planetas pequenos na zona habitável (leitura da figura por tipo espectral): 2+2 = 22,3 + 26,6 + 7,9 = 56,8 de 102, ou 56%; 4 anos = 13,1 + 19,4 + 6,7 = 39,2 de 84,8, ou 46% (motivo da correção 9).
- Recorte das estrelas G pela leitura da figura por tipo espectral: 16,1 + 2,5 = 18,6; 14,5 + 2,0 = 16,5; 18,2 + 2,7 = 20,9 (bate com 21,0).
- Planetas do tamanho da Terra em estrelas de magnitude 14 ou mais, 2+2 (leitura): 5,9 + 11,5 + 6,6 = 24,0; 24,0 ÷ 37,5 = 64%.
- Rendimento por estrela: 1 ÷ 0,011 = 91, "uma para cerca de 90 estrelas"; na população de uma massa solar, 2+2, valores impressos de 2,4e-05 a 2,2e-03 ("cerca de 0,00002 a 0,002").
- Limiar S/N ≥ 10, estratégia 2+2: (102 − 60,9) ÷ 102 = 40,3%, "cerca de 40%"; (54,0 − 38,5) ÷ 54,0 = 28,7% (artigo: 29%); (37,5 − 18,3) ÷ 37,5 = 51,2% (artigo: 51%); (10,9 − 4,1) ÷ 10,9 = 62,4% (artigo: 63%); 38,5 + 18,3 + 4,1 = 60,9.
- Comparação com estimativas anteriores: 102 fica acima de 11–34, 0–95 e 0–60 e dentro de 6–280; 85,2 fica acima de 8–25, 0–60 e 0–35 e dentro de 3–140; "acima de três desses quatro intervalos" vale para as duas estratégias.
- Países do acordo multilateral: Áustria, Bélgica, República Tcheca, Dinamarca, França, Alemanha, Itália, Países Baixos, Portugal, Espanha, Suécia, Suíça, Noruega e Reino Unido = 14 (p. 12).
- Unidades do INAF entre as afiliações: Capodimonte, IAPS, Pádua e Catânia = 4 (p. 1).
- Velocidade radial induzida pela Terra no Sol: 28,4 m/s (Júpiter, órbita de um ano, referência) × (1 ÷ 317,8 massas terrestres por massa de Júpiter) = 0,089 m/s, cerca de 9 cm/s.
- Leitura da figura por tipo, massa e magnitude, 2+2: 16.700 + 11.700 + 3.200 + 2.300 = 33.900, coerente com 33.870.

## 6. Figuras

Todas as nove figuras do PDF entram, recortadas inteiras, com o crédito "Crédito: Albanese et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.25319 · reprodução para fins jornalísticos". As imagens foram abertas e comparadas com as legendas originais e com as legendas em português.

- fig01 (Figure 1, p. 6), completeza mediana por classe para a estrela de referência em dois anos. Legenda conferida (estrela de 1,0 massa solar, 1,0 raio solar, V = 11, cerca de 45 ppm em uma hora; cores e eixos logarítmicos corretos; sub-Terras em azul). Ajuste: valores passaram a ser apresentados como leitura do gráfico, com "de um a dois dias". Marcador depois do parágrafo 20, que trata da completeza.
- fig02 (Figure 2, p. 8), detecções esperadas por classe de raio e faixa de período nas três estratégias. Legenda correta (escala de cor logarítmica de 0,1 a 10 mil; números impressos nas células). Marcador depois do parágrafo 23, sobre os totais por classe e a concentração até 50 dias; o parágrafo 24 também usa a figura.
- fig03 (Figure 3, p. 9), detecções por tipo espectral, faixa de massa e magnitude. Legenda correta, incluindo a mudança de escala vertical entre painéis. Marcador depois do parágrafo 25, sobre a distribuição por estrela.
- fig04 (Figure 4, p. 10), planetas pequenos na zona habitável por tipo espectral. Legenda correta (laranja super-Terras, verde Terras, azul sub-Terras; concentração em anãs M; super-Terras nas estrelas G). Marcador depois do parágrafo 28, sobre as anãs M.
- fig05 (Figure 5, p. 11), planetas pequenos na zona habitável em função do limiar de S/N. Legenda correta (nesta figura as cores mudam: azul super-Terras, verde Terras, laranja sub-Terras; 37,5 para 18,3 confere com o texto). Marcador depois do parágrafo 35, que fecha o assunto do limiar.
- fig06 (Figure A.1, p. 15), população sintética NG75 no plano raio-período. Legenda correta; segue o gráfico (linhas tracejadas) e não a expressão "dotted box" da legenda original (pendência 4c). Marcador depois do parágrafo 17, sobre o NGPPS e as quatro populações.
- fig07 (Figure A.2, p. 15), matriz de ocorrência (em cima) e de rendimento (embaixo) da NG75. Legenda correta (81,3 por 100 estrelas na célula de 0,5 a 0,75 raio terrestre e 500 a 10 mil dias; 1,27 na de 2 a 2,5 raios terrestres e 2 a 5 dias); segue a figura, em cima e embaixo (pendência 4a). Marcador depois do parágrafo 19, sobre ocorrência e rendimento.
- fig08 (Figure A.3, p. 15), planetas pequenos na zona habitável por magnitude. Legenda correta (dois picos; super-Terras em V = 12 e 13, Terras com pico em V = 15). Marcador depois do parágrafo 31, sobre o brilho das estrelas.
- fig09 (Figure A.4, pp. 16 e 17), rendimento na zona habitável por estrela observada. A imagem junta as duas partes (2+2 e 3+1 da p. 16 em cima; 4 anos da p. 17 embaixo), sem alteração de conteúdo. Legenda correta quanto aos blocos de massa e à escala de cor própria de cada bloco; ajuste para dizer que o valor de cerca de 0,01 vale para a 2+2 e os 4 anos. Marcador depois do parágrafo 33, sobre o rendimento por estrela.

Nenhuma legenda cita outra figura pelo número do artigo. A ordem dos marcadores no texto segue a ordem dos assuntos (as figuras do apêndice aparecem junto dos parágrafos de método e de zona habitável), e não a numeração do PDF; figuras.json mantém a ordem do PDF. A imagem de destaque do post do Astrobiology.com, cópia menor da figura de raio e período, não foi usada.

## 7. Rodadas finais

Auditoria final feita em 22 de dezembro de 2026, depois da revisão de texto, contra o PDF (arXiv:2612.25319v1), a ficha de apuração da edição e as imagens das figuras.

### Numeração

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (46 parágrafos, 5.763 palavras). A revisão de texto dividiu o antigo parágrafo 6 em dois (câmeras, campo de visão e pixel; depois órbita, duração da missão e curvas de luz) e pôs a explicação de magnitude e tipos espectrais antes da descrição do catálogo. Correspondência: antigos 1 a 5 são os atuais 1 a 5; o antigo 6 virou os atuais 6 e 7; os antigos 7 a 12 são os atuais 8 a 13; o antigo 13 (catálogo e Gaia) é o atual 15; o antigo 14 (magnitude e tipos espectrais) é o atual 14; os antigos 15 a 46 são os atuais 16 a 47. Cada marcador de figura continua depois do mesmo parágrafo de conteúdo.

### O que a revisão de texto mudou e a conferência dessas frases

A revisão reescreveu todos os parágrafos (nenhum ficou idêntico): ordem das frases, verbos de atribuição, sinônimos e explicações para o leitor leigo. As 15 citações diretas ficaram com o mesmo texto; mudaram só os verbos que as introduzem (advertem, reconhece a equipe, resume o artigo, acrescentam, observam, afirmam os pesquisadores, avalia o grupo), sem mudança de sentido. Entrou entre aspas uma tradução de *step-and-stare*, "dar um passo e fixar o olhar", que não é citação. Trechos alterados com número, nome, data, citação, causa ou grau de certeza, conferidos um a um contra a fonte (numeração da versão final):

- Parágrafo 5: o consórcio "é financiado em âmbito nacional, em particular pelos 14 países europeus do acordo multilateral da missão e por instituições do Brasil". Confere com os agradecimentos ("Funding for the PMC is provided at national levels, in particular by countries participating in the PLATO Multilateral Agreement [...] and institutions from Brazil", p. 12), mais fiel que o "sobretudo" anterior.
- Parágrafo 6: "pouco mais de 5% do céu inteiro" (2.132 ÷ 41.253 = 5,17%); 15 segundos de arco por pixel e maior vulnerabilidade a falsos positivos ("increases the susceptibility to astrophysical false positives, in particular blended eclipsing binaries", p. 2).
- Parágrafo 8: "84 partes por milhão", sem "cerca de" (83,9; arredondamento correto).
- Parágrafo 15: "1,8 bilhão de fontes" e "quase 1,5 bilhão" com distância (1.811.709.771 e 1.467.744.818; seção 3).
- Parágrafo 17: o conjunto de planetas sintéticos "não tem populações para estrelas de maior massa" (as populações disponíveis são de 0,3, 0,5, 0,7 e 1,0 massa solar, p. 11).
- Parágrafo 18: NG75 para 1,0 massa solar; NGM12, NGM11 e NGM14 para 0,7, 0,5 e 0,3, "nessa ordem" (p. 3). Correto.
- Parágrafo 19: 10 mil dias, "mais de 27 anos" (10.000 ÷ 365,25 = 27,4).
- Parágrafo 20: "para cem estrelas parecidas com o Sol [...] umas 25 detecções, contra mais de mil planetas existentes" (25,3 e 1.146 por 100 estrelas; seção 5).
- Parágrafo 21: a revisão escreveu que as sub-Terras "saem do alcance em períodos mais curtos que as outras classes". CORRIGIDO para "perdem sensibilidade em períodos mais curtos que as outras classes", como na legenda da figura de completeza ("Sub-Earths lose sensitivity at shorter periods than larger planets", p. 6); "sair do alcance" sugeria detecção nula.
- Parágrafo 23: 2,1 vezes o total da 2+2 e 3,8 vezes o dos quatro anos, agora com a base explícita (72.420 ÷ 33.870 = 2,14; 72.420 ÷ 19.090 = 3,79).
- Parágrafo 24: "em números arredondados, 91%, 97% e 89%" (90,7%, 97,3% e 89,1%).
- Parágrafo 25: 680, 396, 406, 251, 163 e 75, sem "cerca de", mas com "em valores somados pela reportagem a partir do mapa" (679,6; 395,8; 405,9; 250,8; 163,4; 74,8). A conta de dois anos num só campo ficou mais clara: "Se a 2+2 vale o dobro de dois anos no LOPS2, cada metade rende por volta de 16.935 detecções" (33.870 ÷ 2), e 19.090 é "só 13% a mais" (1,127).
- Parágrafo 27: "Na zona habitável, a classificação é outra." Correto (a 2+2 sobe ao primeiro lugar; a 3+1 segue à frente dos quatro anos, 85,2 contra 84,8).
- Parágrafo 28: "Para cem eventos, a variação típica é de dez para mais ou para menos" (√100 = 10).
- Parágrafo 29: os dois motivos para as anãs M (zona habitável perto da estrela e raio estelar pequeno) conferem com "whose shorter HZ orbital periods and smaller stellar radii favor transit detection" (p. 10).
- Parágrafo 30: "A grande maioria desse grupo é de super-Terras" (antes, "quase todo"); compatível com dois a três planetas do tamanho da Terra entre 16,5 e 21,0 detecções (leitura de gráfico, pendência 3).
- Parágrafo 32: "pico na magnitude 15" (antes, "perto da"): na figura por magnitude, a barra verde mais alta está em V = 15 nas três estratégias (p. 15); "mínimo na magnitude 14", correto.
- Parágrafo 34: "chegam a 0,011 detecção por estrela" (antes, "cerca de 0,011"): o valor impresso é 1.1e-02 nas células de V = 12, 13 e 14 das anãs M da população de 0,3 massa solar, conferido na imagem (p. 16); "entre 0,00002 e 0,002 por estrela, arredondados" (impressos 2,4e-05 e 2,2e-03).
- Parágrafo 35: "Nos percentuais aproximados do artigo", 29%, 51% e 63%: o artigo dá os três com "approximately" (p. 10), o que resolve no texto a diferença do 63% (pendência 4b); 18,3 ± 4,3 (p. 12). A causa ("trânsitos rasos precisam de mais repetições") confere com "Reaching a higher S/N threshold requires a stronger transit signal or a larger number of observed transits" (p. 10).
- Parágrafo 37: verificações de consistência geométrica "conseguem rejeitar por volta de 30%" ("can reject approximately 30%", p. 11).
- Parágrafo 40: a radiação de alta energia "é capaz de provocar erosão atmosférica" ("can drive", p. 11); as erupções "podem gerar" ambientes de radiação intensa ("can produce").
- Parágrafo 44: "Outro grupo examinou a mesma escolha" (antes, "chegou a conclusão de mesma natureza"): formulação neutra, sem dizer que um estudo confirma o outro.
- Parágrafo 45: o trunfo da 2+2 continua no condicional ("espalhariam", "facilitariam"), como o "may" do artigo (p. 10).
- Explicações novas, de conhecimento consolidado e fora do artigo (oscilações estelares, DOI, segundos de arco, L2, curva de luz, G2 e 5.500 °C, binárias espectroscópicas, voláteis, escurecimento de borda, clima espacial, atmosferas primárias e secundárias, fotometria de abertura secundária): nenhuma contradiz a fonte; as menos óbvias foram para a pendência 13. Conta nova: 5.780 − 273 = 5.507, "uns 5.500 graus Celsius".

### Auditoria da postagem curta e do kit

- post-blog.md, números conferidos: 19 mil a 72 mil (19.090 e 72.420); perto de cem pequenos na zona habitável (84,8 a 102); escolha em 2014 (ESA); lançamento no início de 2027 (artigo); 26 telescópios; pouco mais de 5% do céu; umas 10 mil luas cheias (pendência 14); 84 partes por milhão; anã vermelha de 0,3 raio solar, onze vezes mais; 80.157 estrelas; uma chance em 215; 72.420, 33.870 e 19.090; órbitas de até 50 dias; 102 ± 10, 85,2 ± 9,2 e 84,8 ± 9,2; 54,0, 37,5 e 10,9; 1,25 a 2 raios terrestres; 21,0 ± 4,6, 18,6 e 16,5; vale de raios perto de 1,8 raio terrestre; 102 para 60,9. As duas citações são traduções fiéis (p. 9 e p. 4), com aspas curvas e "escreveram os autores no artigo". Linha da revista conforme o estágio (aceito); "Saiba mais" igual ao DOI de fonte.json.
- Corrigido na postagem: (1) parágrafo 9, "porque observa mais estrelas" passou a "sobretudo porque observa mais estrelas" ("mainly reflects the effective number of stellar targets", p. 7); (2) parágrafo 14, "Planeta pequeno na zona habitável não é mundo habitável" passou a "não significa mundo habitável" (o critério radiativo "does not imply actual habitability", p. 11; dizer que não é habitável ia além da fonte); (3) parágrafo 15, "Com sinal dez vezes acima do ruído" passou a "Com limiar de dez vezes o ruído" (é limiar mínimo, S/N ≥ 10); (4) parágrafo 15, "deixa de fora estrelas variáveis e pares estelares que se eclipsam e imitam trânsitos, o que pode inflar a conta" passou a "deixa de fora a variabilidade das estrelas, que pode inflar a conta, e pares estelares que se eclipsam e imitam trânsitos" (o artigo atribui a superestimativa à variabilidade e ao ruído correlacionado; as binárias misturadas reduzem a confiabilidade da lista de candidatos "without directly changing the underlying planetary yield", pp. 11 e 12).
- Corrigido no kit e no editorial: kit.json, meta_texto.chamada, "quantos planetas ela poderia detectar no primeiro pedaço de céu" passou a "a partir do primeiro pedaço de céu"; editorial.json, chamada_redes, "o que ela acharia no primeiro campo a vigiar" passou a "a partir do primeiro campo a vigiar". Motivo: os totais da 2+2 e da 3+1 incluem campos estimados por escala, e a chamada para redes emendava esse campo com "de 19 mil a 72 mil".
- Sem mudança: título SEO, alternativos, linha fina, meta-descrição (85 a 102, com 84,8 arredondado), manchete, os três parágrafos do meta-texto, hashtags e briefing (posições antes dos parágrafos 1, 10 e 14, iguais às da postagem). Palavra-chave "missão PLATO" e as quatro secundárias aparecem na postagem. Nenhuma aspa reta na postagem.
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras regravada para 6.078 e seo.contagem_palavras para 820 (contagem_paragrafos, 17), números do validador; fonte.json com veiculo_curto e licenca_curta; os nove créditos com autor, ano, veículo e estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria.

### Alterado por último

As correções desta auditoria (parágrafo 21 da reportagem; parágrafos 9, 14 e 15 da postagem; chamada do kit; chamada para redes) foram conferidas contra o PDF só pelo próprio auditor, sem segunda leitura independente. Nada mais mudou depois delas.

Estado final: reportagem com 6.078 palavras, 47 parágrafos e 9 figuras; postagem curta com 820 palavras em 17 parágrafos no corpo e 843 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores aprovados (fonte, figuras, materia, editorial, kit e post), 0 erro e 0 aviso.
