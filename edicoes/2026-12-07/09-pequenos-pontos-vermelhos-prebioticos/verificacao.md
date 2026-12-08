# VERIFICAÇÃO — matéria 09 (moléculas prebióticas dos pequenos pontos vermelhos e mundos com vida) · edição de 7 de dezembro de 2026

Checagem adversarial feita em 8 de dezembro de 2026, por quem não escreveu a matéria, contra o PDF integral de arXiv:2611.41482v1 (Wang, Ruffini e Sonnino, 40 páginas, enviado em 30 de novembro de 2026), o registro do arXiv, o post do Astrobiology.com e o comunicado da NASA sobre o telescópio Roman; "p. N" é a página N do PDF da versão v1 do arXiv, cuja numeração coincide com a impressa no topo das páginas. Os parágrafos (§) são contados na versão final de materia.md, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações conferidas (números, unidades, incertezas, datas, nomes, instituições, instrumentos, relações de causa, citações entre aspas e verbos de conclusão), mais cerca de 45 dados novos acrescentados na checagem, cada um conferido na página indicada.
- figuras.json: cerca de 50 afirmações (6 legendas, 6 textos alternativos, 6 créditos, rótulos e páginas), comparadas com as legendas originais e com as imagens.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, fontes, autoria, afiliações, identificadores, estágio, licença).
- Total aproximado: 420 afirmações conferidas.
- Saldo: 16 erros ou imprecisões corrigidos no texto, 2 suavizações, 2 legendas corrigidas (fig01 e fig02), 17 acréscimos de completude e 2 trechos curtos de contexto externo acrescentados. Nenhuma citação entre aspas estava infiel; nenhuma afirmação de "publicado" na revista; o resultado já vinha tratado como modelo, e não como observação.
- Estrutura: dois parágrafos longos foram divididos (o antigo parágrafo das buscas virou §38 e §39; o antigo parágrafo da herança da Terra virou §42 e §43). A matéria passou de 45 para 47 parágrafos e de 5.725 para 6.187 palavras; nenhum parágrafo passa de 160 palavras.
- Validadores ao fim da checagem: materia APROVADO (6.187 palavras, 47 parágrafos, 6 figuras, 0 erro, 0 aviso); editorial APROVADO (0 erro, 0 aviso; estimativa_palavras regravada para 6187); figuras APROVADO (6 figuras, 0 erro, 0 aviso); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §9. Estava: "...e que ventos galácticos e fusões de galáxias as levaram a gerações posteriores de galáxias e de sistemas planetários, poucas centenas de milhões de anos após o Big Bang." Ficou: "...de sistemas planetários. Se for assim, moléculas prebióticas já eram fabricadas poucas centenas de milhões de anos após o Big Bang." Motivo: a fonte data a fabricação das moléculas, e não o transporte ("If so, prebiotic molecules were already being made a few hundred Myr after the Big Bang"). p. 3.
2. §41. Estava: "Num apêndice, eles estimam entre 10⁻⁸ e 5 × 10⁻⁴ a chance de o Sol ter nascido no gás de um deles." Ficou: "Pela abundância desses objetos na época, eles estimam entre 10⁻⁸ e 5 × 10⁻⁴ a chance de uma estrela nascida então ter se formado no gás de um deles, chance menor para quem nasceu num disco galáctico, como o Sol." Motivo: condição suprimida; a faixa vale para uma estrela qualquer daquela época, e a fonte diz que para uma estrela nascida num disco, caso do Sol, a chance é menor. p. 19 e 28.
3. §45. Estava: "Esses planetas teriam surgido nos primeiros 400 milhões de anos da história cósmica, e a vida poderia aparecer neles a partir dos 500 milhões." Ficou: "Como os elementos da vida já estavam presentes em z ≈ 12, os primeiros desses planetas teriam surgido ainda nos primeiros 400 milhões de anos da história cósmica..." Motivo: só os primeiros planetas nascem nesse intervalo; 77% nascem entre 0,7 e 1,3 bilhão de anos após o Big Bang. p. 15 e 21.
4. §7. Estava: "um envelope denso em torno do buraco negro, com no máximo cerca de 10 milhões de massas solares. Esse gás seria morno, de 5.000 a 10.000 kelvins, na escala de temperatura que parte do zero absoluto." Ficou: "um envelope denso de gás em torno do buraco negro, que reuniria no máximo cerca de 10 milhões de massas solares. Esse gás seria morno, de 5.000 a 10.000 kelvins, [...], parcialmente ionizado e quase sem poeira, e não é dele que o modelo depende." Motivo: a frase podia ser lida como massa do buraco negro; na fonte, ≲10⁷ massas solares é a massa do envelope, que é distinto do gás frio usado no modelo. p. 7.
5. §18. Estava: "os orgânicos às vezes ficam de 10 a 1.000 vezes abaixo do que a metalicidade indicaria." Ficou: "às vezes ficam pelo menos 10 a 1.000 vezes abaixo". Motivo: a fonte diz "by at least 1–3 dex". p. 8.
6. §15. Estava: "um desses objetos a cada cubo de 22 a 29 megaparsecs de lado, ou de 70 a 95 milhões de anos-luz." Ficou: "22 a 29 megaparsecs comóveis de lado, ou de 73 a 95 milhões de anos-luz." Motivo: conta refeita (22,3 Mpc = 72,8 milhões de anos-luz; seção 5) e a densidade da fonte é comóvel (cMpc⁻³). p. 7.
7. §15. Estava: "Eles já aparecem em z ≈ 12, com cerca de 10⁻⁵ por megaparsec cúbico comóvel". Ficou: "Eles já aparecem em z ≈ 12 e, entre z ≈ 10 e 12, somam cerca de 10⁻⁵ por megaparsec cúbico comóvel". Motivo: a fonte dá esse valor para o intervalo z ≈ 10–12. p. 7.
8. §26. Estava: "Um buraco negro que continue crescendo como núcleo ativo arranca atmosferas parecidas com a da Terra a distâncias de 20 a 600 parsecs." Ficou: "Um buraco negro de 100 mil a 100 milhões de massas solares que continue crescendo como núcleo ativo arranca atmosferas parecidas com a da Terra até 20 a 600 parsecs de distância, conforme a massa." Motivo: a fonte dá um alcance máximo ("out to ∼0.02–0.6 kpc") que depende da massa do buraco negro (1,8 kpc × (M/10⁹)^½). p. 13 e 26.
9. §27. Estava: "que núcleos ativos comuns de brilho equivalente". Ficou: "que núcleos ativos comuns com a mesma luminosidade na linha H-alfa do hidrogênio". Motivo: a comparação da fonte é a mesma luminosidade em Hα, e não brilho total. p. 13.
10. §40. Estava: "Antes da formação do disco galáctico, até 50% a 70% das estrelas nascidas na Galáxia surgiram em aglomerados de grande massa [...], numa população antiga, compacta e central." Ficou: "Das estrelas que a própria Galáxia formou antes de ter um disco, até 50% a 70% surgiram em aglomerados de grande massa [...], e essa população antiga é compacta e central." Motivo: a fração é das estrelas formadas na própria Galáxia (in situ) antes do disco, e não de todas as estrelas da Galáxia. p. 18.
11. §36. Estava: "uma galáxia como a Via Láctea, com 50 a 60 bilhões de massas solares". Ficou: "com 50 a 60 bilhões de massas solares em estrelas". Motivo: a repartição é feita por massa estelar; a massa total da Galáxia, com matéria escura, é muito maior. p. 17.
12. §14. Estava: "Por isso tudo é calculado por unidade de pabi, entre 0,001 e 1." Ficou: "Por isso as contagens são dadas por unidade de pabi, e os autores examinam valores entre 0,001 e 1." Motivo: a faixa 10⁻³–1 é escolha dos autores para avaliar as contagens, não resultado do cálculo. p. 5.
13. §19. Estava: "O fósforo, que forma a espinha dorsal do DNA e do RNA". Ficou: "O fósforo, que na forma de fosfato compõe a espinha dorsal do DNA e do RNA". Motivo: a espinha dorsal é de açúcar e fosfato (contexto externo). Não está na fonte.
14. §19. Estava: "isso pesa como 70 mil Terras". Ficou: "isso pesa cerca de 70 mil vezes a massa da Terra". Motivo: a conta dá de 66,6 mil a 75 mil massas terrestres, conforme se parta de 0,2 massa solar ou de 9 × 10⁵⁴ moléculas de 30 u (seção 5).
15. §9. Estava: "Num núcleo que fique calmo por 100 mil a 1 milhão de anos". Ficou: "por pelo menos 100 mil a 1 milhão de anos". Motivo: a fonte escreve "≳10⁵–10⁶ yr". p. 11.
16. figuras.json, fig01 (legenda). Estava: "de 9 × 10⁵⁴ moléculas a 300 mil planetas temperados e, no fim, 2,2 × pabi mundos com vida [...]; a última vale para uma galáxia como a nossa hoje." Ficou: "de 9 × 10⁵⁴ moléculas a 300 mil planetas temperados e 2,2 × pabi mundos com vida [...]; a última, 0,67 × pabi, vale para uma galáxia como a nossa hoje." Motivo: o último cartão e a última barra da figura mostram 0,67 × pabi, e não 2,2 × pabi. p. 4.
17. figuras.json, fig02 (legenda). Estava: "À direita, a dose de matéria-prima que chega a um planeta, relativa à necessária (tracejado = 1): a reciclada pelos ventos fica cerca de cem milhões de vezes abaixo." Ficou: "À direita, a distribuição, entre os sorteios, da dose de matéria-prima que chega a um planeta típico, relativa à necessária (tracejado = 1): a dos planetas formados do gás do próprio objeto (azul) e após fusões (laranja) fica quase sempre abaixo de 1, e a reciclada pelos ventos (verde), cerca de cem milhões de vezes abaixo." Motivo: o painel B é a distribuição da dose mediana nos sorteios do Monte Carlo, com três curvas; a legenda descrevia só uma. "Quase sempre abaixo de 1" vem da legenda original (D ≥ 1 em 6% e 4% dos sorteios). p. 12.

### Suavização

18. §47. Estava: "objetos como os pontinhos vermelhos do James Webb, cuja luz viajou por mais de 11 bilhões de anos". Ficou: "objetos como os pontinhos vermelhos da amostra do James Webb, cuja luz viajou por mais de 11 bilhões de anos". Motivo: há pequenos pontos vermelhos até z ≈ 0,1; só os da amostra usada (z ≥ 2,4) têm luz com mais de 11 bilhões de anos de viagem. p. 2, 4 e 5.
19. §42 (novo trecho, ver item 33). A estimativa das moléculas trazidas em grãos de poeira saiu com a ressalva da própria fonte: a parcela de orgânicos resistentes "is not constrained by observations, and the result scales linearly with it". p. 31.

### Completude

20. §7: o envelope dos modelos de estrela de buraco negro é "partly ionized, nearly dust-free". p. 7.
21. §14: a análise bayesiana de David Kipping (2020) favorece um surgimento rápido da vida (ref. 26). p. 5.
22. §16: a Zona Molecular Central guarda o gás molecular "within 100–250 pc". p. 7.
23. §18: a perda extra δ varia de 1 a 100 vezes (δ = 10⁻²–1) e estendê-la a 10⁻³ baixaria a contagem final em um terço. p. 8.
24. §19: nitrogênio em z = 12–14 muitas vezes com razão N/O acima da solar, mas esse excesso só aparece numa minoria das galáxias. p. 8.
25. §21: menos de 10% do gás expulso passa a outras galáxias. p. 9.
26. §22: pares próximos se fundem em 0,05 a 0,13 bilhão de anos. p. 10.
27. §29: o cálculo da entrega é limitado pela destruição da maior parte dos orgânicos herdados pelos blocos formadores da Terra (ref. 130). p. 14.
28. §32: percentil 95 de 5,8 × 10¹² × pabi. p. 15.
29. §34: os mundos com vida alimentada pelos pequenos pontos vermelhos são uma fração de 5 × 10⁻⁹ × pabi dos planetas temperados formados antes de z = 4,5. p. 15.
30. §36: a maioria desses planetas tem de 12,4 a 13,1 bilhões de anos. p. 17.
31. §38: a menos de 15 parsecs (alcance dos espectros do James Webb), 2,2 × 10⁻⁹ × pabi (Tabela II e legenda da Fig. 4); cerca de 3.600 estrelas e anãs marrons a menos de 20 parsecs. p. 17 e 20.
32. §39: as buscas em rádio cobriram só cerca de 6 × 10⁻¹⁸ do seu espaço de parâmetros; a probabilidade de nenhuma biosfera desse tipo a menos de 25 parsecs é 1 − 1,0 × 10⁻⁸ × pabi. p. 17–18.
33. §42: grãos de poeira teriam trazido à Terra de 10²⁴ a 10³³ moléculas feitas nesses objetos, no máximo 10⁻⁷ dos orgânicos exógenos recebidos. p. 19 e 31.
34. §43: o Centro Galáctico exporta sua química no vento nuclear da Galáxia. p. 19 e 31.
35. §44: eficiência de formação estelar do reservatório e massa de gás frio (+0,19 cada) e sobrevivência dos discos (+0,15). p. 21 e Fig. 6.
36. §46: o Roman medirá planetas também em torno das estrelas capturadas de outras galáxias; buscas de tecnoassinaturas no Centro Galáctico e análises isotópicas de Ryugu e Bennu como testes. p. 22.

### Contexto externo acrescentado

37. §19: "na forma de fosfato" (ver item 13). Confiança alta; conhecimento de bioquímica básica.
38. §27: "do hidrogênio" para explicar a linha H-alfa. Confiança alta.

### Metadados

39. editorial.json: estimativa_palavras de 5725 para 6187 (número do validador).
40. figuras.json: legendas de fig01 e fig02 (itens 16 e 17). Créditos, textos alternativos, rótulos e páginas conferidos e mantidos.
41. fonte.json e o restante de editorial.json: conferidos e mantidos (autores, seis afiliações, arXiv:2611.41482, DOI 10.48550/arXiv.2611.41482, envio em 30 de novembro de 2026, "Accepted for publication in Astronomy Reports" no campo Comments, licença CC BY 4.0 no registro, 40 páginas, 6 figuras).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conhecimento consolidado, conferido pela checagem com a própria fonte quando possível:
- James Webb: observatório da NASA com ESA e CSA, lançado em dezembro de 2021, observa no infravermelho (§5).
- ALMA: rede de 66 antenas no deserto do Atacama, no Chile (§7).
- Definições: redshift e a relação 1 + z (z = 12 → 13 vezes); kelvin; luminosidade de Eddington; fotodissociação e raios cósmicos; metalicidade; zona habitável; estrelas F, G, K e anãs M; linha de gelo; supernova; surtos de raios gama; purinas e nucleobases; vesículas; sequência principal; halo estelar; bojo; microlentes gravitacionais; SETI; sub-Netuno; isótopos e deutério; Sgr A∗; volume comóvel; parsec, megaparsec e gigaparsec em anos-luz; mediana e percentis 16–84 (68%).
- Stanley Miller (1953) obteve aminoácidos com descargas elétricas numa mistura de gases; a fonte cita o artigo (ref. 5), e a descrição do experimento é contexto.
- Grupo de John Sutherland (refs. 6 e 7: Powner, Gerland e Sutherland, 2009; Patel e colegas, 2015).
- Nomes completos de autores que a fonte cita só com iniciais: Charles Lineweaver, Tamara Davis, David Kipping, David Spiegel, Edwin Turner, Dale Kocevski, Christopher Chyba, Carl Sagan, John Sutherland.
- Equação de Drake (Frank Drake, 1961), apresentada no texto como comparação da reportagem; a fonte não a menciona.
- "Pequena lagoa morna" de uma carta de Charles Darwin ao botânico Joseph Hooker, de 1871.
- Nuvens de Magalhães como galáxias satélites mais pobres em metais.
- Formaldeído com 30 unidades de massa atômica; fósforo no ATP.
- Hayabusa2 (Japão) e OSIRIS-REx (NASA) trouxeram as amostras de Ryugu e Bennu.
- Telescópio Nancy Grace Roman lançado em agosto de 2026: confirmado no comunicado RELEASE 26-071 da NASA, de 30 de agosto de 2026, lido na íntegra nesta checagem (lançamento num Falcon Heavy, no domingo, 30 de agosto de 2026, do Centro Espacial Kennedy). O levantamento de microlentes do bojo está na fonte (p. 22, ref. 175).
- Habitable Worlds Observatory como telescópio em estudo pela NASA para fotografar planetas parecidos com a Terra: o mesmo comunicado da NASA se refere ao "Habitable Worlds Observatory concept" que poderá obter imagens de planetas parecidos com a Terra.
- Idade atual do Universo de 13,8 bilhões de anos (impressa também no último cartão da Fig. 1).

Confiança média:
- Cena de abertura do §1 ("entre milhares de galáxias espalhadas pelo fundo escuro"): descrição genérica das imagens profundas, sem número.
- Analogias da reportagem: comida na pia e no congelador (§20), dados jogados milhares de vezes (§13), funil (§11), gota de tinta numa caixa d'água (§21, conta conferida na seção 5).

## 4. Pendências para o editor humano

1. Estágio de publicação: o trabalho consta como aceito na Astronomy Reports apenas pelo campo Comments do arXiv; o PDF tem volume, número e datas editoriais em branco, e não há DOI da revista. A versão final da revista pode trazer mudanças de texto ou de números; esta checagem foi feita contra a versão v1 do arXiv (30 de novembro de 2026).
2. Licença e direitos das figuras: CC BY 4.0 é a licença da versão depositada no arXiv (link no registro, conferido). A versão da revista pode ter outros direitos; as seis figuras foram extraídas da v1 e o crédito segue o formato combinado pela coordenação.
3. Contexto externo sem busca na web: a ferramenta de busca não foi usada; os itens da seção 3 vêm de conhecimento consolidado, exceto a data de lançamento do Roman e a descrição do HWO, confirmadas na página do comunicado da NASA. Se o editor quiser dupla checagem, os mais sujeitos a erro de memória são as 66 antenas do ALMA e o ano da carta de Darwin (1871).
4. Valores lidos em gráficos: nenhum número da matéria ou das legendas foi lido em gráfico. "Quase sempre abaixo de 1", na legenda da fig02, apoia-se nos percentuais da legenda original (6% e 4% dos sorteios com D ≥ 1).
5. Inconsistências da própria fonte, todas de arredondamento, que o leitor atento pode notar: 9 × 10¹⁰ (resumo e conclusões) e 8,9 × 10¹⁰ (equação 4), ambos usados na matéria (§3 e §32); 0,7 e 0,67 × pabi para a Via Láctea (§3 e §36); 580 (p. 13) e "∼600" (p. 22); 4,2 × 10¹⁰ e 4 × 10¹⁰ episódios; amostra em z = 2,44–11,92, 2,4–12 e 2,5–12; fpass de 4% ou 3,3% com fusões; fusões mudam a contagem em 7%, mas formam cerca de um quarto dos mundos (diluição compensada por mais planetas, explicada no §22). O post do Astrobiology.com e o resumo do registro do arXiv dizem "0.3 Gyr" e perderam os expoentes; a matéria segue o PDF (0,37 bilhão de anos).
6. Linha fina de editorial.json: "prevê menos de um desses mundos na Via Láctea". É a mediana (0,67 × pabi); o percentil 84 chega a 10 × pabi e, com pabi = 1, a chance de haver ao menos um é 0,49. O texto (§36) dá esses números; o editor pode preferir "estima, na mediana, menos de um".
7. Inferências e contas da redação, marcadas no texto como tal ou como comparação: área de três quartos da Lua cheia, cubos de 22 a 29 megaparsecs, 70 mil massas terrestres, quase 200 milhões de vezes as moléculas de água dos oceanos, cem mil vezes a densidade estelar da vizinhança do Sol, gota de tinta (10⁻⁸), cerca de 0,2% dos candidatos iniciais, "quase cara ou coroa", "na prática uma certeza" e a comparação com a equação de Drake.
8. Independência: a hipótese testada é dos próprios Ruffini e Wang (ref. 18), e Yu Wang assina outras referências citadas (refs. 12, 118 e 119); não há código nem dados do Monte Carlo publicados. A matéria informa a origem da hipótese (§4); a falta de código não está no texto.
9. Uso de inteligência artificial declarado pelos autores (Claude, da Anthropic, na edição de linguagem e no código, com revisão integral dos autores; p. 23), reproduzido fielmente no §4. Decisão editorial manter ou não.
10. Endereços: nenhum endereço foi recusado nesta checagem; o comunicado da NASA abriu normalmente, e o registro do arXiv e o DOI tinham respondido na apuração.
11. Versão conferida: arXiv:2611.41482v1, PDF de 40 páginas, com leitura visual da p. 19 e das seis figuras.
12. Postagem curta no limite: 849 palavras contando o corpo (827), o intertítulo, a linha da revista e o “Saiba mais”, para um máximo de 850. Qualquer acréscimo do editor pede corte equivalente.
13. Item 6, revisto na auditoria final: a linha fina de editorial.json já diz “prevê, na mediana, menos de um mundo assim”; o texto não trazia o percentil 84, como o item 6 afirmava, e o §37 da versão final passou a dar a faixa central (0,014 a 10 × pabi; Tabela I e p. 17). O lide da postagem, a manchete e o terceiro parágrafo do meta-texto e o segundo título alternativo de SEO dizem “menos de um” sem a ressalva da mediana, como o próprio resumo do artigo (“∼ 0.7 pabi”). Decisão editorial manter ou acrescentar “na estimativa central”.

## 5. Contas refeitas

- 25 parsecs × 3,2616 anos-luz = 81,5 anos-luz → corrigido na revisão final de "uns 81" para "uns 82 anos-luz" (§3) e, na postagem, de "81" para "81,5 anos-luz".
- 0,37 ÷ 13,8 = 0,027 = 2,7% → "menos de 3% da idade atual" (§1). Confere.
- z = 12: 1 + z = 13 → comprimentos de onda 13 vezes mais longos (§6). Confere.
- Quebra de Balmer: 3.646 Å × 13 = 47.400 Å = 4,74 µm, na borda do filtro F444W (≈5 µm) → "sairia do alcance da câmera" para z maior (§6). Confere.
- Área da Lua cheia com diâmetro de 31 minutos de arco: π × 15,5² = 755 minutos de arco quadrados; 588 ÷ 755 = 0,78 (com 30 minutos de arco, 0,83) → "três quartos da Lua cheia" (§15). Aceitável.
- Cubo por objeto no pico: (1 ÷ 9 × 10⁻⁵)^⅓ = 11.111^⅓ = 22,3 Mpc; (1 ÷ 4 × 10⁻⁵)^⅓ = 25.000^⅓ = 29,2 Mpc; × 3,2616 = 72,8 e 95,4 milhões de anos-luz → corrigido de "70 a 95" para "73 a 95" (§15).
- 5 × 10⁻⁷ × 1.000.000 g = 0,5 g por tonelada; 1,2 × 10⁻⁶ × 1.000.000 g = 1,2 g por tonelada (§18). Confere.
- 6 × 10⁻⁹ × 10⁹ g (mil toneladas) = 6 g (§18). Confere.
- 0,2 massa solar = 0,2 × 1,989 × 10³⁰ kg = 3,98 × 10²⁹ kg; ÷ 5,972 × 10²⁴ kg = 66,6 mil massas terrestres. 9 × 10⁵⁴ × 30 × 1,6605 × 10⁻²⁷ kg = 4,48 × 10²⁹ kg = 75 mil massas terrestres → "cerca de 70 mil" (§19).
- 0,2 massa solar ÷ (30 × 1,6605 × 10⁻²⁷ kg) = 8,0 × 10⁵⁴ moléculas, coerente com os 9 × 10⁵⁴ da fonte (§19).
- Oceanos: 1,4 × 10²¹ kg ÷ (18,015 × 1,6605 × 10⁻²⁷ kg) = 4,7 × 10⁴⁶ moléculas de água; 9 × 10⁵⁴ ÷ 4,7 × 10⁴⁶ = 1,9 × 10⁸ (com 1,335 × 10²¹ kg, 2,0 × 10⁸) → "quase 200 milhões de vezes" (§19). Confere.
- Gota de tinta: 0,05 mL = 5 × 10⁻⁵ L; 5 × 10⁻⁵ ÷ 5.000 L = 1 × 10⁻⁸ → dose de 10⁻⁸ (§21). Confere.
- 1,3 × 10⁵⁴ ÷ 9 × 10⁵⁴ = 0,144 → "14%" (§23). Confere.
- Densidade estelar local pela própria fonte: 3.600 objetos ÷ (4/3 × π × 20³ = 33.510 pc³) = 0,107 por pc³; 10⁴ ÷ 0,107 = 93 mil (com 2.900 estrelas, 0,087 por pc³ e 115 mil) → "cem mil vezes" (§25). Aceitável.
- 580 ÷ 2,8 × 10⁵ = 0,0021 = 0,21% → "cerca de 0,2% dos candidatos iniciais" (§27). Confere.
- 10⁷ kg por ano = 10 mil toneladas por ano; 10⁷ kg × 10⁸ anos = 10¹⁵ kg (§28). Confere.
- HCN para o oceano inteiro: 0,01 mol/L × 27 g/mol × 1,335 × 10²¹ L = 3,6 × 10²⁰ g = 3,6 × 10¹⁷ kg, coerente com os "≈4 × 10¹⁷ kg" da fonte (§28, p. 26).
- 8,9 × 10¹⁰ × 1 = 89 bilhões; × 0,001 = 89 milhões (§32). Confere.
- 2 × 10¹⁰ ÷ 8,9 × 10¹⁰ = 0,22 → "perto de um quarto" (§32). Confere.
- 8,3 × 10⁹ ÷ 8,9 × 10¹⁰ = 9,3% (fonte arredonda para 10%); 1,0 × 10¹⁰ ÷ 8,9 × 10¹⁰ = 11% (§33). Confere.
- 2,1 × 10¹⁰ × 0,04 = 8,4 × 10⁸ ≈ "cerca de 9 × 10⁸" da fonte (§34). Confere.
- 5,5 × 10¹² ÷ 8,9 × 10¹⁰ = 62 → "cerca de 60 vezes" (§35; a fonte diz "a factor of ∼60", p. 21). Confere.
- 1 − e^(−0,7) = 0,50 → chance de cerca de 0,5 de a Galáxia ter tido uma fase de pequeno ponto vermelho (§40). Confere.
- 8,2 kpc × 3.261,6 anos-luz = 26.745 anos-luz → "cerca de 26.700" (§41). Confere.
- z = 2,44 → idade de cerca de 2,7 bilhões de anos (legenda da Fig. 1); 13,8 − 2,7 = 11,1 bilhões de anos de viagem da luz → "mais de 11 bilhões de anos" para a amostra (§47). Confere.
- 10⁻⁴ = 0,01%; 4 × 10⁻³ = 0,4% (§42). Confere.
- 10²⁴ moléculas × 4,98 × 10⁻²⁶ kg = 0,05 kg; 10³³ × 4,98 × 10⁻²⁶ kg = 5 × 10⁷ kg, coerente com "10⁻¹–5 × 10⁷ kg" da fonte (§42, p. 31).
- Fig02: 1 ÷ 10⁻⁸ = 10⁸ → "cerca de cem milhões de vezes abaixo". Confere.
- 0,01 mol por litro = 10⁻² M; 4 quiloparsecs = 4 mil parsecs; 60 a 460 milhões = (0,6–4,6) × 10⁸; 3% a 20% = 0,03–0,2 da metalicidade solar. Conferem.

## 6. Figuras

- fig01 (FIG. 1, p. 4): imagem conferida; oito cartões com números em azul e barras em escala logarítmica (3 × 10⁵, 580, 14, 2,2, 2,2, 0,67). A legenda dizia que o fim da cadeia era 2,2 × pabi; corrigida para indicar que a última barra e o último cartão valem 0,67 × pabi para uma galáxia como a nossa. Texto alternativo e crédito corretos. Marcador depois do §11 (o funil), e o §12 descreve o diagrama: posição correta.
- fig02 (FIG. 2, p. 12): painel A com curva pontilhada vermelha (ultravioleta, cerca de 20 anos), tracejada laranja (raios cósmicos, cerca de 0,1 milhão de anos) e cheia azul com faixa (gelo, 30 a 70 milhões de anos) e quatro barras de tempos de transporte; painel B com três distribuições (azul cheia, laranja tracejada, verde pontilhada) e a linha tracejada em D = 1. Legenda do painel B completada (item 17). Texto alternativo e crédito corretos. Marcador depois do §20 (tempo de vida das moléculas), e o §21 trata dos dois painéis: posição correta.
- fig03 (FIG. 3, p. 16): painel A com curvas tracejada (planetas temperados), pontilhada (habitáveis por mais de um bilhão de anos) e cheia escura (aptos à vida, por unidade de pabi), com faixas; painel B com quatro curvas acumuladas e idade cósmica no eixo superior. Legenda confere com a imagem e com a original; "a maioria nasce entre 0,7 e 1,3 bilhão de anos" está na p. 15 (77%). Marcador depois do §32 (escala cósmica), e o §33 trata da cronologia: posição correta.
- fig04 (FIG. 4, p. 20): painel A com linha cheia e faixa (pabi = 1), tracejada (0,1) e pontilhada (10⁻³), verticais em 15, 25 e 50 parsecs e no Centro Galáctico e horizontal tracejada em um mundo; painel B com retas azul cheia, verde tracejada e laranja pontilhada. Legenda, texto alternativo e crédito conferem. Marcador depois do §37 (onde estariam esses mundos), e o §38 descreve o gráfico: posição correta.
- fig05 (FIG. 5, p. 25): três painéis (função de luminosidade com círculos e triângulos cheios e vazios; densidade numérica com pico entre z ≈ 4,5 e 7,5 e barras cinza; densidade de orgânicos em verde com duas faixas). Legenda confere; a menção às barras cinza do catálogo, ausente, não é erro. Marcador depois do §15 (contagem dos objetos), e o §16 começa pelo painel do meio: posição correta.
- fig06 (FIG. 6, p. 30): doze barras, nove azuis e três laranja, com os valores +0,57, −0,45, +0,43, +0,22, −0,21, +0,19, +0,19, +0,16, +0,15, −0,11, +0,10 e +0,05. Legenda confere com a imagem; ventos e fusões com |r| ≤ 0,01 (p. 21). Marcador depois do §44 (correlações): posição correta.
- Créditos das seis figuras: "Crédito: Wang, Ruffini e Sonnino (2026), Astronomy Reports (aceito), arXiv:2611.41482 · CC BY 4.0", conforme a ficha da edição. Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 8 de dezembro de 2026, depois da revisão de texto, por quem não escreveu nem checou a matéria, com o PDF da v1 do arXiv ao lado.

- Numeração: os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (47 parágrafos, 6.187 palavras). A revisão de texto redistribuiu os antigos §26 e §27 em três parágrafos (supernovas e surtos de raios gama; o buraco negro central e os raios X; a soma dos riscos). Na versão final, de 48 parágrafos, os §1 a §25 mantêm o número; o antigo §26 virou o §26 e o começo do §27; o antigo §27 virou o resto do §27 e o §28; do antigo §28 em diante, some 1 (o antigo §36 é o §37 final). Nesta seção, os § são os da versão final.
- O que a revisão de texto mudou: os 48 parágrafos receberam ajustes, num total de 290 trechos alterados, e a matéria passou de 6.187 para 6.453 palavras. Houve troca de verbos de atribuição (escrevem → observam, alertam, sintetizam, adverte, anuncia, diz o estudo), troca de aproximações (cerca de → da ordem de, perto de, uns, algo como, por volta de), frases reordenadas e explicações novas para o leigo (kelvin, núcleos ativos, núcleos quentes, fosforilação, efeitos de seleção, ordem de grandeza, escala logarítmica, bioassinaturas, espaço de parâmetros, anãs marrons, nome do HWO em português, mecanismo das microlentes, linha H-alfa).
- Conferência dessas frases: os 290 trechos foram lidos lado a lado com a versão checada; cerca de 110 envolvem número, unidade, nome, data, citação, relação de causa ou grau de certeza e foram conferidos contra o PDF. Mudanças confirmadas como fiéis, entre outras: §4, hipótese publicada por Ruffini e Wang em 2026 na *The Astrophysical Journal Letters* (ref. 18); §7, citações e envelope de no máximo da ordem de 10⁷ massas solares (p. 7); §17, gás denso com só cerca de 1% da metalicidade solar (p. 8, “only ∼ 1%”, mais fiel que o “não passa de cerca de 1%” anterior); §18, núcleos quentes das Nuvens de Magalhães pobres em orgânicos (p. 8); §26 e §27, supernovas, alcance do buraco negro e raios X moles (p. 13 e 26); §29, limiar do HCN e 4 × 10¹⁷ kg (p. 14 e 26); §42, “pelo menos 6 bilhões de anos antes do Sol” (p. 19); §46, “levantamentos atuais” para “current selections” (p. 21–22); §47, Roman e microlentes (p. 22). Nove trechos tinham mudado de sentido ou ficado ambíguos e foram corrigidos:
  1. §12. Estava: “numa escala logarítmica, em que cada marca do eixo vale dez vezes a anterior”. Ficou: “em que distâncias iguais no eixo equivalem a multiplicar o valor pelo mesmo fator”. Motivo: as marcas do eixo das barras são 0,1, 1, 10², 10⁴ e 10⁶ (Fig. 1, p. 4).
  2. §13. Estava: “porque a maioria delas não tem valor preferido”. Ficou: “porque a maioria das faixas não tem valor preferido”. Motivo: o pronome podia remeter às ordens de grandeza; a fonte fala das faixas (p. 5).
  3. §19. Estava: “muitas vezes em proporção ao oxigênio maior que a do Sol” e “em moléculas quase 200 milhões de vezes mais numerosas que as de água de todos os oceanos”. Ficou: “muitas vezes com razão entre nitrogênio e oxigênio acima da do Sol” e “e a quase 200 milhões de vezes o número de moléculas de água de todos os oceanos”. Motivo: frases ambíguas; a fonte fala da razão N/O acima da solar (p. 8), e a comparação é entre números de moléculas (conta da seção 5). A nova redação também mantém o parágrafo abaixo do limite de linhas.
  4. §25. Estava: “menos de 10 mil estrelas por parsec cúbico”. Ficou: “menos de umas 10 mil”. Motivo: a revisão tirou a aproximação; a fonte escreve n ≲ 10⁴ pc⁻³ (p. 12–13).
  5. §26. Estava: “com forte formação de estrelas a partir de z ≈ 3”. Ficou: “em redshifts de cerca de 3 ou mais”. Motivo: “a partir de” podia ser lido como depois de z ≈ 3, o sentido oposto no tempo; a fonte escreve z ≳ 3 (p. 13).
  6. §27. Estava: “na linha H-alfa, uma cor vermelha característica do hidrogênio”. Ficou: “na linha H-alfa, luz vermelha emitida pelo hidrogênio”. Motivo: H-alfa é uma linha espectral, e não uma cor (contexto externo, confiança alta).
  7. §32. Estava: “A passagem final fica a cargo de pabi, porque, como admite o artigo, ‘nenhum laboratório produziu ainda um replicador autossustentável e capaz de evoluir’.” Ficou: “‘Nenhum laboratório produziu ainda um replicador autossustentável e capaz de evoluir’, admite o artigo, e a passagem final fica a cargo de pabi.” Motivo: a revisão criou uma relação de causa que a fonte não escreve; o artigo justapõe as duas afirmações (p. 14).
  8. §41. Estava: “seja porque engoliu uma galáxia que passou por ela”. Ficou: “seja porque engoliu uma galáxia que viveu essa fase”. Motivo: “passou por ela” podia ser lido como uma galáxia que atravessou a Via Láctea; a fonte diz “absorbed a galaxy that was one” (p. 18).
  9. §42. Estava: “Pela abundância desses objetos naquela época”. Ficou: “Pela abundância desses objetos na época em que o Sol nasceu”. Motivo: a frase anterior fala de z ≥ 2,4; a estimativa usa a abundância dos pequenos pontos vermelhos de baixo redshift, na época do nascimento do Sol (p. 19).
- Completude: §37, acrescentada a faixa central de 0,014 a 10 depois de “0,67 × pabi mundos” (Tabela I e p. 17). A pendência 6 dizia que o texto trazia o percentil 84, e não trazia (ver item 13 da seção 4).
- Postagem curta: conferidos todos os números (370 milhões de anos, 10⁵⁵, 100 mil a 100 milhões de massas solares, 30 de novembro, 20 mil sorteios, 9 × 10⁵⁴, 70 mil massas terrestres, 14%, 280 mil, 90% em 1 milhão de anos, 61 mil, 580, pouco mais de 0,2%, dez mil toneladas por ano, 14, uns dois, 0,001 a 1, 2,2 × pabi, 8,9 × 10¹⁰, 89 bilhões e 89 milhões, 470 milhões de anos, 0,67, 0,49, 0,065, 25 parsecs ou 81 anos-luz, 1 × 10⁻⁸), os nomes, as duas citações (resumo, p. 2, e p. 22; traduções fiéis, aspas curvas, atribuídas como “escreveram os autores no artigo”), o estágio (“aceito para publicação”) e o link do “Saiba mais”, igual ao DOI do arXiv de fonte.json. Correções: (a) “em lagoas mornas que secam e voltam a encher, como imaginou Darwin em 1871” atribuía a Darwin os ciclos de molhar e secar; ficou “em lagoas mornas, como Darwin imaginou em 1871, que secam e voltam a encher”; (b) “durante 100 milhões de anos” virou “durante no mínimo 100 milhões de anos” (a fonte escreve ≳ 10⁸ anos, p. 14); (c) “bioassinaturas” não estava explicada; “não prevê sinal de vida ao alcance delas” virou “não prevê esses sinais de vida ao alcance delas”.
- Kit e metadados: título SEO, alternativos, linha fina, meta-descrição, slug, palavra-chave e secundárias (todas presentes no texto da postagem), chamada, manchete, os três parágrafos do meta-texto, hashtags e briefing (posições antes dos parágrafos 1, 8 e 16 da postagem, conferidas) sem erro de fato; nenhuma alteração de conteúdo. tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição. Contagens regravadas com os números do validador: seo.contagem_palavras de 825 para 827 (contagem_paragrafos segue 18) e estimativa_palavras de 6453 para 6471. fonte.json tem veiculo_curto e licenca_curta publicáveis; os seis créditos trazem autores, ano, veículo com estágio (aceito), arXiv e licença; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina ou anotação de trabalho.
- Alterado por último sem nova conferência: nada. As correções desta rodada foram feitas com o PDF aberto, e os seis validadores rodaram depois da última delas.

Estado final: reportagem com 6.471 palavras, 48 parágrafos e 6 figuras; postagem com 827 palavras e 18 parágrafos no corpo, 849 palavras contando intertítulo (4), linha da revista (15) e “Saiba mais” (3); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
