# VERIFICAÇÃO — matéria 03 (primeiras imagens do telescópio Roman) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026 contra o comunicado da NASA (RELEASE 26-101, 7 de dezembro de 2026) e sua republicação no Astrobiology.com, a página especial das primeiras imagens, as sete páginas do NASA Science sobre cada vista e a do levantamento do bojo galáctico, o comunicado do lançamento e as páginas de apoio da missão (blog do comissionamento, comissionamento, Wide Field Instrument, coronógrafo, microlentes, Roman e Hubble, biografia de Nancy Grace Roman), todas baixadas em 8 de dezembro de 2026; as nove imagens de figuras.json foram abertas. Siglas: [C] comunicado; [A] Astrobiology.com; [H] página especial; [S1] Carina, [S2] Grande Nuvem, [S3] Beta Carinae, [S4] Fornax A, [S5] Abell 3128, [S6] centro da Via Láctea, [S7] levantamento do bojo, [S8] Órion; [L] lançamento; [B] blog do comissionamento; [CM] comissionamento; [W] Wide Field Instrument; [K] coronógrafo; [M] microlentes; [RH] Roman e Hubble; [Q] biografia. Todas são páginas da web sem paginação: "p. 1" é a página única de cada fonte. A numeração dos parágrafos é a da versão final, contando só os parágrafos de texto (43), sem os marcadores de figura.

## 1. Quanto foi conferido

- `materia.md`: cerca de 310 afirmações na versão recebida (43 parágrafos, 5.672 palavras): números e unidades, datas, nomes de pessoas, cargos, instituições e objetos celestes, cerca de 40 trechos entre aspas, comparações e contas da reportagem, relações de causa e efeito e contexto externo. Todos os números das sete vistas conferem com [C], [H] e [S1]–[S8] (sete imagens; mais de 10 bilhões de pixels; Carina com mais de 1 bilhão de pixels, 9 horas, três campos, cerca de 19 mil anos-luz quadrados, 7.500 anos-luz, mais de 2 milhões de estrelas; Grande Nuvem com cerca de 28 horas, oito filtros, 2,5 terabytes, 10 a 15 milhões de estrelas, mais de 100 mil variáveis entre cerca de 20 bilhões de estrelas; Beta Carinae a 113 anos-luz e bloqueio de mais de 99,9999%; Fornax A a cerca de 65 milhões de anos-luz, mais de 100 imagens, 3 bilhões de anos, quatro supernovas do tipo Ia desde 1980; Abell 3128 a cerca de 800 milhões de anos-luz; 300 milhões de estrelas em 28 campos; Órion a 1.500 anos-luz, oito campos, 10 horas, cerca de 1.800 anos-luz quadrados; 1,4 terabyte por dia; operações plenas até 1º de janeiro de 2027).
- As falas entre aspas (Isaacman, Fox, McEnery, Schlieder, Meshkat, Hurt, Hedges, Beaton, Gilbert, Lu, Benford, Wang, Cady, Poberezhskiy, Zhao, Kruk) foram confrontadas com o original em inglês: todas são traduções fiéis de frases existentes, sem condição suprimida, e os cargos conferem com a página de onde sai cada fala. A fala acrescentada (Beaton, parágrafo 20) também é tradução de frase existente ([S2], p. 1).
- `figuras.json`: cerca de 75 afirmações (9 legendas, textos alternativos, rótulos, legendas originais e créditos). Os 9 créditos são idênticos aos do LEIAME da coordenação; as 9 imagens foram abertas e comparadas com legenda e texto.
- `editorial.json`: cerca de 30 afirmações (título, linha fina, chamada, tags, 19 fontes com endereços e datas). `fonte.json`: cerca de 15 (título, autora, veículo, licença, endereços, citação). Nenhum erro.
- Total aproximado: 430 afirmações.
- Saldo: 10 erros e imprecisões corrigidos (8 no texto, 2 em legendas); 11 suavizações; 6 acréscimos de completude; 1 dado de contexto externo atualizado (contado entre os erros); 1 correção de metadado. Nenhum marcador de figura precisou ser movido; nenhum parágrafo novo (continuam 43, o maior com 159 palavras).
- Validadores ao final: `materia` APROVADO (5.845 palavras, 43 parágrafos, 9 figuras, 0 erro, 0 aviso); `editorial` APROVADO; `figuras` APROVADO; `fonte` APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 27. Estava: "A página da missão contabiliza mais de 5.900 exoplanetas conhecidos, a maioria achada por métodos que favorecem mundos grandes e colados às suas estrelas." Ficou: "A contagem da NASA passou de 6 mil exoplanetas confirmados em setembro de 2025, e a maioria deles foi achada por métodos que favorecem mundos grandes e colados às suas estrelas." Motivo: o número de [S7] (p. 1) está desatualizado; a NASA anunciou em 17 de setembro de 2025 que sua contagem chegou a 6 mil (confirmado por busca na web: nasa.gov, jpl.nasa.gov, ipac.caltech.edu). Ver pendência 1.
2. Parágrafo 32. Estava: "É um campo profundo, e o aglomerado ocupa só o primeiro plano. Atrás dele se espalham centenas de milhares de galáxias, algumas em fusão, uma galáxia água-viva que perde tentáculos de gás ao atravessar o gás quente do aglomerado e arcos azulados [...]". Ficou: "É um campo profundo, e o aglomerado é só uma das camadas da cena. Atrás dele, ao lado e na frente se espalham centenas de milhares de galáxias, algumas em fusão. Há uma galáxia água-viva que perde tentáculos de gás ao atravessar o gás quente que preenche o aglomerado e há arcos azulados [...]". Motivo: [S5] (p. 1) diz que os objetos estão "physically behind, next to, and in front of the galaxy cluster"; o aglomerado não é o primeiro plano (as estrelas da Via Láctea e outras galáxias estão na frente dele), e a galáxia água-viva atravessa o gás do próprio aglomerado, logo não está atrás dele.
3. Parágrafo 43. Estava: "quando lhe perguntaram pela maior descoberta do Hubble". Ficou: "quando lhe perguntaram pela descoberta mais interessante do Hubble". Motivo: [Q] (p. 1): "the most interesting discovery by Hubble"; o parágrafo 8 já usava a forma certa.
4. Parágrafo 4. Estava: "algo entre 200 e 800 fotos de um celular comum". Ficou: "algo entre 200 e 830 fotos de um celular comum". Motivo: conta refeita (seção 5): 10 bilhões ÷ 12 milhões = 833.
5. Parágrafo 6. Estava: "precisou de 432 apontamentos para cobrir a área que o Roman registra com dois." Ficou: "precisou de 432 apontamentos para cobrir mais ou menos a área que o Roman registra com dois." Motivo: [RH] (p. 1): "432 pointings to cover roughly the same area".
6. Parágrafo 19. Estava: "Parte do gás da galáxia vazou". Ficou: "Boa parte do gás da galáxia vazou". Motivo: [S2] (p. 1): "Much of the LMC's gas has leaked out".
7. Parágrafo 11. Estava: "segundo o engenheiro óptico Alden Jurling". Ficou: "segundo o engenheiro óptico sênior Alden Jurling". Motivo: cargo exato em [B] (p. 1): "a senior optical engineer working on Roman at NASA Goddard".
8. Parágrafo 14. Estava: "Entre os recortes ampliados há uma estrela com jato ativo". Ficou: "Entre os recortes ampliados há estrelas jovens que disparam jatos de plasma". Motivo: a legenda do recorte em [S1] (p. 1) diz "Young stars embedded in a dense braid of dust are blasting out jets of plasma"; "Star with Active Jet" é só o título do recorte.
9. Legenda de fig03. Estava: "que a equipe do Roman observou primeiro para calibrar o telescópio." Ficou: "que a equipe do Roman observou para calibrar o telescópio e, com tempo extra, para revelar a barra densa de estrelas." Motivo: "primeiro" podia ser lido como "o primeiro alvo do telescópio", o que nenhuma fonte diz; a legenda original de [C] (p. 1) diz "targeted it for calibration purposes, then spent extra observation time to reveal its dense bar of stars".
10. Legenda de fig07. Estava: "é a única das primeiras observações do Roman que inclui também espectros". Ficou: "é a única das primeiras imagens do Roman que inclui também espectros". Motivo: [C] (p. 1): "the only one of Roman's first images that includes spectra".

### Suavização

11. Parágrafo 2. Estava: "e nenhuma descoberta foi anunciada com elas." Ficou: "e, fora achados miúdos, como uma galáxia de fundo que não constava de catálogos, nenhuma descoberta foi anunciada com elas." Motivo: a frase era absoluta; [S8] (p. 1) registra "a previously uncatalogued spiral galaxy" na imagem de Órion. O sentido da ficha (demonstração, não descoberta) fica preservado.
12. Parágrafo 8. Estava: "Sua batalha mais dura foi convencer o Congresso americano a aprovar o Hubble". Ficou: "Um dos maiores desafios da carreira dela foi convencer o Congresso americano a aprovar o Hubble". Motivo: [Q] (p. 1): "One of the biggest challenges of her career".
13. Parágrafo 9. Estava: "o relatório em que as Academias Nacionais dos Estados Unidos fixam as metas da astronomia." Ficou: "[...] recomendam as prioridades da astronomia." Motivo: o levantamento decenal recomenda prioridades; não as fixa (contexto externo).
14. Parágrafo 10. Estava: "mantêm o telescópio numa órbita de halo estável. Ele gasta pouco combustível, tem vista ampla do céu". Ficou: "mantêm o telescópio alinhado com a Terra numa órbita de halo relativamente estável. Ele gasta pouco combustível para manter a posição, tem vista ampla do céu". Motivo: [CM] (p. 1) fala em "stable, halo orbit", mas explica que o lugar permite "a relatively steady orbit without using much fuel" e que o objeto fica "lined up with Earth"; órbitas de halo em torno de L2 exigem correções periódicas, e "estável" sem qualificação induziria o leitor a erro.
15. Parágrafo 12. Estava: "um ganho de pelo menos 80 vezes no tempo, pelas contas da reportagem". Ficou: "um ganho da ordem de 80 vezes no tempo, pelas contas da reportagem". Motivo: "more than a month" ([C], p. 1) é tempo de calendário de telescópios anteriores, não horas de exposição; a razão de 80 vale para um mês de 30 dias (seção 5) e não sustenta "pelo menos".
16. Parágrafo 20. Estava: "e observá-las garante que o telescópio mede direito". Ficou: "e observá-las ajuda a garantir que o telescópio mede direito". Motivo: [S2] (p. 1): "helps scientists ensure".
17. Parágrafo 30. Estava: "As cascas se formam quando as estrelas de uma galáxia engolida oscilam no poço gravitacional da maior". Ficou: "Na explicação mais aceita, as cascas se formam quando [...]". Motivo: a explicação não está nas fontes; é contexto externo (modelo de oscilação das estrelas capturadas, consolidado na literatura), e passou a ser apresentada como explicação, não como fato observado na imagem.
18. Parágrafo 31. Estava: "ou uma a cada 11 ou 12 anos, pelas contas da reportagem". Ficou: "ou, em média, uma a cada 11 ou 12 anos, pelas contas da reportagem". Motivo: é média de quatro eventos em 46 anos, não um ritmo regular.
19. Parágrafo 38. Estava: "porque os cálculos são complexos demais para os computadores de bordo". Ficou: "porque os cálculos são complexos demais para os computadores de bordo darem conta com eficiência". Motivo: [S3] (p. 1): "too complex for its onboard computers to handle efficiently".
20. Parágrafo 40. Estava: "as imagens diretas de exoplanetas se limitam a superjúpiteres com menos de cem milhões de anos, tão jovens que ainda brilham com o calor da formação, em geral longe de suas estrelas." Ficou: "as imagens diretas de exoplanetas se limitam a planetas enormes e brilhantes, em geral superjúpiteres com menos de cem milhões de anos, tão jovens que ainda brilham com o calor da formação e que costumam orbitar longe de suas estrelas." Motivo: [S3] (p. 1): "limited to enormous, bright planets. These worlds are typically super-Jupiters [...] They also tend to be very far away"; o limite é "planetas enormes e brilhantes", e superjúpiter é o caso típico.
21. Parágrafo 40. Estava: "telescópio que a NASA estuda, ainda sem data de lançamento,". Ficou: "telescópio que a NASA estuda, ainda em fase de conceito,". Motivo: [C] e [S3] (p. 1) chamam o Habitable Worlds Observatory de "concept"; "sem data de lançamento" era contexto externo dispensável.

### Completude

22. Parágrafo 12. Acrescentado: "a maior vista em alta resolução do complexo já obtida, segundo a NASA." Fonte: [S1] (p. 1): "the largest high-resolution view of the star-forming Carina Nebula Complex ever seen"; [C] (p. 1): "some of the largest and most detailed views yet".
23. Parágrafo 13. Acrescentado: "A visão infravermelha do Roman atravessa a poeira que barra os telescópios ópticos e revela mais da estrutura da nebulosa, diz a NASA." Fonte: legenda de Carina em [C] (p. 1); o dado estava só na legenda da figura.
24. Parágrafo 15. Acrescentado: "e uma última parte fotografará áreas ainda menores com todos os filtros e ferramentas de espectroscopia." Fonte: [S1] (p. 1), terceira parte do Galactic Plane Survey.
25. Parágrafo 20. Acrescentado: "além de aglomerados densos e de galáxias mais distantes ao fundo." Fonte: legenda da Grande Nuvem em [C] (p. 1); estava só na legenda da figura.
26. Parágrafo 20. Acrescentada a fala: "“Nunca tivemos uma vista tão grande e contínua da Grande Nuvem nesta resolução”, disse Beaton." Fonte: [S2] (p. 1): "We've never had such a large, fully connected view of the LMC at this resolution" (Rachael Beaton, já apresentada no parágrafo 19 com o cargo exato).
27. Parágrafo 29. Acrescentado: "Segundo a NASA, ela ainda deve ficar mais elíptica, porque a estrutura espiral costuma não sobreviver à fusão com uma galáxia de massa parecida." Fonte: [H] (p. 1): "Fornax A will eventually morph to become more elliptical"; [S4] (p. 1): "A spiral structure typically will not survive merging with a similarly massive galaxy".

### Contexto externo acrescentado

28. Nenhum além do item 1 (contagem de exoplanetas da NASA em setembro de 2025, confirmada por busca na web).

### Metadados

29. `editorial.json`, campo `estimativa_palavras`. Estava: 5672. Ficou: 5845. Motivo: número do validador após as correções. `fonte.json` não precisou de alteração.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pelo checador; nos casos marcados, também pela busca na web feita na apuração):
- Parágrafo 6: o Hubble está em órbita desde 1990.
- Parágrafo 7: micrômetro é milésimo de milímetro; a poeira desvia e absorve mais a luz azul que a de comprimento de onda longo; a expansão do universo estica a luz das galáxias distantes para o infravermelho (este último também em [W]).
- Parágrafo 9: o Roman nasceu como WFIRST, foi a primeira prioridade entre as grandes missões espaciais no levantamento decenal de 2010 e ganhou o nome atual em 20 de maio de 2020 (busca na apuração: nap.edu, jpl.nasa.gov, stsci.edu, aas.org); 8h26 em Brasília (conta, seção 5).
- Parágrafo 12: o ano-luz vale cerca de 9,5 trilhões de quilômetros.
- Parágrafo 13: o Hubble produz quatro raios de difração e o Webb, seis grandes e dois menores.
- Parágrafo 14: o IPAC é o centro de dados e ciência do Caltech; nebulosas planetárias nada têm a ver com planetas e são cascas de gás expelidas por estrelas parecidas com o Sol no fim da vida.
- Parágrafo 16: Henry Draper fez em 1880 a primeira fotografia da Nebulosa de Órion ([C] só diz "photographed since 1880").
- Parágrafo 17: *proplyds* abrevia, em inglês, discos protoplanetários; jatos de protoestrelas formam os objetos Herbig-Haro (coerente com [S6] e com a fala de Hurt em [S8]).
- Parágrafo 19: a Grande Nuvem de Magalhães fica a cerca de 160 mil anos-luz e se vê a olho nu de boa parte do Brasil.
- Parágrafo 24: o buraco negro central chama-se Sagitário A* e tem cerca de 4 milhões de massas solares.
- Parágrafo 25: definição de bojo galáctico.
- Parágrafo 26: a microlente decorre da relatividade geral; sinais de planetas duram de horas a poucos dias (os de buracos negros, que podem durar anos, estão em [S7]).
- Parágrafo 28: trânsito é o método dos telescópios Kepler e TESS.
- Parágrafo 29: o impacto que encerrou a era dos dinossauros ocorreu há 66 milhões de anos.
- Parágrafo 31: supernova do tipo Ia é a explosão termonuclear de uma anã branca; dois grupos concluíram em 1998 que a expansão acelera; Nobel de Física de 2011.
- Parágrafo 32: a explosão de vida animal do Cambriano começou há cerca de 540 milhões de anos.
- Parágrafo 33: o grism combina prisma e rede de difração; o desvio para o vermelho das linhas dá a distância.
- Parágrafo 34: definições de matéria escura e de lente fraca (coerentes com [RH]).
- Parágrafo 36: Bernard Lyot inventou o coronógrafo no começo dos anos 1930 para estudar a coroa solar.
- Parágrafo 37: um picômetro é 10⁻¹² m; o "buraco escuro" é a região perto da estrela em que a luz espalhada é cancelada por interferência.
- Parágrafo 27: contagem da NASA acima de 6 mil exoplanetas desde setembro de 2025 (busca na web; ver pendência 1).

Confiança média (plausível e coerente com as fontes, mas é leitura ou estimativa da redação):
- Parágrafo 4: câmeras de celular comuns têm de 12 a 50 megapixels (a faixa varia por modelo; a conta só serve de ordem de grandeza).
- Parágrafo 25: as duas janelas de 72 dias caem "na primavera e no outono do Hemisfério Norte" ([S7] diz "each spring and fall", sem hemisfério; a NASA escreve do ponto de vista dos Estados Unidos).
- Parágrafo 26: "Daí a vigilância a cada 12 minutos" liga a cadência à duração dos sinais; é inferência da redação.
- Parágrafo 30: a explicação das cascas por oscilação das estrelas capturadas (agora com "na explicação mais aceita") e a identificação do buraco negro alimentado pela fusão com o dos lobos de rádio (as fontes falam de "an active supermassive black hole" no núcleo e de "radio lobes from its central black hole").
- Parágrafo 34: atribuir as dezenas de milhares de supernovas do tipo Ia ([RH]) ao High-Latitude Time-Domain Survey, que [S4] descreve como o levantamento que busca supernovas.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a marca de 6 mil exoplanetas (17 de setembro de 2025) veio dos títulos e do resumo da busca (páginas nasa.gov, jpl.nasa.gov, ipac.caltech.edu), sem abrir as páginas. A contagem cresce continuamente; o texto diz "passou de 6 mil", o que segue verdadeiro.
2. Valores lidos em gráficos: nenhum. Há leituras de imagem feitas pela redação: o "pontinho alaranjado" do buraco negro (parágrafo 1, apoiado em [S6]), a cavidade de Gum 31 no centro do recorte (parágrafo 13) e a descrição dos quadros do vídeo de Beta Carinae (parágrafos 35 e 38, legendas de fig04 e fig05). O GIF não tem escala nem rótulos, e não se sabe se a escala de cores é fixa entre os quadros: "mancha clara" e "vestígio tênue" são descrições visuais, não medidas.
3. Inconsistências da fonte, mantidas na forma do comunicado: tempo de Órion, 10 horas em [C], [H] e no texto de [S8], 11 horas na legenda da imagem em [S8]; maior imagem com "more than 10 billion pixels" em [C] e "10 gigapixels" em [H]; área de Carina "about" ([C]) e "more than" ([H]) 19 mil anos-luz quadrados; Abell 3128 a "about" ([C]) e "over" ([S5]) 800 milhões de anos-luz; galáxias ao redor de Abell 3128, "hundreds of thousands" em [C] e "thousands" em [S5]; asterossismologia em 300 mil gigantes vermelhas ([S6], usado no texto), "a million giant stars" ([S7]) e "hundreds of thousands" ([RH]); barra da Grande Nuvem que "stretches across its midsection" ([C]) e "offset from its midsection" ([H], [S2]); fusão de Fornax A que "began" ([C]) e "happened" ([H]) há 3 bilhões de anos, "well underway but not complete" ([S4]); cargo de Dominic Benford, "Roman project scientist" ([S4], de onde sai a fala citada) e "Roman telescope program scientist" ([S5]); a comparação dos televisores 4K, atribuída por McEnery à maior imagem planejada ([S6], forma usada no texto) e por [H] ao levantamento High-Latitude Wide-Area; [B] diz que o desempenho ficou "nearly 30% better than the Roman team predicted", mas a conta (63 ÷ 90) mede a folga em relação ao requisito, e o texto reproduz a formulação do blog.
4. Estágio de publicação: é comunicado de imprensa, sem artigo científico. As páginas da NASA podem ser atualizadas; o início das operações plenas "até 1º de janeiro de 2027" e dos levantamentos centrais em janeiro de 2027 são previsões. O critério formal de sucesso do coronógrafo (planetas e discos 10 milhões de vezes mais fracos que a estrela) ainda não foi atingido segundo as fontes, e o texto diz isso.
5. Licença e direitos das figuras: créditos no formato do LEIAME ("uso livre com crédito, conforme as diretrizes de mídia da NASA"); os termos específicos do STScI, do Caltech/IPAC e do JPL não foram conferidos. O texto do comunicado é da NASA (domínio público nos Estados Unidos).
6. Inferências da redação: a identificação do círculo da colagem como o teste do coronógrafo e a ordem das faixas (parágrafo 5 e legenda de fig01) foram feitas por comparação visual com os recortes, porque a legenda original diz só "A collage of the first images"; a identificação é muito provável (seis faixas do Wide Field Instrument mais um círculo, sete vistas), mas não está escrita na fonte. Demais inferências: as listadas como confiança média na seção 3 e as contas "pelas contas da reportagem" (seção 5).
7. Endereços que não abriram (registrados na apuração): a tag do coronógrafo, a busca e três matérias anteriores do Astrobiology.com (403 e 429); assets.science.nasa.gov não está liberado, então as imagens inteiras em resolução total e os recortes de detalhe das páginas do NASA Science não foram vistos, e as figuras são os recortes publicados no comunicado.
8. Versão conferida: comunicado RELEASE 26-101 de 7 de dezembro de 2026 (página atualizada no mesmo dia) e republicação do Astrobiology.com de 7 de dezembro, cujo texto corrido é idêntico ao da NASA, sem as legendas das fotos; páginas de apoio baixadas em 8 de dezembro de 2026. Nenhuma página foi baixada de novo nesta checagem.
9. Inconsistência da fonte vista na rodada final: a página de Fornax A ([S4]) situa a espiral NGC 1317 "just left of center" no texto e "just right of center" na legenda da galeria; [C] e [H] dizem "left", e o recorte publicado mostra a espiral à esquerda do centro. O parágrafo 29 e a legenda de fig06 seguem [C].
10. Margem da postagem curta: 846 palavras contando corpo, intertítulo e "Saiba mais", para um teto de 850. Qualquer acréscimo na edição precisa ser compensado com corte.

## 5. Contas refeitas

- Parágrafo 4 (pixels em fotos de celular): 10.000.000.000 ÷ 50.000.000 = 200; 10.000.000.000 ÷ 12.000.000 = 833 → "algo entre 200 e 830 fotos" (era 800; corrigido).
- Parágrafo 6 (megapixels): 18 detectores 4K de 4.096 × 4.096 = 16,8 milhões de pixels cada; 18 × 16,8 milhões = 302 milhões → coerente com "300 megapixels".
- Parágrafo 9 (horário): 7h26 no horário de verão da costa leste (UTC−4) = 11h26 UTC = 8h26 em Brasília (UTC−3). Certo.
- Parágrafos 9 e 11 (dia da semana e intervalo): 7 de dezembro de 2026 é segunda-feira ([C]); de 30 de agosto a 7 de dezembro são 1 + 30 + 31 + 30 + 7 = 99 dias = 14 semanas + 1 dia, logo 30 de agosto de 2026 foi domingo ([L] confirma) e as imagens saíram 99 dias após o lançamento. Certo.
- Parágrafo 10 (L2): 1.000.000 milhas × 1,609 km = 1.609.344 km ≈ 1,6 milhão de km; ÷ 384.400 km (distância média da Lua) = 4,19 → "pouco mais de quatro vezes". Certo.
- Parágrafo 11 (óptica): 1 − 63 ÷ 90 = 1 − 0,70 = 0,30 → "quase 30%" (ver pendência 3 sobre requisito e previsão).
- Parágrafo 12 (Carina): mais de um mês ≈ 30 dias × 24 h = 720 h; 720 ÷ 9 = 80 → "da ordem de 80 vezes" (era "pelo menos"; suavizado). √19.000 = 137,8 → "um quadrado de quase 138 anos-luz de lado". Certo.
- Parágrafo 15 (Lua cheia): 691 graus quadrados ÷ 3.500 luas = 0,197 grau quadrado por Lua; uma Lua de 0,5° de diâmetro tem π × 0,25² = 0,196 grau quadrado. Coerente com a comparação da NASA.
- Parágrafo 18 (Órion impressa): 15 pés × 0,3048 m = 4,57 m → "cerca de 4,6 metros de lado". Certo.
- Parágrafo 25 (área do levantamento do bojo): 1,7 ÷ 0,196 = 8,7 luas (Lua de 0,50°); 1,7 ÷ 0,212 = 8,0 luas (Lua de 0,52°) → "oito ou nove luas cheias". Certo.
- Parágrafo 29 (luz de Fornax A): 65 milhões de anos-luz ↔ luz emitida há cerca de 65 milhões de anos, perto dos 66 milhões de anos do impacto → "mais ou menos". Certo.
- Parágrafo 31 (supernovas): 2026 − 1980 = 46 anos; 46 ÷ 4 = 11,5 → "em média, uma a cada 11 ou 12 anos"; Via Láctea, uma a cada 100 a 200 anos ([S4]). Certo.
- Parágrafo 32 (Abell 3128): luz de cerca de 800 milhões de anos contra cerca de 540 milhões de anos do Cambriano → saiu uns 260 milhões de anos antes ("muito antes"). Certo.
- Parágrafo 37 (picômetros): 10 pm = 10 × 10⁻¹² m = 10⁻¹¹ m; o átomo de hidrogênio tem cerca de 0,1 nm = 100 pm de diâmetro → um décimo. Certo.
- Parágrafo 38 (bloqueio): 100% − 99,9999% = 0,0001% = 10⁻⁶ → "de cada milhão de fótons, menos de um passou". Certo.
- Parágrafo 39 (critério do coronógrafo): 10 milhões de vezes mais fraco = 10⁻⁷ em contraste, número diferente do bloqueio de 10⁻⁶; o texto separa os dois, como pede o dossiê.
- Parágrafo 41 (dados): 1,4 TB × 365 = 511 TB ≈ 0,51 PB → "mais de meio petabyte por ano". Certo. 1º de janeiro de 2027: 7/12/2026 é segunda; 28/12 também; 1º/1 cai numa sexta-feira, como diz [C].
- Parágrafo 43 (anos): 2026 − 1959 = 67 → "Sessenta e sete anos depois". Certo.

## 6. Figuras

Todas as nove imagens foram abertas e comparadas com a legenda original, com o crédito do LEIAME (idênticos nos nove itens) e com o texto. Os marcadores estão junto do parágrafo que trata de cada imagem; nenhum foi movido.

- fig01 (colagem, 3.840 × 2.160 px). Seis faixas verticais e um círculo central; da esquerda para a direita, Carina, Abell 3128, centro da Via Láctea, Grande Nuvem (com a nebulosa arroxeada em S), Órion e Fornax A, como diz a legenda; o círculo azul-esverdeado pixelado tem o padrão dos quadros do coronógrafo. Legenda correta; identificação do círculo é inferência (pendência 6). Marcador depois do parágrafo 4 e antes do parágrafo 5, que descreve a colagem.
- fig02 (recorte de Carina). Cavidade clara no centro, nuvens de poeira e estrelas com raios: confere com "perto do centro [...] Gum 31". Legenda correta. Marcador depois do parágrafo 12 (Carina) e antes do 13 (Gum 31).
- fig03 (recorte da Grande Nuvem). Campo denso de estrelas alaranjadas e nebulosa em S no canto inferior direito. Legenda corrigida (item 9). Marcador depois do parágrafo 19 e antes do 20, que descreve a imagem.
- fig04 (quadro 1 de 32 do vídeo de Beta Carinae). Mancha circular clara e granulada no centro, cercada de ruído. Legenda correta, diz que é quadro de vídeo; a leitura da mancha como luz residual é da redação (pendência 2). Marcador depois do parágrafo 35, que descreve o primeiro quadro.
- fig05 (quadro 32 de 32). Campo azul-escuro quase uniforme, com resto circular muito tênue. Legenda correta. Marcador depois do parágrafo 38, que descreve o último quadro.
- fig06 (recorte de Fornax A). Galáxia oval no centro com cascas e véus, espiral NGC 1317 acima e à esquerda do centro; pequenas áreas pretas nos cantos superiores (borda do campo). Legenda correta. Marcador depois do parágrafo 29 (Fornax A) e antes do 30 (cascas).
- fig07 (recorte de Abell 3128). Galáxias elípticas e espirais e algumas estrelas com raios; não há espectros no recorte, como a legenda avisa. Legenda corrigida (item 10). Marcador depois do parágrafo 32 (Abell 3128) e antes do 33 (espectros).
- fig08 (recorte do centro da Via Láctea). Mar de estrelas douradas e alaranjadas, mais azulado no alto, com filamentos escuros de poeira e um brilho alaranjado na parte de baixo. Legenda correta. Marcador depois do parágrafo 23, que trata do mosaico (a abertura, parágrafo 1, também o descreve).
- fig09 (recorte de Órion). Nebulosa azul no centro, envolta por nuvens avermelhadas. Legenda correta (10 horas, como em [C]; ver pendência 3). Marcador depois do parágrafo 16 (Órion) e antes do 17.
