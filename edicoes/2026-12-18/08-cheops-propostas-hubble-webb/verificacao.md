# VERIFICAÇÃO — matéria 08 (via rápida do CHEOPS para as equipes do Hubble e do Webb) · edição de 18 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o anúncio da ESA republicado pelo Astrobiology.com (texto e imagem do post), a página "CHEOPS Running Call" (atualizada em 20 de novembro de 2026), o documento de regras CHEOPS-EST-SCI-TN-018 v1.0 (8 de julho de 2026), a carta-convite ESA-SCI-DIR-AO-025, a página "Observing with CHEOPS", as páginas da ESA sobre o CHEOPS, o PDF do arXiv de Barat et al. (arXiv:2605.02036v1), Benz et al. (arXiv:2009.11633) e as páginas do Webb e do Hubble na NASA. "p. N" é a página do PDF citado (documento de regras: 22 páginas; Barat et al.: 36 páginas); o post tem uma página só (p. 1), e "§N do anúncio" indica o parágrafo do texto da ESA. Os parágrafos da matéria são numerados sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações (números, datas, nomes, instituições, instrumentos, citações, relações de causa, contas e comparações) em 44 parágrafos.
- figuras.json: cerca de 35 afirmações nas três legendas, textos alternativos, rótulos e créditos.
- editorial.json: cerca de 30 (título, linha fina, chamada, 12 fontes com endereço e papel, etiquetas). fonte.json: cerca de 12.
- Total aproximado: 370 afirmações.
- Saldo: 12 erros e imprecisões corrigidos (10 no texto e 2 nas legendas), 5 suavizações, 5 acréscimos de completude, 4 correções de metadados. Nenhum contexto externo novo foi acrescentado além do que as próprias correções exigiram (faixa do Webb e tamanho de pizza, ver seção 3).
- Os 19 trechos entre aspas da matéria foram conferidos contra o original: 16 citações de frases (5 do anúncio, 1 da carta-convite, 3 da página da chamada, 6 do documento de regras e 1 do resumo de Barat et al.) e 3 termos ("nova", "filtragem de seixos", "glória"). Todos são traduções fiéis, sem condição suprimida.
- Validadores ao fim da checagem: materia APROVADO (5.614 palavras, 44 parágrafos, 3 figuras, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO. estimativa_palavras regravada para 5.614.
- Os endereços do documento de regras e da carta-convite citados em editorial.json foram testados e abrem (PDF).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 17. Estava: "mostram que a subida na ponta curta do espectro bate com o que se mede fora do alcance do Webb". Ficou: "medidas independentes em faixas largas do visível ao infravermelho próximo, mostram que a subida na ponta curta do espectro do Webb se confirma na borda do seu alcance". Motivo: o NIRISS SOSS começa em cerca de 0,6 micrômetro; no gráfico, o ponto do CHEOPS (cerca de 0,63 µm) e o do TESS (cerca de 0,77 µm) caem dentro da faixa coberta pelos pontos vermelhos do NIRISS, e não fora dela. Barat et al., p. 1–2 e p. 5 (seção 4.1: "The transit depths retrieved in SOSS are consistent with photometric TESS and CHEOPS transit depths"); imagem da figura 1.
2. Parágrafo 44. Estava: "mais ou menos o tamanho de uma pizza grande". Ficou: "mais ou menos o diâmetro de uma pizza média". Motivo: no Brasil, a pizza grande costuma ter 35 cm e a média, 30 cm (não há padrão oficial; conferido em busca). O espelho do CHEOPS tem 30 cm efetivos (documento de regras, p. 6).
3. Parágrafo 44. Estava: "O primeiro prazo depois do anúncio". Ficou: "O primeiro prazo depois da republicação do anúncio". Motivo: a data do texto original da ESA não foi confirmada; a conta do prazo (31 de dezembro) vale a partir da republicação, de 18 de dezembro (post, p. 1).
4. Parágrafo 18. Estava: "uma chance de cerca de 0,3% de o sinal ser obra do acaso". Ficou: "uma chance de cerca de 0,3% de o ruído, sozinho, produzir um sinal daquele tamanho". Motivo: a probabilidade associada a 3 sigmas é a de o ruído gerar um sinal daquele tamanho, não a de o sinal ser falso; o valor (0,27%) está certo. Contexto externo.
5. Parágrafo 5. Estava: "o Hubble somava cerca de 36 anos e meio no espaço". Ficou: "quase 36 anos e oito meses". Motivo: de 24 de abril de 1990 a 18 de dezembro de 2026 são 36 anos, 7 meses e 24 dias (página do Hubble na NASA; conta na seção 5).
6. Parágrafo 7. Estava: programas de observador geral "são aqueles em que pesquisadores de fora das equipes das missões ganham horas de observação por concurso". Ficou: "são os abertos a toda a comunidade científica, em que os pesquisadores disputam horas de observação por concurso". Motivo: os programas GO do Hubble e do Webb são abertos a qualquer pesquisador, inclusive de equipes das missões; o que fica reservado às equipes é o tempo garantido. Contexto externo.
7. Parágrafo 11. Estava: o Webb "deixa de fora quase toda a luz azul". Ficou: "deixa de fora a luz azul e a verde". Motivo: o Webb começa em cerca de 0,6 micrômetro (600 nm), no vermelho visível; azul e verde ficam inteiramente fora (página da NASA, conferida em busca: "0.6 to 28.5 microns").
8. Parágrafo 29. Estava: as 250 órbitas "comportam no máximo dez propostas por ano que peçam o teto". Ficou: "o equivalente a dez propostas que peçam o teto de 25 órbitas". Motivo: as reservas de 125 + 125 órbitas são as do primeiro ano, e o documento diz que a fatia de até 10% "may vary depending on demand and mission-planning constraints"; "no máximo, por ano" não está sustentado (documento de regras, p. 8, seção 4.4, e p. 19, seção 8, passo 4).
9. Parágrafo 39. Estava: "até 20% do tempo científico, e a equipe da missão, pelo menos 80%, como já descrevia uma página da ESA de 2019". Ficou: "até 20% ... pelo menos 80%, segundo a tabela do portal Cosmos. Uma página da ESA de 2019 já apresentava essa divisão, em 80% e 20%". Motivo: "Up to 20%" e "At least 80%" são da tabela da página "Observing with CHEOPS"; a página "Science operations" (19 de março de 2019) diz 80% e 20%, sem "até" nem "pelo menos".
10. Parágrafo 42. Estava: "Os dados obtidos ficam exclusivos da equipe proponente por um ano, contado a partir da última visita". Ficou: "ficam de acesso exclusivo do pesquisador principal e de um contato indicado na proposta por um ano, contado a partir da última visita de cada pedido de observação". Motivo: o documento restringe o acesso ao PI e ao contato adicional e conta o prazo por pedido de observação (documento de regras, p. 21–22, seção 10).
11. Legenda da fig02. Estava: "cai durante cerca de duas horas", sem ressalva. Ficou: "cerca de duas horas (leitura aproximada do eixo de tempo)". Motivo: a duração não está escrita no texto do artigo; é leitura do gráfico (vale de cerca de −1 a +1 hora). O parágrafo 24 da matéria já trazia a ressalva.
12. Legendas da fig01 e da fig02. Estava: "versão adaptada da Figura 2 do artigo" e "É a Figura 1 do artigo". Ficou: "versão adaptada de um gráfico do artigo" e "É um gráfico do artigo". Motivo: na newsletter, a Figura 1 do artigo é a figura 2 da matéria e vice-versa; a legenda não cita figura pelo número do artigo (o número segue no campo rotulo_original).

### Suavização

13. Parágrafo 1. Estava: "Dessa junção saiu uma leitura mais firme da atmosfera do planeta". Ficou: "Dessa junção saiu uma análise da atmosfera do planeta". Motivo: "mais firme" é comparação sem base nas fontes; o anúncio diz só que a análise conjunta "demonstrated" que a fotometria do CHEOPS dá "important constraints" (post, p. 1, §4 do anúncio).
14. Parágrafo 8. Estava: "É esse rito que as equipes do Hubble e do Webb podem agora pular". Ficou: "É esse rito que as propostas coordenadas com o Hubble e o Webb pulam". Motivo: a via rápida está no documento de regras desde 8 de julho de 2026; "agora" sugere regra nova de dezembro (documento de regras, p. 19, seção 8, passo 3).
15. Parágrafo 16. Estava: "TOI-1130 exigiu ainda o programa PIPE". Ficou: "levou a equipe a usar ainda o programa PIPE". Motivo: o artigo diz que a equipe escolheu o PIPE por ser a estrela "relatively faint for CHEOPS", não que fosse obrigatório (Barat et al., p. 3).
16. Parágrafo 20. Estava: "O grupo não achou sinal de hélio". Ficou: "não achou sinal significativo de hélio". Motivo: o artigo diz "no significant He I 1.083 µm absorption signal" (Barat et al., p. 2).
17. Parágrafo 34. Estava: "A dificuldade tem origem física". Ficou: "Parte da dificuldade tem origem física". Motivo: o documento atribui a inviabilidade rotineira de observações coordenadas ao "small mission size, available resources, and operational constraints"; a explicação orbital é da reportagem (documento de regras, p. 11, seção 4.11).

### Completude

18. Parágrafo 2. Acrescentado: "para permitir a complementaridade entre as missões", o objetivo declarado no anúncio ("To enable complementarity between the missions"; post, p. 1, §2 do anúncio).
19. Parágrafo 3. Acrescentado: "O texto da ESA apresenta a medida como um caminho mais rápido para obter fotometria complementar do CHEOPS em apoio a programas em andamento do Hubble e do Webb, 'sujeito às checagens de viabilidade aplicáveis'." Motivo: a frase e a ressalva entre parênteses do anúncio não estavam na matéria (post, p. 1, §3 do anúncio). A frase foi posta no parágrafo 3 para o parágrafo 2 não passar de 160 palavras.
20. Parágrafo 30. Acrescentado: "(outra seção do mesmo documento aceita que ele seja o pesquisador principal ou um coinvestigador)". Motivo: a seção 5.2.2 fala só em coinvestigador; a seção 4.4 aceita "the PI or a Co-I" (documento de regras, p. 8 e p. 14).
21. Parágrafo 41. Acrescentado: "Em casos excepcionais, diz o documento, uma observação pode ser agendada com só um mês de antecedência, sem garantia." Motivo: dado concreto do documento ligado ao prazo de execução (documento de regras, p. 8, seção 4.2).
22. Legenda da fig01. Acrescentado: "o painel de baixo traz a diferença entre cada ponto e o modelo". Motivo: o painel de resíduos aparece na imagem e na legenda original e não era explicado.

### Contexto externo acrescentado

Nenhum dado externo novo entrou como informação. As correções 2, 4, 6 e 7 usam contexto (tamanho de pizza, definição de valor de significância, regra dos programas GO, faixa do Webb), listado na seção 3.

### Metadados

23. Parágrafo 27. Estava: "até 120 órbitas, cerca de 8,2 dias". Ficou: "cerca de 8,2 dias pelas mesmas contas". Motivo: a conversão é da reportagem e precisa da marca.
24. editorial.json, fonte de Barat et al. Estava: "aceito na The Astrophysical Journal Letters". Ficou: "publicado na The Astrophysical Journal Letters". Motivo: coerência com a matéria; o DOI da revista (10.3847/2041-8213/ae5f8b) está registrado no doi.org desde 5 de maio de 2026 (ficha de apuração).
25. editorial.json, fonte "página da missão no site da ESA". Acrescentado ao papel: "dados do satélite (lançamento, órbita, 1,5 metro, 280 quilos, 1,2 gigabit de dados por dia)". Motivo: esses números da matéria vêm dessa página.
26. editorial.json: estimativa_palavras de 5.495 para 5.614 (número do validador).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; quando indicado, conferido em página baixada ou em busca):

- O Hubble é parceria da NASA com a ESA e tem espelho de 2,4 m; o espelho do Webb tem 6,5 m (dossiê, busca em páginas da NASA). O Webb é missão NASA/ESA/CSA e "the largest, most powerful and most complex telescope ever launched into space" (página do Webb na NASA).
- O STScI, em Baltimore, faz a operação científica do Hubble e do Webb (créditos "STScI" na página da NASA; arquivo MAST do STScI citado por Barat et al., p. 3).
- O Webb observa de cerca de 0,6 a 28,5 micrômetros (página da NASA, conferida em busca); dos dois grandes, só o Hubble faz espectroscopia no ultravioleta.
- TESS, satélite da NASA lançado em 2018 (18 de abril de 2018; dossiê, busca na NASA).
- Netuno tem cerca de 3,9 raios terrestres; mini-Netunos ficam entre cerca de 2 e 4 raios terrestres; uma estrela de 4.360 K é uma anã K (Huang et al. 2020, conferido em busca pelo dossiê).
- Física do trânsito (profundidade proporcional à razão das áreas), do espectro de transmissão, da inclinação causada por névoas, do efeito de manchas e fáculas não ocultadas, da escala de magnitudes, do sigma (3σ ≈ 0,27%; 5σ < 1 em 1 milhão), da linha do gelo, do L2 e da Anomalia do Atlântico Sul.
- Peso molecular médio de cerca de 2,3 para hidrogênio e hélio em proporção solar e de 18 para vapor d'água.
- Titã é a maior lua de Saturno; a órbita crepúsculo-alvorada acompanha a linha entre o dia e a noite da Terra.
- Horário: a Europa Central está em UTC+1 em dezembro; Brasília, em UTC−3, sem horário de verão.

Confiança média:

- Programas GO do Hubble e do Webb abertos a toda a comunidade por concurso (conhecimento geral sobre os dois observatórios; não está nos arquivos baixados).
- Pizza média de 30 cm (busca em sites brasileiros; não há padrão oficial).
- "Uma hora de Webb ou de Hubble custa caro e é disputada" (parágrafo 43): avaliação qualitativa, apresentada como leitura da reportagem.

## 4. Pendências para o editor humano

1. O texto original da ESA não foi baixado (esahubble.org recusado pelo proxy; a página correspondente no esawebb.org responde "Page not found"). A data, o código e a licença do anúncio original não foram confirmados; a matéria cita só a republicação de 18 de dezembro.
2. O Astrobiology.com publicou em 4 de novembro de 2026 um post sobre a mesma via rápida (só título e endereço vistos em busca; não aberto). Não se sabe se o texto de dezembro repete aquele; a matéria já evita dizer que a via foi criada em dezembro.
3. Cargo de Chris Evans não confirmado; a matéria não o atribui.
4. Barat et al.: conferido o PDF do arXiv v1, que ainda diz "Submitted to ApJL". Volume e número na revista não confirmados (IOPscience com verificação antirrobô). A versão publicada pode ter números diferentes.
5. Fig01: quem fez a versão adaptada (com CHEOPS e TESS separados, ao contrário do arXiv v1) não foi confirmado. A licença CC BY 4.0 é a da versão do arXiv.
6. Fig03: ESA Standard Licence, que permite uso editorial e informativo com crédito e exclui uso comercial. Confirmar se a newsletter se enquadra como uso editorial.
7. Valores lidos em gráfico: duração do trânsito de cerca de duas horas (parágrafo 24 e legenda da fig02); posição dos pontos do CHEOPS (cerca de 0,63 µm) e do TESS (cerca de 0,77 µm) usada nesta checagem. São leituras aproximadas da reportagem.
8. Inconsistências da fonte, registradas e não resolvidas: (a) o anúncio dispensa a justificativa científica; o documento pede uma descrição de meia página avaliada pelo cientista de projeto; (b) o anúncio fala em programas "ativos"; o documento, em programas aprovados com execução na segunda extensão (2027 a 2029), embora a janela da chamada comece em 1º de outubro de 2026; (c) o documento diz "PI ou co-I" na seção 4.4 e só "co-I" na 5.2.2, onde chama os programas do Hubble e do Webb de "Guest Observer"; (d) a tabela do portal Cosmos rotula a linha da segunda extensão como "Extended Mission 2 (EM1)"; (e) o orçamento de 2.500 órbitas equivale a cerca de 47% das órbitas de um ano, acima dos 30% nominais, o que o documento explica como margem de agendamento; (f) diâmetro do telescópio de 30 cm efetivos (ESA) contra 33,5 cm (Benz et al.); (g) campo de visão divergente entre o documento e a página da missão (não citado); (h) Barat et al. dão "∼7%" na introdução e "∼7–8%" nas conclusões.
9. Inferências da redação, apresentadas como tal: a coincidência das datas (sete anos do lançamento); "a coincidência foi combinada em terra" (parágrafo 1; o programa CH_PR149003 é de observações simultâneas com o JWST, mas o planejamento não está documentado); a explicação orbital da dificuldade de coordenação (parágrafo 34); o raciocínio do parágrafo 43; "quase dois anos antes da chamada contínua" (parágrafo 16).
10. Versões conferidas que podem mudar: página da chamada atualizada em 20 de novembro de 2026 (lista de alvos reservados e prazos); documento de regras v1.0 de 8 de julho de 2026; calendário da tabela 1, que o próprio documento chama de "indicative".
11. Endereços que não abriram: esahubble.org (recusado pelo proxy), aas.org (não liberado), IOPscience (verificação antirrobô); o astrobiology.com não foi aberto nesta produção, por regra.
12. Contexto externo que entrou na revisão de texto, depois da checagem, sem página baixada que o confirme (conhecimento geral, confiança alta; ver seção 7): TOI como "objeto de interesse" apontado pelo TESS; definição de temperatura de equilíbrio; voláteis; L2 "além do nosso planeta, na direção da sua face noturna"; arXiv como repositório público de artigos; CCD como sensor eletrônico de imagem; a "glória" comparada ao halo que cerca a sombra de um avião nas nuvens; o Gaia como "satélite da ESA que mapeou a Via Láctea" (a revisão escreveu "mapeia"; a auditoria passou para o passado, porque o Gaia encerrou as observações científicas em janeiro de 2025 e foi desligado em março de 2025).

## 5. Contas refeitas

- Profundidade do trânsito de TOI-1130 b: raio da Terra / raio do Sol = 6.371 km / 695.700 km = 0,009158; 3,66 × 0,009158 = 0,03352; 0,03352 / 0,697 = 0,04809; 0,04809² = 0,002313, ou cerca de 2.300 ppm, ou 0,23%. Bate com o eixo da fig01 (2.250 a 2.450 ppm). Correto.
- Lâmpada de 100 W: 20 ppm × 100 W = 0,002 W ("dois milésimos de watt"); 2.300 ppm × 100 W = 0,23 W. Correto.
- Órbitas em horas, com 98,725 minutos por órbita (Benz et al.): 25 × 98,725 = 2.468 min = 41,1 h ("cerca de 41 horas"); 50 × 98,725 = 4.936 min = 82,3 h ("cerca de 82 horas"); 5 × 98,725 = 494 min = 8,2 h; 120 × 98,725 = 11.847 min = 197,5 h = 8,2 dias; 250 × 98,725 = 24.681 min = 411,4 h = 17,1 dias. Corretas.
- Reserva da via rápida: 125 + 125 = 250 órbitas; 250 / 2.500 = 10%; 250 / 25 = 10 propostas com o teto; 5 visitas × 5 órbitas = 25. Corretas.
- Orçamento anual contra o ano: 365,25 × 1.440 / 98,725 = 5.327 órbitas por ano; 2.500 / 5.327 = 47% (pendência 8e; não está na matéria).
- Metalicidade: 10^1,8 = 63,1, "cerca de 60 vezes a do Sol". Correto.
- Perda de massa: 10¹¹ g/s = 10⁸ kg/s = 10⁵ t/s = 100 mil toneladas por segundo. Correto.
- Prazo: 23h59 no horário da Europa Central (UTC+1 em dezembro) = 22h59 UTC = 19h59 em Brasília (UTC−3). Correto.
- Calendário: proposta de dezembro de 2026 (mês M) → resposta na última semana de janeiro de 2027 (M+1) → observações a partir de março (M+3) ou abril (M+4). Correto.
- Datas: Hubble, de 24/4/1990 a 18/12/2026 = 36 anos, 7 meses e 24 dias (corrigido, item 5); Webb, de 18/12/2026 a 25/12/2026 = 7 dias para os cinco anos; CHEOPS, de 18/12/2019 a 18/12/2026 = 7 anos exatos; observação simultânea de 24/8/2024 até a carta (8/6/2026) e o documento (8/7/2026) = 1 ano e 10 a 11 meses ("quase dois anos"). Corretas.
- Netuno: 24.622 km / 6.371 km = 3,86, "3,9 raios terrestres". Correto.
- Sigma: 3σ bicaudal = 0,27% ("cerca de 0,3%"); 5σ bicaudal = 5,7 × 10⁻⁷, cerca de 1 em 1,7 milhão ("menos de uma em um milhão"). Corretos.
- Autores de Barat et al.: 25 nomes no PDF = Barat e outros 24. Correto.
- Pizza: espelho de 30 cm; pizza média de 30 cm, grande de 35 cm (corrigido, item 2).

## 6. Figuras

- fig01 (versão adaptada do espectro de transmissão de Barat et al., imagem de destaque do post): conferida contra a imagem e a legenda original. Pontos vermelhos do NIRISS SOSS, laranja do NIRSpec G395H, ponto azul do CHEOPS e preto do TESS à esquerda, linha preta do melhor modelo, curvas tracejadas "No water", "No methane", "No CO2" e "No SO2", faixas de H2O, CH4, SO2 e CO2 e painel de resíduos: a legenda está correta. Corrigida a citação do número da figura do artigo e acrescentado o painel de resíduos. Crédito conforme a ficha. Marcador depois do parágrafo 17 (citação sobre a inclinação óptica consistente com o TESS e o CHEOPS e as moléculas) e antes do parágrafo 18, que descreve o gráfico: posição correta.
- fig02 (curvas de luz de Barat et al.): seis painéis conferidos (NIRISS ordens 1 e 2 e NIRSpec NRS1 e NRS2 à esquerda e no centro; TESS e CHEOPS dobrados em fase à direita; modelo em vermelho, médias de 10 minutos em azul, resíduos embaixo). Corrigidos a ressalva da leitura do gráfico, a citação do número da figura e a atribuição das cores, que valem para todos os painéis. Marcador depois do parágrafo 23 (ajuste conjunto das curvas) e antes do parágrafo 24, que descreve os painéis: posição correta.
- fig03 (impressão artística da ESA/ATG medialab, 2019): a imagem mostra o satélite à esquerda e uma estrela alaranjada com um planeta em trânsito e outros dois planetas. A legenda diz que é ilustração, não foto, e que o CHEOPS fica em órbita da Terra, como a legenda original da ESA; data (5 de fevereiro de 2019), crédito e licença conferidos na página da ESA. Sem correção. Marcador depois do parágrafo 36 (que fala da ilustração e da órbita) e antes do parágrafo 37 (instrumento): posição correta.

## 7. Rodadas finais

Auditoria final feita em 22 de dezembro de 2026, depois da revisão de texto, contra as mesmas fontes da checagem.

### Numeração e contagens das seções anteriores

Os números de parágrafo e as contagens das seções 1 a 6 (44 parágrafos, 5.614 palavras) são os da versão conferida na checagem. A revisão de texto dividiu parágrafos e a reportagem passou a 47. Correspondência: os parágrafos 1 a 23 mantêm o número (a última frase do antigo 16, sobre o programa PIPE, virou o novo parágrafo 24); os antigos 24 a 29 são hoje 25 a 30; os antigos 30 e 31 viraram 31 a 33; os antigos 32 a 38 são 34 a 40; o antigo 39 virou 41 e 42; os antigos 40 a 44 são 43 a 47. Assim, as correções 2 e 3 (antigo 44) estão hoje no parágrafo 47, a 9 (antigo 39) no 41, a 10 (antigo 42) no 45, a 17 (antigo 34) no 36 e a 20 (antigo 30) no 32. Os marcadores de figura ficaram junto dos mesmos trechos: fig01 entre os parágrafos 17 e 18, fig02 entre os novos 24 e 25 e fig03 entre os novos 38 e 39.

### O que a revisão de texto mudou e a conferência dessas frases

A comparação, frase a frase, da versão checada com a revisada achou cerca de 70 trechos alterados: troca de palavras ("cerca de" por "uns", "perto de", "algo como"; "teto" por "limite"), divisão de frases longas, mudança de ordem (a frase do PIPE e a da descrição de meia página), explicações novas de termos (registros do brilho, TOI, temperatura de equilíbrio, voláteis, arXiv, CCD, magnitudes, AO, dobrar a curva em fase) e algumas comparações novas (cabeceira de ponte, fotógrafo que mede a luz da lâmpada, glória e sombra de avião). Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra a fonte. Conferem: 98,725 minutos por órbita e "pouco mais de 41" e "de 82 horas" (41,1 e 82,3 horas); 8,2 dias e "perto de 8,2 horas" (8,23 horas); "quatro dias depois" (20 e 24 de agosto de 2024); turno de dez avaliadores e nota numa escala fixa ("Each shift of 10 reviewers", "absolute thresholds"; documento de regras, p. 18–19); o PIPE usado no lugar da redução padrão ("instead of the Data Reduction Pipeline"; Barat et al., p. 3; a nova redação é mais fiel que a anterior, "usar ainda"); variação dos horários de trânsito acima de duas horas e de cerca de cinco horas de pico a pico (Barat et al., p. 2); tolinas do tipo de Titã, fuligem e névoas de fósforo descartadas a mais de 5 sigmas (Barat et al., seção 6); a atmosfera e a "filtragem de seixos" que, juntas, favorecem a formação além da linha do gelo ("along with", resumo); sigilo dos dados de um ano, sem passar de um ano e meio desde a primeira visita (documento de regras, seção 10); "na medida do possível" para "on a best-efforts basis" (seção 4.11); dez Estados-membros; LHS 1903 e a glória de WASP-76b, a 637 anos-luz, como na página da missão da ESA. O contexto externo novo está na pendência 12 (seção 4).

Quatro frases tinham mudado de sentido e foram corrigidas na reportagem:

1. Parágrafo 26. A revisão trocou "ajuda a fixar esses dados" por "fixa esses dados", afirmação mais forte que a do anúncio, em que o CHEOPS ajuda a restringir ("constraining") a geometria do trânsito. Ficou: "ajuda a fixar esses dados".
2. Parágrafo 21. A revisão trocou "a população de mini-Netunos" por "a população desses planetas", que, logo depois da frase sobre o grupo pequeno de mini-Netunos de peso molecular alto, passava a se referir só a esse grupo. O resumo de Barat et al. fala da população de mini-Netunos em geral ("the mini-Neptune population may not [have] a homogeneous formation history"; p. 2). Ficou: "a população de mini-Netunos".
3. Parágrafo 39. A revisão acrescentou "Gaia, satélite da ESA que mapeia a Via Láctea"; o Gaia encerrou as observações científicas em janeiro de 2025 e foi desligado em março de 2025. Ficou: "que mapeou a Via Láctea" (contexto externo, pendência 12).
4. Parágrafo 35. A revisão trocou "as duas regras convivem no mesmo texto" por "nas mesmas páginas"; a via rápida está nas seções 4.1, 4.4, 5.2.2 e 8 do documento de regras, e a regra geral sobre observações coordenadas, na 4.11, em páginas diferentes. Ficou: "convivem no mesmo documento".

As legendas revisadas da fig01 e da fig02 (ponto do CHEOPS em luz visível; linhas tracejadas coloridas; painel de resíduos em frase própria; brilho "medido em relação ao nível normal") foram conferidas contra as imagens e as legendas originais: sem mudança de sentido.

### Auditoria da postagem curta e do kit

Conferidos contra a reportagem e as fontes todos os números, nomes, datas e citações de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, briefing): espelhos de 6,5 m, 2,4 m e cerca de 30 cm; lançamento em 18 de dezembro de 2019 e órbita a 700 km; 20 ppm em seis horas e dois milésimos de watt; 98,725 minutos e umas 41 horas; 25, 50 e 120 órbitas; até 10% do tempo, 2.500 órbitas por ano e duas reservas de 125; checagem em até dois dias úteis; execução entre 2027 e 2029; 1,5 milhão de quilômetros; prazo de 31 de dezembro de 2026, às 19h59 de Brasília; Barat e outros 24 pesquisadores, MIT, The Astrophysical Journal Letters; água, dióxido de carbono e dióxido de enxofre; dados do CHEOPS do tempo garantido. As duas citações do anúncio (§1 e §4) são traduções fiéis, com aspas curvas; não há aspa nem apóstrofo reto na postagem. O estágio está certo (anúncio institucional, sem linha da revista; Barat et al. publicado na revista). O "Saiba mais" é a url_principal de fonte.json. A palavra-chave "satélite CHEOPS" e as quatro secundárias aparecem na postagem. O briefing aponta as posições reais das imagens (antes dos parágrafos 1, 9 e 16), e as cenas são plausíveis, sem pessoas nem cópia de foto real.

Corrigido na postagem:

- Lide. Estava: "Pesquisadores com programas em andamento nos telescópios espaciais Hubble e Webb". Ficou: "Pesquisadores com programas selecionados por concurso e em andamento nos telescópios espaciais Hubble e Webb". Motivo: a via rápida vale só para o PI e os co-Is de programas de observador geral, escolhidos por concurso; "programas em andamento" abrangia outros tipos de tempo (post, p. 1, §2 do anúncio).
- Parágrafo 3. Estava: "regras da chamada contínua do CHEOPS". Ficou: "regras da chamada contínua de propostas do CHEOPS". Motivo: termo explicado na primeira menção.
- Parágrafo 4. Estava: "Para a ESA, ele “ajudou a revolucionar [...]”, diz o anúncio". Ficou: "Segundo a ESA, ele “ajudou a revolucionar [...]”". Motivo: atribuição repetida; a avaliação continua atribuída à ESA, e o corpo ficou dentro da faixa de 790 a 830 palavras.
- Parágrafo 14. Estava: "examinada pelo cientista responsável pela missão". Ficou: "examinada pelo cientista responsável pela missão na ESA". Motivo: quem examina é o cientista de projeto da ESA, e não o consórcio que opera o satélite, liderado pela Universidade de Berna (documento de regras, seções 5.2.2 e 8).

Corrigido no kit: meta_texto, parágrafo 2. Estava: "o mini-Netuno TOI-1130 b, onde foram detectados vapor d’água, CO₂ e SO₂". Ficou: "o mini-Netuno TOI-1130 b, em cuja atmosfera foram detectados vapor d’água, dióxido de carbono e dióxido de enxofre". Motivo: fórmulas químicas sem explicação para o público leigo, e "onde" para um planeta.

Mantido de propósito: as aspas simples retas de 'atalho' no título SEO, que o formato do kit pede para a analogia do título, por serem aceitas pelo blog. A chamada de redes de editorial.json mantém "CO₂ e SO₂", forma comum em redes sociais.

Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; estimativa_palavras regravada de 5.867 para 5.869 e seo.contagem_palavras de 825 para 830 (contagem_paragrafos segue 18), iguais aos números do validador; veiculo_curto ("ESA · anúncio") e licenca_curta publicáveis em fonte.json; créditos das três figuras com autor, ano, veículo ou estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina, endereço de e-mail ou anotação de trabalho nos arquivos da pasta da matéria (busca no texto e conferência de fechamento da edição).

### O que mudou por último

As quatro correções da reportagem, as quatro da postagem e a do kit, feitas nesta auditoria, foram conferidas contra as fontes na própria auditoria e não passaram por outra leitura. Depois delas, só foram regravadas as contagens e acrescentados a pendência 12 e esta seção.

Estado final: reportagem com 5.869 palavras, 47 parágrafos e 3 figuras; postagem curta com corpo de 830 palavras em 18 parágrafos e 838 palavras contando tudo (corpo, intertítulo de 5 palavras e "Saiba mais" de 3; sem linha da revista); validar.py tudo --sem-artigo: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, 0 erro e 0 aviso em cada um.

Revisão final da edição (22 de dezembro de 2026), achados confirmados aplicados, cada problema uma vez. (1) post-blog.md, lide: "programas selecionados por concurso e em andamento nos" → "programas ativos, selecionados por concurso, nos". Motivo: o lide, de uma frase só, tinha 52 palavras, acima do limite de 50 por frase; "ativos" é o termo do anúncio ("active Hubble and Webb General Observer programmes", post, §2 do anúncio), e a frase ficou com 50 palavras, com "satélite CHEOPS" e "tempo de observação". As outras correções propostas para o mesmo lide (cortar "do satélite" ou trocar por "o tempo do satélite", que tiraria a secundária "tempo de observação") ficaram de fora, porque a escolhida usa a palavra da fonte e não perde informação. (2) kit.json, meta_texto, parágrafo 1: "umas 41 horas, sem passar pelo comitê" → "umas 41 horas, pelas contas da reportagem, sem passar pelo comitê". Motivo: a conversão é conta da reportagem (25 × 98,725 minutos; Benz et al., arXiv:2009.11633, seção 3.3, p. 10 do PDF), e o anúncio e o documento de regras só falam em órbitas; o parágrafo foi de 37 para 41 palavras. (3) figuras.json, fig01, legenda_pt e alt: "SO2 e CO2" → "SO₂ e CO₂". Motivo: fórmulas em Unicode (formatos.md, seção 6), como na reportagem (parágrafo 17) e na chamada de redes; as moléculas são as da Figure 2 de Barat et al. (p. 10 do PDF), e a legenda_original, em inglês, ficou como estava. O alt também mudou, porque os textos alternativos do site com fórmula química já usam índices em Unicode (edição de 12 de dezembro, matéria do Bennu). (4) materia.md, parágrafo 14: "Mini-Netunos, planetas com algo entre 2 e 4 raios terrestres" → "Mini-Netunos, também chamados de subnetunos, planetas com algo entre 2 e 4 raios terrestres". Motivo: mesmos nomes entre as matérias da edição (SKILL, regra "Entre matérias"); a matéria 03, para onde o parágrafo 21 manda o leitor por causa de GJ 3470 b, usa "subnetuno", e a 10 faz a mesma ponte. Contagens regravadas com os números do validador: estimativa_palavras de 5.869 para 5.873 e seo.contagem_palavras de 830 para 828 (contagem_paragrafos segue 18). Nenhum achado confirmado ficou sem aplicar.

Estado final: reportagem com 5.873 palavras, 47 parágrafos e 3 figuras; postagem curta com corpo de 828 palavras em 18 parágrafos e 836 palavras contando tudo (corpo, intertítulo de 5 palavras e "Saiba mais" de 3; sem linha da revista); validar.py tudo --sem-artigo: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, 0 erro e 0 aviso em cada um.
