# VERIFICAÇÃO — matéria 10 (atividade estelar e exoterras, tese de José Rodrigues) · edição de 22 de dezembro de 2026

Checagem adversarial feita em 24 de dezembro de 2026 contra a tese de doutorado "Mitigating stellar activity to characterise Earth-Sized exoplanets", de José Rodrigues (Universidade do Porto, arXiv:2612.29777, versão 1, enviada em 17 de dezembro de 2026, CC BY 4.0), contra a página do registro no arXiv e contra o artigo de Rodrigues et al. (2025, Astronomy & Astrophysics 695, A237) sobre TOI-512 b. Nesta nota, "p. N" é a página impressa da tese (a numeração no alto de cada página do PDF); as 46 imagens foram comparadas uma a uma com as legendas.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (números, unidades, datas, nomes, instrumentos, atribuições, relações de causa e efeito e todas as citações diretas).
- figuras.json: 46 legendas (cerca de 230 afirmações), 46 créditos e a posição de cada marcador no texto.
- editorial.json: cerca de 20 afirmações (título, linha fina, chamadas, fontes).
- fonte.json: cerca de 15 campos (autor, instituição, orientadores, datas, licença, identificadores).
- Saldo: 10 erros ou imprecisões corrigidos no texto, 6 suavizações, 7 acréscimos de completude, 4 legendas corrigidas, 2 campos editoriais corrigidos e 2 parágrafos divididos (um passou de 160 palavras depois da correção; o outro foi dividido para intercalar duas figuras que estavam seguidas).
- Validadores, depois das correções: materia APROVADO (6.080 palavras, 48 parágrafos, 46 figuras, sem avisos); editorial APROVADO; figuras APROVADO. O campo estimativa_palavras foi regravado com 6.080.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 14 (Kepler). Estava: "Antes dele, nenhum dos três levantamentos em solo mais produtivos tinha achado um planeta com período acima de 20 dias, e o satélite CoRoT, liderado pela França, encontrara 35 planetas a partir de 2006." Ficou: "Em solo, nenhum dos três levantamentos de trânsitos mais produtivos, WASP, HAT e KELT, achou um planeta com período acima de 20 dias, segundo um estudo de 2019 citado na tese, e o CoRoT, liderado pela França e lançado em 2006, primeiro satélite dedicado a exoplanetas, encontrou 35 planetas em sete anos." Motivo: a frase da tese (Yao et al. 2019) não tem moldura "antes do Kepler" e vale para WASP, HAT e KELT; o CoRoT operou em paralelo ao Kepler, por sete anos. pp. 25–26.
2. Parágrafo 15 (Kepler). Estava: "quase 600 luas cheias". Ficou: "mais de 500 luas cheias". Motivo: 116 graus quadrados divididos pela área da Lua cheia dão de 550 (diâmetro médio de 0,518 grau) a 591 (0,5 grau); "quase 600" exagera. p. 26 e conta refeita (seção 5).
3. Parágrafo 15. Estava: "até agosto de 2013, quando falharam duas de suas quatro rodas de reação". Ficou: "até 2013, quando a falha de duas de suas quatro rodas de reação [...] encerrou a missão original". Motivo: as duas rodas falharam em momentos diferentes (julho de 2012 e maio de 2013); agosto de 2013 é quando a fase de observação original foi dada por encerrada. pp. 26–27 e registros da época.
4. Parágrafo 28. Estava: "Um dos primeiros testes do FULMAR foi a estrela HD 23472." Ficou: "A primeira aplicação detalhada na tese é a estrela HD 23472." Motivo: a tese não diz que foi um dos primeiros testes; diz que é o primeiro caso apresentado. p. 68.
5. Parágrafo 23. Estava: "Ao longo de um ciclo, a velocidade radial do Sol varia de 8 a 10 metros por segundo". Ficou: "o efeito sobre a velocidade radial do Sol chega a uma amplitude de 8 a 10 metros por segundo". Motivo: o número (Meunier et al. 2010) é a amplitude do efeito do ciclo, não a variação total da velocidade. p. 49.
6. Parágrafo 35. Estava: "o modelo final do capítulo dispensa uma descrição estatística dela". Ficou: "o ajuste final do capítulo não lhe dedica um modelo próprio, como um processo gaussiano: leva só um termo genérico de ruído extra". Motivo: o ajuste inclui um termo de ruído extra (jitter) e a tendência linear; o que ele dispensa é um modelo específico da atividade. pp. 83–84.
7. Parágrafo 39. Estava: "valores tirados dos próprios espectros do ESPRESSO por S. Sousa e V. Adibekyan". Ficou: "valores calculados por S. Sousa e V. Adibekyan a partir dos espectros do ESPRESSO e, no caso da massa e do raio, de modelos de evolução estelar que levam em conta a distância medida pelo Gaia". Motivo: temperatura e composição saem dos espectros; massa, raio e idade saem da ferramenta PARAM, com a luminosidade calculada pela paralaxe do Gaia. pp. 80–81.
8. Parágrafo 10. Estava: "cada planeta cai perto de curvas [...] de ferro puro a mundos com metade da massa em água". Ficou: "cada planeta é comparado a curvas [...] de ferro puro a mundos feitos só de água". Motivo: o diagrama da tese traz uma curva de 100% de água; nem todo planeta cai perto de alguma curva. Figura 1.8, p. 17.
9. Parágrafos 18 e 19. Estava: "a curva de trânsito ganha um degrau" e "mostram esse degrau". Ficou: "ganha um pequeno ressalto, uma breve subida do brilho" e "mostram esse ressalto". Motivo: a tese descreve uma subida breve do fluxo ("brief flux increase"), não um degrau. p. 45.
10. Parágrafo 36. Estava: "Subtraído o planeta, sobra uma dispersão de 0,81 metro por segundo". Ficou: "Subtraídos o planeta e a tendência, sobra uma dispersão de 0,81 metro por segundo". Motivo: os resíduos de 0,81 m/s são do modelo com planeta e tendência linear. p. 82.

### Suavização

11. Parágrafo 1. Estava: "A cúpula aparece borrada na fotografia, porque girava durante a longa exposição" e "linhas finas desenham a constelação de Pégaso". Ficou: "como se girasse durante a longa exposição" e "linhas finas desenham constelações, entre elas Pégaso". Motivo: a causa do borrão é inferência da reportagem; a foto traça mais de uma constelação. Figura 1.1, p. 4.
12. Parágrafo 2. Estava: "Ela abre *Mitigating stellar activity [...]*". Ficou: "É a primeira figura de *Mitigating stellar activity [...]*". Motivo: a tese abre com resumo e sumário; a foto é a Figura 1.1. p. 4.
13. Parágrafo 12. Estava: "a perto de 0,5". Ficou: "avançou rumo a 0,5". Motivo: a tese diz "towards 0.5". p. 21.
14. Parágrafo 18. Estava: "laboratório de onde vem quase tudo o que se sabe sobre esses fenômenos". Ficou: "laboratório de onde vem a maior parte do que se sabe". Motivo: generalização mais forte que a fonte.
15. Parágrafo 25. Estava: "segundo a tese deixou o código aberto num repositório público". Ficou: "segundo a tese, disponibilizou o programa num repositório público". Motivo: a tese informa o endereço do repositório, mas ele não foi aberto e a licença do código não foi conferida. p. 60.
16. Parágrafo 30. Estava: "Os três de fora lembram a Terra." Ficou: "Os três de fora têm núcleos com menos de 20% da massa, composição que a tese considera compatível com a da Terra." Motivo: impressão vaga trocada pelo dado e atribuída à tese. p. 69.

### Completude

17. Parágrafo 25: a janela móvel de 0,75 dia é o valor padrão do FULMAR. p. 64.
18. Parágrafo 32: o sinal de 8,9 de TOI-469 d continua um fio abaixo do limiar de 9; os trânsitos de c e d têm cerca de 200 e 167 partes por milhão. pp. 73–74.
19. Parágrafo 34: a imagem de *speckle* do SOAR revelaria uma companheira 5,2 magnitudes mais fraca a 1 segundo de arco (cerca de 120 vezes menos brilhante, pelas contas da reportagem). p. 78.
20. Parágrafo 35: o sinal de 37,72 dias da H-alfa tem 3% de probabilidade de alarme falso, e o pico mais alto, em 0,97 dia (0,21%), é um eco diário dele. p. 79.
21. Parágrafo 36: período das medidas (setembro de 2021 a abril de 2022), número de pontos (37) e tradução da tendência em cerca de 3 milímetros por segundo por dia. pp. 78 e 82.
22. Parágrafo 37: o pico de 7,19 dias some do periodograma quando o planeta é subtraído. p. 82 e Figura 4.5.
23. Parágrafo 47: o telescópio solar PoET registra espectros com resolução de cerca de 200 mil. p. 96.

### Contexto externo acrescentado

24. Parágrafo 15: a falha das rodas do Kepler aparece agora como o que encerrou a missão original, de acordo com a cronologia publicada em 2013 (segunda roda perdida em maio, fim da fase de observação anunciado em agosto). Confirmado em reportagens da época (Nature, Scientific American e National Geographic).

### Metadados

25. editorial.json, linha_fina. Estava: "um planeta que escapou ao TESS". Ficou: "um planeta que escapou ao processamento oficial do TESS". Motivo: o planeta está nos dados do TESS; quem não o achou foi a sequência oficial de processamento (SPOC). Resumo da tese e p. 68.
26. editorial.json, chamada_redes: mesma correção ("revisita o planeta que escapou ao processamento oficial do TESS").
27. editorial.json, estimativa_palavras: de 5.872 para 6.080, número do validador.
28. figuras.json, fig10. Estava: "Duas cúpulas no alto do Observatório de La Silla". Ficou: "Os prédios de dois telescópios no alto do Observatório de La Silla". Motivo: o New Technology Telescope fica num prédio octogonal, não numa cúpula; a imagem confirma.
29. figuras.json, fig22: "o degrau" e "A forma do degrau" passaram a "o ressalto [...], uma breve subida" e "A forma do ressalto". p. 45.
30. figuras.json, fig40. Estava: "nenhum pico chega perto dos limiares". Ficou: "nenhum pico ultrapassa sequer a linha de 10% de probabilidade de alarme falso". Motivo: na imagem, o maior pico dos resíduos fica pouco abaixo da linha de 10%.
31. figuras.json, fig44. Estava: "O planeta fica logo acima da linha de rocha pura". Ficou: "O planeta fica um pouco acima da curva de composição terrestre, com um terço de ferro, e perto da linha de rocha pura"; acrescentado o critério de seleção (incerteza abaixo de 20% na massa e de 10% no raio). Motivo: a tese compara a posição com a composição terrestre. p. 88 e legenda original da Figura 4.9.

## 3. Contexto externo mantido (não está na fonte)

Grau alto (fatos consolidados ou confirmados em fonte pública):
- 51 Pegasi b foi anunciado em outubro de 1995 por Michel Mayor e Didier Queloz (fato consolidado).
- As duas fotos do autor foram imagem do dia do Astronomy Picture of the Day, da NASA: "50 Light-years to 51 Pegasi", em 10 de outubro de 2025, e "Milky Way Rising", em 1º de dezembro de 2023, ambas com crédito de José Rodrigues; confirmado no arquivo público do APOD.
- O SOAR, de 4,1 metros, fica no Chile, e o Brasil é um dos sócios; confirmado em páginas do NOIRLab.
- O Telescopio Nazionale Galileo fica nas Canárias; o Keck, no Havaí; o CoRoT foi liderado pela França; PLATO e Gaia são missões da ESA; o ELT, de 39 metros, está em construção pelo ESO no Chile (fatos consolidados).
- O exemplo da sirene de ambulância para o efeito Doppler e a temperatura de fusão do alumínio (660 °C) são conhecimento escolar.
- A cronologia das rodas de reação do Kepler (item 24).

Grau médio:
- "Brilho que exige ao menos um binóculo" para magnitude 9,72: correto na prática (o limite a olho nu fica perto da magnitude 6), mas depende das condições do céu.
- Comparações de ritmo de caminhada (1,54 m/s, cerca de 5,5 km/h, "pedestre apressado"; 9 cm/s, cerca de 324 metros por hora): contas da reportagem, com a ideia de caminhada aproximada.

## 4. Pendências para o editor humano

1. Densidade de TOI-512 b: a tese dá 5,28 g/cm³ (p. 86) e o resumo do artigo da A&A, 5,62 g/cm³. A matéria usa só "1,02 vez a da Terra" (tabela 4.3), que corresponde a cerca de 5,6 g/cm³.
2. Rótulos de SDE da Figura 3.7 (TOI-469): 26,92, 9,10 e 7,23 no gráfico, contra 29,16, 12,31 e 7,06 no texto (p. 73). A matéria usa os valores do texto; a legenda não traz números.
3. Fração de água e de gás no modelo de interior: o texto diz "abaixo de 0,16" e "abaixo de 10⁻⁸·⁹³" (p. 90), mas o gráfico (Figura 4.11) mostra esses valores como medianas (0,16 +0,26/−0,14; −8,93 +3,24/−2,76). A matéria segue o texto, com "segundo a tese".
4. Inconsistências da fonte que não entram no texto: ano em que TOI-512.02 entrou no ExoFOP (2020 na p. 76, 2021 na p. 77); parâmetro de impacto 0,34 (tabela 4.2) ou 0,30 (tabela 4.3); profundidade do trânsito da Terra, 84 ou 86 partes por milhão (o "quase o triplo" vale com os dois); semiamplitude de uma Terra, 0,08 m/s num rótulo e 9 cm/s no texto (a matéria usa 9 cm/s); contagens de TOIs de fevereiro e de maio de 2026 (a matéria usa a de maio, 895 e 7.931).
5. Valores lidos em gráficos, apresentados como leitura aproximada: crista do deserto de Netuno entre cerca de 3 e 6 dias (fig16); faixa de −6 a +7 (fig18); curva do 1% em "perto de meio metro por segundo" (fig19); variação de cerca de um milésimo do brilho (fig25); posição de TOI-512 b perto da linha de rocha pura e da curva de 0,2% de vapor (parágrafo 41 e fig44).
6. A profundidade de 246 partes por milhão é a da tabela (razão dos raios ao quadrado); no gráfico da fig42, o fundo do modelo parece chegar a cerca de 300 por causa do escurecimento de limbo. A legenda segue a tabela ("cerca de 250").
7. Licenças das 13 figuras de terceiros (7 reproduzidas e 6 adaptadas): estão com "reprodução para fins jornalísticos" ou como adaptação; confirmar a licença de cada original. A Figura 2.8 foi refeita pelo autor com dados de Hathaway et al. (2025).
8. Data de publicação online do artigo da A&A (recebido em 5 de novembro de 2024, aceito em 10 de fevereiro de 2025) não confirmada; a matéria diz "publicado no mesmo ano".
9. O repositório público do FULMAR citado na tese não foi aberto nem conferido.
10. A tese chama TOI-512 b de superterra e TOI-469 c e d de planetas "do tamanho da Terra" (p. 74); a matéria chama os três de superterras, pelo raio de 1,4 a 1,6 vez o da Terra.
11. A tese situa a falha das rodas do Kepler em agosto de 2013 (pp. 26–27); a matéria agora diz só "até 2013" (item 3).
12. Versão conferida: v1 do arXiv. Se sair uma versão nova, reconferir números e páginas.
13. Validação da postagem curta: por ser tese, e conforme a ficha da coordenação, o lide não traz "segundo um novo estudo", a penúltima linha é a da tese ("A tese de doutorado de José Rodrigues, orientada por Susana Barros e Nuno Santos, foi defendida na Universidade do Porto, em Portugal, e está disponível no arXiv."), e não "O estudo foi publicado…", e as citações vêm como "escreveu Rodrigues" e "escreveu Rodrigues na tese". Por isso o validador da postagem passa com `--sem-artigo` (`validar.py tudo <pasta> --sem-artigo`); sem a opção, acusa exatamente esses três pontos. Como a linha da tese não começa por "O estudo", o validador a conta no corpo (27 palavras, um parágrafo): as 832 palavras e os 18 parágrafos do corpo incluem essa linha.

## 5. Contas refeitas

- 59 m/s × 3,6 = 212 km/h (51 Pegasi b).
- 0,09 m/s × 3.600 s = 324 m por hora ("pouco mais de 300 metros").
- 116 graus quadrados ÷ 0,196 (Lua de 0,5 grau) = 591; ÷ 0,211 (diâmetro médio de 0,518 grau) = 550 → "mais de 500 luas cheias".
- 91 ÷ 6.153 = 1,48%.
- 7,908 ÷ 3,977 = 1,988 → razão de 1,99 (quase ressonância 2:1, HD 23472).
- 67,196 pc × 3,2616 = 219,2 anos-luz (TOI-512).
- 21″ ÷ 1.860″ ≈ 0,011 (pixel do TESS em relação à Lua cheia).
- 10^4,1 ≈ 12.589 → "uma em 12.600".
- 10^(5,2/2,5) = 10^2,08 ≈ 120 (contraste do speckle).
- 1,24 m/s por ano ÷ 365 ≈ 0,0034 m/s por dia → "cerca de 3 milímetros por segundo a mais a cada dia".
- 246 ÷ 84 = 2,93 e 246 ÷ 86 = 2,86 → "quase o triplo".
- 127 ÷ 6,68 ≈ 19 (insolação de TOI-512 b em relação à de Mercúrio).
- 1.009 − 273,15 = 735,9 °C → "cerca de 736 graus Celsius", acima dos 660 °C de fusão do alumínio.
- 1,54 m/s × 3,6 = 5,5 km/h.
- 1,02 × 5,51 g/cm³ ≈ 5,6 g/cm³ (pendência 1).
- 30.000 km ÷ 12.742 km = 2,35 diâmetros terrestres.
- 10⁻⁵ Å = 10⁻¹⁵ m.

## 6. Figuras

- As 46 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Nenhuma legenda cita outra figura pelo número do artigo.
- Créditos conferem com a divisão da ficha: 33 figuras do autor (com crédito de foto nas fotografias 1.1, 1.10, 1.11, 2.2 e 2.3, e a 2.8 "com dados de Hathaway et al. 2025"), 6 adaptadas (1.4, 1.14, 1.16, 1.17, 1.18 e 2.9) e 7 reproduzidas (1.5, 1.12, 1.13, 2.4, 2.5, 2.6 e 3.2), todas com autores, ano, estágio (tese de doutorado, arXiv:2612.29777) e licença ou regime de reprodução.
- Legendas corrigidas: fig10, fig22, fig40 e fig44 (itens 28 a 31).
- Leituras de gráfico nas legendas, mantidas como aproximadas: fig16, fig18, fig19 e fig25 (pendência 5).
- Posição dos marcadores: todos ficam junto do parágrafo que trata da figura. A fig40, que estava colada à fig39, passou para depois do parágrafo 36, antes do parágrafo sobre o periodograma dos resíduos, e o validador deixou de apontar figuras seguidas.

## 7. Rodadas finais

Auditoria final em 24 de dezembro de 2026, depois da revisão de texto, contra a mesma tese (arXiv:2612.29777v1), o artigo de Rodrigues et al. (2025) sobre TOI-512 b e a ficha de apuração da coordenação.

- Referências das seções anteriores: os números de parágrafo ("Parágrafo N") e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.080 palavras, 48 parágrafos). A revisão de texto dividiu o parágrafo 30 em dois (no texto final, o §30 traz a ressonância e os raios de HD 23472, e o §31, os super-Mercúrios, os núcleos e as semiamplitudes), de modo que os parágrafos 31 a 48 da checagem são hoje os §32 a §49; o "parágrafo 41" da pendência 5 é o §42. A revisão também trocou frases entre os parágrafos 14 e 15: os números do Kepler (abertura, 116 graus quadrados, "mais de 500 luas cheias", rodas de reação; itens 2 e 3 da seção 2) estão agora no §14, e os levantamentos em solo e o CoRoT (item 1), no §15. Nenhuma figura mudou de lugar em relação aos parágrafos.
- O que a revisão de texto mudou: reescreveu frases em todos os 48 parágrafos e acrescentou 560 palavras (de 6.080 para 6.640), quase sempre para explicar termos na primeira menção (espectro e linhas de absorção, limbo, voláteis, vale de raios, super-Mercúrio, NTT, HARPS, ESPRESSO, setor e curva de luz do TESS, convecção, modos p, cromosfera, Gaia DR3, SWEET-Cat, TLS, SDE, máscara de trânsito, classe de luminosidade V, *speckle*, metais, CHEOPS, ELT, PLATO, métricas de transmissão e emissão), para trocar "cerca de" por "perto de", "uns" ou "aproximadamente" e para reordenar orações. Trocou a analogia do §3 (o sussurro numa feira lotada virou o sussurro de quem mastiga e pigarreia, com o ruído saindo "da mesma boca"), levou do §38 para o §37 a explicação da tendência linear, agora atribuída ao autor ("para o autor"), com "como uma anã marrom" como exemplo de objeto subestelar, e acrescentou ao §38 uma frase sobre a cautela da conclusão a respeito de TOI-512.02. Em figuras.json, mudou a redação de nove legendas (fig01, fig08, fig10, fig13, fig16, fig17, fig22, fig23 e fig30) e de um texto alternativo (fig06), sem mexer em números; em editorial.json, a linha fina ("reúne resultados de 2022 a 2025") e a chamada para redes.
- Conferência dessas frases contra a fonte: todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram relidos ao lado da tese. Estão fiéis: resolução de 100 mil como separação de 0,001% (§6, 1/100.000); 0,01 K ou 0,01 mbar para 1 m/s de deriva e precisão de longo prazo do HARPS "at the 1 m s−1 level" (§12, pp. 20–21); telescópio Schmidt de 0,95 metro do Kepler (§14, p. 26); 2.783 confirmados e 1.979 candidatos do Kepler e a frase de Yao et al. (2019) (§15, pp. 25–27); 549 planetas a partir de 1.525 candidatos do K2 (§16, p. 27); modos p de 0,1 a 4 m/s atenuados por exposições de pelo menos 15 minutos e granulação e supergranulação de 0,3 e 0,7 m/s (§22, pp. 44 e 47–48); janela de 0,75 dia adequada a períodos de até cerca de 40 dias (§25, p. 64); "d dá quase duas voltas a cada volta de e" (§30, 7,908 ÷ 3,977 = 1,99); semiamplitudes de 29 a 30 cm/s, as menores do WG3 (§31, p. 70); tendência atribuída a um companheiro de período longo, "substellar or planetary", sem companheira nas imagens e com RUWE do Gaia compatível com estrela isolada (§37, p. 83; a tese não fala em anã marrom, que entra só como exemplo de objeto subestelar); "the present data do not support its existence" (§38, p. 94); inclinação de 88,92 graus, com 90 graus como perfil exato (§40); "should have lost any substantial primordial hydrogen-helium envelope" (§43, p. 89); hidrogênio "largely escaped" e água "in vapour form" (§45, p. 90); fotoevaporação em cerca de 100 milhões de anos, perda movida pelo núcleo ao longo de bilhões de anos e modelos de formação com composições diferentes desde o nascimento (§46, p. 97); HELIOS no HARPS e no NIRPS, NEID, EXPRES e KPF no hemisfério norte, PoET com primeira luz em 1º de abril de 2026 e resolução de cerca de 200 mil (§48, p. 96); "the more immediately reachable goal, and in my view the more compelling one" (§49, p. 98). As legendas e os campos editoriais alterados também conferem (fig01, "used for the detection of 51 Peg b"; fig13, cobertura de 351 dias perto dos polos da eclíptica; linha fina, resultados de 2022, 2023 e 2025). Três trechos tinham mudado de sentido ou ficado ambíguos e foram corrigidos:
  1. §38. Estava: "os resíduos ficam sem picos relevantes, indício de que nada de significativo sobra nos dados, nem de outro planeta nem da atividade da estrela". Ficou: "os resíduos ficam sem picos relevantes: nas velocidades, não resta sinal periódico significativo, nem de outro planeta nem da rotação da estrela". Motivo: a tese fala do periodograma dos resíduos das velocidades radiais ("contains no significant peak", p. 82); "nos dados" estendia a conclusão a todos os dados, inclusive à H-alfa, que guarda o sinal fraco de 37,72 dias (§36).
  2. §40. Estava: "uma queda de 246 partes por milhão, cerca de 0,025% do brilho, quase o triplo da que a Terra provocaria diante do Sol, pelas contas da reportagem, com duração de 3,31 horas". Ficou: "uma queda de 246 partes por milhão, cerca de 0,025% do brilho, que dura 3,31 horas. A profundidade é quase o triplo da que a Terra provocaria diante do Sol, pelas contas da reportagem." Motivo: a ordem nova fazia a duração, que é da tabela da tese, parecer conta da reportagem e deixava ambíguo se o "triplo" valia também para a duração.
  3. §12. Estava: "Proxima b [...] que orbita a estrela mais próxima do Sol dentro da zona habitável". Ficou: "que orbita dentro da zona habitável da estrela mais próxima do Sol". Motivo: a ordem nova podia ser lida como "a estrela mais próxima do Sol que está dentro da zona habitável"; a tese diz "in the habitable zone of Proxima Centauri, the closest star to the Sun" (p. 22).
- Auditoria da postagem e do kit: cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, manchete, parágrafos do meta-texto e briefing) foi conferido contra a matéria e a tese. As duas citações (“não como um incômodo a ser removido, mas como um sinal a ser compreendido”, do resumo, e “uma busca genuinamente em aberto”, do capítulo 5) são traduções fiéis e curtas, com aspas curvas; o estágio é o da ficha (tese defendida na Universidade do Porto e disponível no arXiv; TOI-512 b descrito em artigo publicado em 2025 na *Astronomy & Astrophysics*); o "Saiba mais" leva o DOI do arXiv de fonte.json; a palavra-chave ("atividade estelar") e as quatro secundárias aparecem no texto; as 30 tags de editorial.json e de kit.json são idênticas, em maiúsculas; o briefing aponta para os parágrafos certos (antes do 1, do 10 e do 16). Correções:
  1. post-blog.md. Estava: "A densidade é praticamente a da Terra, 1,02 vez, pouca para um planeta desse porte." Ficou: "A densidade é praticamente a da Terra, 1,02 vez, um pouco baixa para um planeta rochoso desse porte." Motivo: a tese diz "marginally below" o esperado para rocha e ferro (pp. 86 e 88); "pouca" exagerava.
  2. post-blog.md. Estava: "O alvo mais próximo, para ele, são mundos rochosos de anãs laranjas". Ficou: "O alvo mais alcançável, para ele, são mundos rochosos de anãs laranjas". Motivo: a tese fala do objetivo "more immediately reachable" (p. 98); "mais próximo" podia ser lido como distância.
  3. kit.json, seo.contagem_palavras: de 829 para 832, número do validador.
  4. fonte.json, observacoes: o título do artigo do TOI-512 passou de aspas simples retas para aspas curvas.
- O que foi alterado por último e não passou por nova conferência: nada. As cinco frases mudadas nesta rodada (três da matéria e duas da postagem) foram conferidas na tese antes de gravadas; as outras duas mudanças são de contagem e de pontuação.
- Contagens: o validador conta a linha da tese como parágrafo do corpo, porque ela não começa por "O estudo" (pendência 13). Sem ela, o corpo tem 805 palavras em 17 parágrafos.

Estado final: reportagem com 6.640 palavras, 49 parágrafos e 46 figuras; corpo da postagem com 832 palavras em 18 parágrafos, segundo o validador (inclui a linha da tese, de 27 palavras); total com tudo o que o editor cola, 839 palavras (832 do corpo com a linha da tese, 4 do intertítulo e 3 do "Saiba mais"); validadores `fonte`, `figuras`, `materia`, `editorial`, `kit` e `post` (este com `--sem-artigo`, pendência 13) APROVADOS, com 0 erro e 0 aviso.
