# VERIFICAÇÃO — matéria 06 (balanço científico da missão TESS) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF completo do preprint arXiv:2612.19254v1 (27 páginas, cabeçalho "Draft version December 15, 2026"), a página do artigo no arXiv (data de envio, campo Comments e licença) e as 12 imagens extraídas do PDF; "p. N" é a página do PDF, que coincide com o número impresso no alto de cada página (a p. 1 não traz número).

## 1. Quanto foi conferido

- materia.md: cerca de 430 afirmações conferidas (perto de 350 números, unidades e datas; 18 citações diretas; nomes de objetos, instrumentos, instituições e autores; relações de causa e efeito e atribuições).
- figuras.json: 12 legendas e 12 créditos, cerca de 80 afirmações, comparadas com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 40 afirmações (título, linha fina, chamada, autoria, afiliações, estágio, DOI, licença, número de páginas e de figuras).
- Saldo: 10 erros e imprecisões corrigidos (8 no texto, 2 nas legendas), 10 suavizações, 11 acréscimos de completude, 1 dado de contexto externo acrescentado, 2 ajustes de metadados e posição (um marcador de figura movido; contagem de palavras regravada).
- Validadores, depois das correções: materia APROVADO (7.164 palavras, 50 parágrafos, 12 figuras, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 17. Estava: "fotometria de alta resolução no tempo localiza a fonte do sinal". Ficou: "séries de fotometria com resolução angular maior localizam a fonte do sinal". Motivo: a fonte fala em "time-series photometry with higher angular resolution"; a resolução é espacial, não temporal (p. 6).
2. Parágrafo 19. Estava: "405 dos 532 planetas menores que Netuno conhecidos a até 100 parsecs". Ficou: "405 dos 532 planetas em trânsito menores que Netuno conhecidos a até 100 parsecs". Motivo: a contagem é só de planetas em trânsito ("known transiting planets smaller than Neptune within 100 pc"); sem o qualificador, o leitor incluiria os achados por velocidade radial (legenda da Fig. 5, p. 8).
3. Parágrafo 41. Estava: "o clarão bate perto de 37 mil contagens, mais de dez vezes o pico seguinte". Ficou: "o clarão bate numa taxa de contagem de uns 37 mil, mais de dez vezes o pico seguinte", com "leitura aproximada da reportagem". Motivo: o eixo vertical é "TESS Count Rate", taxa de contagem, não número de contagens; o valor é leitura do gráfico, não do texto (Fig. 10, p. 18).
4. Parágrafo 41. Estava: "teve fluxo crescendo com o quadrado do tempo, (t − t₀)², aproximadamente". Ficou: "teve, nas duas primeiras semanas de subida, fluxo crescendo com o quadrado do tempo desde o início estimado, (t − t₀)², aproximadamente". Motivo: a fonte restringe a lei às duas primeiras semanas e define t₀ como o início inferido da erupção (p. 17).
5. Parágrafo 30. Estava: "modelos dinâmicos preveem o fim desse alinhamento em cerca de 200 anos". Ficou: "modelos dinâmicos preveem que a precessão das órbitas acabe com esse alinhamento dentro de uns 200 anos". Motivo: a fonte diz "to end within approximately 200 years" (em até uns 200 anos, não daqui a 200) e dá a causa, a precessão orbital (p. 11).
6. Parágrafo 9. Estava: "De 2010 a 2018 o total chega a 2.964". Ficou: "De 2010 a 2018 são 2.964". Motivo: cada mapa mostra os planetas confirmados naquele intervalo, não o total acumulado (legenda da Fig. 1, p. 3).
7. Parágrafo 32 (antes, última frase do parágrafo sobre populações). Estava: "Revisitas a planetas antigos refinam as previsões de trânsito". Ficou: "Revisitar planetas já conhecidos alonga a linha de base e afina as efemérides". Motivo: a fonte fala de planetas descobertos por levantamentos anteriores ("planets discovered by earlier surveys"), não de planetas velhos (p. 12).
8. Parágrafo 15. Estava: "a Segunda [...] passou a transmitir dados também no apogeu, pela Rede de Espaço Profundo da NASA". Ficou: "passou a enviar dados à Terra também perto do apogeu, não só do perigeu, pela Rede de Espaço Profundo da NASA". Motivo: a comunicação de rotina sempre passou pela Rede de Espaço Profundo; a novidade da Segunda Missão Estendida foi descer dados também perto do apogeu, além do perigeu (p. 5).
9. Legenda de fig08. Estava: "a escala vai do azul-escuro, perto de 0,8 massa solar, ao vermelho, acima de 2". Ficou: "a escala de cores vai do azul-escuro, abaixo de 0,8 massa solar, ao vermelho-escuro, acima de 2". Motivo: a barra de cores começa antes da marca de 0,8 e termina além da de 2,0 (imagem da Fig. 8, p. 15).
10. Legenda de fig09. Estava: "pretos a mediana de seis horas". Ficou: "pretos a mediana móvel de seis horas". Motivo: a legenda interna do gráfico diz "Rolling 6 Hour Median" (imagem da Fig. 9, p. 18).

### Suavização

11. Parágrafo 2. Estava: "organiza resultados de centenas de estudos de outros grupos". Ficou: "organiza resultados de centenas de estudos, muitos deles de outros grupos". Motivo: a lista de referências (pp. 22–27, mais de 220 trabalhos) inclui muitos estudos dos próprios autores e da equipe.
12. Parágrafo 5. Estava: "quase todos Júpiteres quentes". Ficou: "com forte viés para os Júpiteres quentes". Motivo: a fonte diz "strongly biased toward detecting hot Jupiters", sem proporção (p. 2).
13. Parágrafo 5. Estava: "Os alarmes falsos eram comuns, sobretudo binárias eclipsantes". Ficou: "Os alarmes falsos eram comuns, causados, por exemplo, por binárias eclipsantes". Motivo: a fonte dá as binárias misturadas como exemplo ("such as"), não como causa principal (p. 2).
14. Parágrafo 6. Estava: "ninguém sabia então com que frequência". Ficou: "mal se sabia então com que frequência". Motivo: "largely unconstrained" (p. 2).
15. Parágrafo 32. Estava: "reforçaram o decaimento orbital de WASP-12 b, cujo período encolhe 30 milissegundos por ano". Ficou: "reforçaram os indícios de decaimento orbital de WASP-12 b, cujo período encolhe cerca de 30 milissegundos por ano". Motivo: "strengthened the evidence for orbital decay"; "about 30 ms yr⁻¹" (p. 12).
16. Parágrafo 49. Estava: "A limitação mais citada é a permanência curta, de 27 dias por setor". Ficou: "Uma limitação do padrão de varredura é a permanência curta, tipicamente de 27 dias por setor". Motivo: a fonte não diz que é a limitação mais citada; diz "A limitation of the nominal TESS sky-scanning pattern [...] typically 27 days per sector" (p. 20).
17. Parágrafo 14. Estava: "A inclinação de 40 graus". Ficou: "A inclinação de cerca de 40 graus". Motivo: "inclined by about 40°" (p. 4–5).
18. Parágrafo 38. Estava: "superam os previstos em 5% a 15%". Ficou: "superam os previstos em cerca de 5% a 15%". Motivo: "by roughly 5–15%" (p. 16).
19. Parágrafo 44. Estava: "com período de 23 minutos". Ficou: "com período fotométrico de cerca de 23 minutos". Motivo: "prominent photometric period of approximately 23 minutes" (p. 19).
20. Parágrafo 46. Estava: "ganhou meia magnitude". Ficou: "ganhou cerca de meia magnitude". Motivo: "approximately 0.5 mag" (p. 20).

### Completude

21. Parágrafo 14. Acrescentado que o satélite "dispensa manobras rotineiras para manter a órbita" ("no routine stationkeeping is needed", p. 5).
22. Parágrafo 16. Acrescentadas as ferramentas Lightkurve e TESScut e as coleções da comunidade eleanor, CDIPS e TGLC (p. 6).
23. Parágrafo 24. Acrescentado o motivo da zona habitável otimista: indícios de que Vênus e Marte já tiveram água líquida na superfície (nota 4, p. 10).
24. Parágrafo 28 (antigo parágrafo dividido em dois). Acrescentados os dois planetas em trânsito de HIP 67522, a idade aproximada ("uns 17 milhões") e o possível efeito da interação magnética na evolução da atmosfera (pp. 10–11).
25. Parágrafo 29 (novo, da divisão). Acrescentados V1298 Tau (densidades muito baixas, com evidência contrária), a hipótese de que esses planetas sejam precursores dos sub-Netunos de órbita curta e Kepler-1627 A b (38 milhões de anos, aglomerado Delta Lyrae) (p. 11); "favorecem" passou a "uma análise posterior [...] favoreceu" (p. 11).
26. Parágrafo 31. Acrescentado o estudo do K2 com excesso de Netunos de período curto nas Híades e no Presépio (600 a 800 milhões de anos) e a conclusão de que os raios evoluem ao longo de centenas de milhões de anos (p. 11).
27. Parágrafo 32 (novo). Tempos de trânsito: efemérides para o Webb, variações de tempo de trânsito sem velocidade radial, TOI-216 (Netuno morno e Júpiter morno perto da ressonância 2:1), WASP-12 b, HAT-P-7 b (companheira a umas 30 UA, possível origem da órbita retrógrada) e KELT-20 (anã marrom distante) (pp. 11–12).
28. Parágrafo 42 (novo). AT2019pim (pico em umas duas horas, explosão relativística sem raios gama detectados, duas explicações), ASASSN-14ko (galáxia ESO 253-G003, surtos a cada uns 114 dias, possível ruptura parcial) e AT2022dbl (dois surtos ligados ao periastro) (p. 17).
29. Parágrafo 43 (antigo parágrafo dividido em dois). Acrescentadas a ressalva sobre periodicidade real nos blazares e a busca que apontou 29 candidatos a núcleo ativo, alguns em galáxias de pouca massa (pp. 18–19).
30. Parágrafo 44 (novo, da divisão). Acrescentados o interesse dos AM CVn (precursores de explosões termonucleares, fontes de ondas gravitacionais de baixa frequência) e a cadência de 30 minutos em AT2019wey, observada desde antes do aumento de brilho (p. 19).
31. Parágrafo 48. Acrescentado o ganho das medidas de 20 segundos: asterossismologia de estrelas como o Sol e estrutura fina das erupções (p. 20).

### Contexto externo acrescentado

32. Parágrafo 30. Acrescentada a excentricidade do cometa Halley, 0,97, para a comparação com os 0,94 de TIC 241249530 b. Dado consolidado (0,967).

### Metadados

33. Marcador [[FIGURA:fig10]]: com a inserção do parágrafo 42, o marcador ficaria depois do texto sobre AT2019pim; foi movido para logo depois do parágrafo 41, que trata da GRB 230307A.
34. editorial.json: estimativa_palavras passou de 6569 para 7164, número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, conferido por cálculo quando é conta; nenhum caso exigiu busca na web):
- Profundidade de trânsito de Júpiter (cerca de 1%) e da Terra (84 partes por milhão) diante do Sol; a comparação com 12 mil lâmpadas (parágrafo 4; contas na seção 5).
- Oscilação do Sol de uns 12,5 m/s por Júpiter e uns 9 cm/s (0,3 km/h) pela Terra (parágrafo 4).
- OGLE como projeto polonês; HETE-2 como missão de explosões de raios gama; CoRoT como satélite franco-europeu; Gaia e Ariel como missões da ESA (parágrafos 5, 7, 8, 35, 49).
- Ponto L2 a 1,5 milhão de km; distância média da Lua (384 mil km) e período sideral lunar de 27,3 dias (parágrafo 13).
- Lançamento do Webb no Natal de 2021 (parágrafo 19).
- Densidades da Terra (5,5 g/cm³) e de Netuno (1,6 g/cm³); raio de Netuno de uns 3,9 raios terrestres ("pouco mais que" 4) (parágrafos 18 e 21).
- Anãs M como as estrelas mais comuns da Galáxia; definição de zona habitável; idade do Sol, 4,6 bilhões de anos (parágrafos 23, 24, 27).
- Grande Nuvem de Magalhães como galáxia satélite, no céu austral (parágrafo 1 e legenda de fig03).
- Diâmetro aparente da Lua cheia, uns 1.860 segundos de arco; limite do olho nu perto da magnitude 6; escala de magnitudes (parágrafos 12 e 16).
- Órbita de Urano a uns 19 a 20 UA do Sol (parágrafo 46).
- Explicações didáticas: espectroscopia de transmissão, limite e lobo de Roche, linha Lyman-alfa do hidrogênio, índice [Fe/H] logarítmico, ondas de gravidade internas, quilonova como brilho de matéria ejetada na fusão de estrelas compactas, fator de Lorentz, asterossismologia comparada a instrumentos musicais.
- Excentricidade do cometa Halley, 0,967.

Confiança média:
- "Abertura de uma luneta de amador" para a pupila de 10,5 cm (comparação qualitativa, parágrafo 11).
- Analogias da reportagem (vigia e câmeras de segurança, balanço empurrado, lâmpadas no estádio): imagens didáticas, sem valor de dado.

## 4. Pendências para o editor humano

1. Valor lido em gráfico: a taxa de contagem de uns 37 mil do clarão da GRB 230307A e a razão "mais de dez vezes o pico seguinte" saem da leitura da Fig. 10 (p. 18), não do texto do artigo; estão marcadas como leitura aproximada da reportagem.
2. Inconsistência da fonte: o texto diz "mais de 150 mil" gigantes vermelhas oscilantes (p. 13) e a legenda da Fig. 8, "mais de 158 mil" (p. 15), ambos de Hon et al. (2021). A matéria usa os dois e diz de onde vem o segundo.
3. Estágio de publicação: preprint enviado ao arXiv em 11 de dezembro de 2026 e submetido a uma edição temática da PASP, sem revisão por pares; o cabeçalho do PDF traz "Draft version December 15, 2026", posterior ao envio. Números (8.175 TOIs, 1.028 confirmados, 164 planetas, cobertura de 98%) podem mudar na versão aceita.
4. Datas que só a fonte sustenta e que esta checagem não pôde confirmar por fora: Roman "lançado em agosto de 2026", LSST "iniciado em 2026", PLATO "previsto para 2027", fim da Terceira Missão Estendida em setembro de 2028 (Tabela 1) e a descoberta de 2026 ED₁₃₈ em outubro de 2026 (pp. 6, 20, 21). Só o PLATO leva "segundo o artigo" no texto.
5. Licença e direitos das figuras: o artigo está sob CC BY 4.0 no arXiv, mas as Figs. 1 e 4 são adaptadas (Winn 2024; Barclay et al. 2018) e as Figs. 8 e 11 são reproduzidas de outros trabalhos (Hon et al. 2021; Pál et al. 2020); os créditos citam a origem, mas convém conferir se a reprodução vale para terceiros. As Figs. 2 (ilustração da nave) e 3 (primeira luz) não declaram origem; a imagem de primeira luz foi divulgada em 2018 pela NASA e pelo MIT (contexto, não está no PDF). As Figs. 9, 10 e 12 apoiam-se em trabalhos citados (Holoien et al. 2019; Vallely et al. 2021; Fausnaugh et al. 2023b; Farnham et al. 2019); o crédito da fig10 não menciona Fausnaugh et al. (2023b), que o texto do artigo associa à figura.
6. Inferências da redação: "um em cada oito candidatos já virou planeta" (1.028 de 8.175); "mais de três vezes os 50 exigidos" compara os 164 planetas com precisão de 20% (critério da Fig. 5) com o requisito de Nível 1, que não fixava precisão; o título chama de "candidatos a planeta" as 8.175 entradas do catálogo de TOIs, como faz o resumo do artigo ("≈8,000 planet candidates, including ≈1,000 confirmed").
7. Função de George Ricker: o PDF não diz que ele é o pesquisador principal da missão, e a matéria não afirma isso; só o apresenta como primeiro autor, do MIT.
8. Endereços que não abriram: nesta etapa não houve acesso à rede; a apuração registrou que o site tess.mit.edu foi recusado pelo proxy e o Astrobiology.com não foi aberto nesta produção (o post foi lido em cópia já baixada).
9. Versão conferida: arXiv:2612.19254v1, PDF de 27 páginas e 12 figuras, licença CC BY 4.0 conferida na página do arXiv.
10. Legenda de fig09: a identificação das quatro supernovas como três do tipo II e uma do tipo Ibn vem dos rótulos dentro da imagem; a legenda original fala só em supernovas de colapso de núcleo e de envelope removido.

## 5. Contas refeitas

- Fração confirmada: 1.028 ÷ 8.175 = 0,126, ou 1 em 7,95 → "um em cada oito". Certo.
- Trânsito de Júpiter: (69.911 km ÷ 695.700 km)² = 0,0101 → "perto de 1%". Certo.
- Trânsito da Terra: (6.371 ÷ 695.700)² = 8,39 × 10⁻⁵ = 84 partes por milhão; 1 ÷ 8,39 × 10⁻⁵ = 11.920 → "12 mil lâmpadas". Certo.
- Oscilação do Sol: K = (2πG/P)^(1/3) × M_planeta ÷ M_Sol^(2/3); para Júpiter (P = 11,86 anos) dá 12,5 m/s; para a Terra, 0,089 m/s = 8,9 cm/s; 0,089 × 3,6 = 0,32 km/h → "0,3 quilômetro por hora". Certo.
- Fig. 1: 0 + 43 + 283 = 326; 259 ÷ 326 = 79,4%; 51 ÷ 326 = 15,6% → 79% e 16%. Certo.
- Pixels: 4.096 × 4.096 = 16.777.216 → "quase 16,8 milhões"; × 4 = 67.108.864 → "67 milhões". Certo.
- Campo: 24 × 96 = 2.304 graus quadrados; 2.304 ÷ 41.253 = 5,6% (a fonte diz "approximately 5.5%"). Lua de 1.860″ = 0,517°, raio 0,258°, área π × 0,258² = 0,210 grau quadrado; 2.304 ÷ 0,210 = 10.990 → "quase 11 mil luas cheias". Certo.
- Lua em pixels: 1.860″ ÷ 21″ = 88,6 → "menos de 90 pixels". Certo.
- Órbita: 17 × 6.371 km = 108.307 km → "perto de 108 mil"; 59 × 6.371 = 375.889 km → "376 mil", abaixo dos 384.400 km da distância média da Lua. Certo.
- Ressonância: 2 × 13,7 dias = 27,4 dias, contra 27,32 dias do período sideral lunar. Certo.
- Magnitude 16 contra 6: diferença de 10 magnitudes = 10^(0,4 × 10) = 10.000 → "10 mil vezes mais fracas". Certo (ordem de grandeza; a banda do TESS difere da visual).
- Requisito: 164 ÷ 50 = 3,28 → "mais de três vezes". Certo.
- 405 ÷ 532 = 76,1% → 76%. Certo.
- Parsecs em anos-luz (× 3,2616): 100 pc = 326; 6,9 pc = 22,5; 31 pc = 101; 12 pc = 39. Certo.
- TOI-849 b: 5,2 ÷ 1,64 = 3,2 → "mais de três vezes a de Netuno"; 40 ÷ 17,1 massas terrestres de Netuno = 2,3 → "mais que o dobro" (a fonte diz "more than twice"). Certo.
- [Fe/H] = −0,5 → 10^(−0,5) = 0,32 → "um terço"; [Fe/H] = −0,72 → 10^(−0,72) = 0,19 → "um quinto". Certo.
- IRAS 04125+2902: 3 milhões ÷ 4,6 bilhões × 86.400 s = 56 s → "menos de um minuto". Certo.
- HIP 67522 b: menos de 0,1 g/cm³ contra 1 g/cm³ da água → "abaixo de um décimo". Certo.
- 46P/Wirtanen: 0,5 magnitude = 10^(0,4 × 0,5) = 1,585 → "quase 60% a mais de brilho". Certo.
- C/2014 UN271 a 21,2 UA, além do afélio de Urano (cerca de 20,1 UA) → "mais longe que a órbita de Urano". Certo.
- GRB 230307A (leitura de gráfico): clarão em uns 37.000 de taxa de contagem; pico seguinte perto de 2.900 (pontos médios) e até uns 3.300 (pontos individuais); 37.000 ÷ 3.300 = 11 → "mais de dez vezes". Certo como leitura aproximada.
- TIC 241249530 b: 0,94 contra 0,967 do Halley → "próxima". Certo.

## 6. Figuras

Todas as 12 imagens foram abertas e comparadas com a legenda original e com legenda_pt; nenhuma legenda cita outra figura pelo número do artigo; os créditos seguem o formato "Crédito: Ricker et al. (2026), arXiv:2612.19254 (preprint) · CC BY 4.0", com a origem declarada quando há.

- fig01 (Fig. 1, p. 3): cores e tamanhos conferem com a legenda da imagem (rosa, azul, verde, amarelo, ciano; T = 6 a 12); crédito com "adaptada de Winn (2024)". Sem correção. Marcador depois do parágrafo 8 e antes do 9, que descreve os mapas.
- fig02 (Fig. 2, p. 4): componentes nomeados conferem (para-luzes, câmeras, painéis, rastreadores, escudo, propulsores, antena). Sem correção. Marcador depois do parágrafo 10, que descreve a nave.
- fig03 (Fig. 3, p. 5): data, campo de 24° × 24°, cruz dos CCDs e objetos marcados (Grande Nuvem de Magalhães, NGC 2070, Alfa Reticuli, Alfa Mensae, Alfa Pictoris, R Doradus) conferem. Sem correção. Marcador depois do parágrafo 12, que fala da imagem de primeira luz.
- fig04 (Fig. 4, p. 5): três setores, câmeras 1 a 4 e zona de visão contínua conferem; crédito com "adaptada de Barclay et al. (2018)". Sem correção. Marcador depois do parágrafo 14, sobre os setores.
- fig05 (Fig. 5, p. 8): eixos, cores, losangos do Sistema Solar e 405 de 532 conferem. Sem correção. Marcador depois do parágrafo 18 e antes do 19, que usa os números da figura.
- fig06 (Fig. 6, p. 9): cinco painéis de dez dias, na ordem descrita. Sem correção. Marcador depois do parágrafo 33 (BD+05 4868 A b e Beta Pictoris) e antes do 34, que descreve a galeria.
- fig07 (Fig. 7, p. 14): cinco painéis e períodos de 1,79 e 24,5 dias conferem. Sem correção. Marcador antes do parágrafo 39, que descreve a galeria.
- fig08 (Fig. 8, p. 15): corrigida a faixa da escala de cores (item 9); crédito com "reproduzida de Hon et al. (2021)". Marcador depois do parágrafo 35 e antes do 36, que descreve o mapa.
- fig09 (Fig. 9, p. 18): oito setores (1 a 5 e 7 a 9) no painel de ASASSN-19bt, linha da descoberta e quatro supernovas conferem; corrigida a "mediana móvel" (item 10). Marcador depois do parágrafo 40 e antes do 41, que começa pelo alto da figura.
- fig10 (Fig. 10, p. 18): linha do gatilho do Fermi, clarão numa imagem de 200 s, eixo interrompido e uns dois dias de dados conferem. Sem correção na legenda. Marcador movido para depois do parágrafo 41, que trata da GRB 230307A (item 33).
- fig11 (Fig. 11, p. 19): eixos (frequência embaixo, períodos de 2 a 480 h em cima, contagem logarítmica) e cores conferem; crédito com "reproduzida de Pál et al. (2020)". Sem correção. Marcador depois do parágrafo 45 e antes do 46, que comenta o histograma.
- fig12 (Fig. 12, p. 20): seis quadros (o primeiro antes do surto, depois de 26,0 a 27,37 de setembro), subida em duas fases até uns −0,5 magnitude e declínio de umas três semanas conferem. Sem correção. Marcador depois do parágrafo 46, sobre o 46P/Wirtanen.
