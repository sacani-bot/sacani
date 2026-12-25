# VERIFICAÇÃO — matéria 01 (a expedição da URI à fossa de Kermadec e a renovação do oxigênio no fundo do oceano) · edição de 23 de dezembro de 2026

Checagem feita em 24 de dezembro de 2026 contra o texto e as legendas da notícia original da Graduate School of Oceanography (GSO) da University of Rhode Island (URI), de 17 de dezembro de 2026, contra a republicação do Astrobiology.com, de 23 de dezembro de 2026, contra as sete fotos originais e contra as páginas de apoio da apuração (University of Hawaiʻi News de 2014, 2017 e 2024; páginas do Ocean Exploration Cooperative Institute de 2023 sobre o HWCP e o DAP; notícia da GSO de 2022; Ebser et al., 2018, Nature Communications; Cho et al., 2022, Frontiers in Marine Science). A fonte principal é uma página só: "p. 1" é essa página; [URI §N] é o N-ésimo parágrafo do corpo, contado a partir de "University of Rhode Island Graduate School of Oceanography (GSO) researchers recently returned…", e [URI LN] é a legenda da N-ésima foto, na ordem da página. Na matéria, "§N" é o N-ésimo parágrafo de texto (os marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 250 afirmações (números, unidades, datas, nomes, cargos, instituições, instrumentos, relações de causa e efeito e os 35 trechos entre aspas, 19 de falas de pessoas e 16 de documentos), parágrafo por parágrafo, nos 44 parágrafos.
- figuras.json: cerca de 45 afirmações (7 legendas comparadas com a legenda original e com a imagem, 7 textos alternativos, 7 créditos).
- editorial.json e fonte.json: cerca de 55 afirmações (título, linha fina, chamada para redes, cartola, 10 fontes listadas com título, data e endereço, metadados de autoria, datas, estágio, licença e financiamento).
- Total: cerca de 350 afirmações.
- Saldo: 6 erros ou imprecisões corrigidos (um deles numa legenda e um numa legenda e no texto), 1 suavização, 4 acréscimos de completude, nenhum contexto externo novo, 1 correção de metadado. Nenhum trecho entre aspas estava errado: todos são traduções fiéis de frases existentes na fonte ou nas páginas de apoio, sem condição suprimida.
- Validadores, depois das correções: `validar.py materia --mergulho-literal` APROVADO (5.479 palavras, 44 parágrafos, 7 figuras no texto, nenhum parágrafo acima de 160 palavras nem abaixo de 94); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (7 figuras); `validar.py fonte` APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §27 (instalação de carbono-14 da WHOI). Estava: "As amostras irão à WHOI, que abriga, segundo a GSO, uma instalação nacional de medição de carbono-14. É a NOSAMS, que a notícia não nomeia e que conta os átomos num acelerador em vez de esperar pelos decaimentos." Ficou: "As amostras irão à WHOI, que abriga, segundo a GSO, uma instalação nacional de medição de carbono-14, que a notícia não nomeia. Em geral, lembra o artigo de 2018, contar os átomos num acelerador, em vez de esperar pelos decaimentos, reduziu muito as amostras necessárias para datar com carbono-14." Motivo: o texto da URI só diz "a national facility for measuring carbon-14" (p. 1, [URI §23]); a identificação com a NOSAMS veio de um resumo de busca, sem página aberta, e a ficha de apuração da coordenação a classifica como não confirmada. A técnica de contar átomos num acelerador ficou como explicação geral, com respaldo em Ebser et al. (2018): "atom counting by accelerator mass spectrometry (AMS) dramatically reduced sample-size requirements for 14C dating".
2. §1 (abertura). Estava: "aparece a armação que esteve pousada no fundo de um dos vales submarinos mais profundos do planeta, perto de 10 quilômetros abaixo da quilha do navio que agora manobra para recolhê-la." Ficou: "aparece a armação que acaba de voltar das profundezas de um dos vales submarinos mais profundos do planeta, onde o mesmo robô chegou muitas vezes a quase 10 quilômetros abaixo da quilha do navio que vai recolhê-la." Motivo: a cena descreve a foto do DAP boiando, cuja legenda diz só "returns to the surface after a deep-sea dive" (p. 1, [URI L6]); a fonte não dá a profundidade daquela descida nem diz que, naquela vez, o robô pousou no fundo, e a foto não mostra o navio manobrando. O que a fonte sustenta é que muitas das 42 descidas foram "to nearly 10,000 meters" (p. 1, [URI §15]).
3. §32 (estudantes de primeira viagem). Estava: "Para quatro estudantes que estavam no *Thompson*, a viagem a Kermadec foi a primeira expedição de pesquisa da vida. O texto só nomeia uma delas." Ficou: "… O texto só nomeia um desses estudantes." Motivo: a fonte fala em "four students aboard the Thompson" sem dizer o gênero (p. 1, [URI §17]); "uma delas" fazia supor que os quatro eram mulheres. Só Megan Schwinden é nomeada ([URI §18]).
4. §36 e legenda da fig05 (coleta nos galões). Estava, no texto: "Nas fotos da coleta, Kern e Schwinden enchem galões brancos com a água que desce das garrafas"; na legenda: "Victor Kern e Megan Schwinden enchem galões com a água trazida pelas garrafas de coleta, no convés do navio." Ficou, no texto: "Nas fotos da coleta, Kern e Schwinden aparecem junto aos galões brancos que recebem a água das garrafas"; na legenda: "Victor Kern e Megan Schwinden coletam amostras de água no convés do navio: os galões brancos recebem a água que desce das garrafas de coleta." Motivo: a legenda original diz "collect water samples" (p. 1, [URI L5]); na foto, só a mulher agachada está junto aos galões, e o rapaz em primeiro plano posa para a câmera.
5. §27 (limitações do carbono-14). Estava: "Um artigo de 2018 aponta limitações do método, como a química complexa do carbono no oceano e uma meia-vida longa para a escala da ventilação". Ficou: "Um artigo de 2018 aponta limitações do método, como a dinâmica complexa do carbono no oceano, o equilíbrio lento entre o ar e o mar e uma meia-vida longa para a escala da ventilação". Motivo: Ebser et al. (2018) dizem "complex carbon dynamics, long air–sea equilibration time and long half-life compared to ocean ventilation"; a tradução ficou mais fiel e o item omitido entrou.
6. Legenda da fig03. Estava: "A foto, publicada só na página da universidade, mostra lado a lado os dois instrumentos levados à fossa de Kermadec." Ficou: "… mostra lado a lado os dois perfiladores levados à fossa de Kermadec." Motivo: o CTD também foi usado na expedição (p. 1, [URI §9]); "os dois instrumentos" sugeria que HWCP e DAP eram os únicos.

### Suavização

7. §44 (fecho). Estava: "Medidos com paciência, eles vão dizer se o fundo da fossa de Kermadec troca a sua água em anos, décadas ou séculos". Ficou: "Medidos com paciência, eles devem ajudar a dizer se o fundo da fossa de Kermadec troca a sua água em anos, décadas ou séculos". Motivo: a fonte diz que os dados de radiotraçadores servirão para "answer the core questions of trench ventilation" (p. 1, [URI §24]) e Kelly fala em "months to years of careful analysis" antes de considerar a viagem um sucesso ([URI §22]); não há garantia de resposta.

### Completude

8. §2 (linha fina). Acrescentado: "A linha fina fala em módulos autônomos de fundo e radiotraçadores químicos para estudar a ventilação de um dos ambientes mais extremos e menos explorados do mundo." Motivo: a linha fina da URI ("autonomous landers and chemical radiotracers to study ventilation in one of world's most extreme and underexplored environments", p. 1) não estava na matéria.
9. §15 (o que o HWCP mede, segundo o projeto). Estava: "…o oxigênio dissolvido e a velocidade horizontal da corrente, grava vídeo…". Ficou: "…o oxigênio dissolvido, a velocidade horizontal da corrente e o eco acústico de organismos na água, grava vídeo…". Motivo: a página do OECI de 2023 lista também "200 kHz bioacoustics backscatter"; a lista estava incompleta.
10. §20 (o DAP no fundo). Estava: "…o descreve como projetado para 11 quilômetros e montado em torno de uma roseta de CTD da marca Sea-Bird." Ficou: "…o descreve como projetado para 11 quilômetros, montado em torno de uma roseta de CTD da marca Sea-Bird e capaz de ficar pousado no fundo por dias seguidos." Motivo: a página do OECI de 2023 diz "while resting on the bottom for days at a time".
11. §31 (rádio-228 no oceano profundo). Estava: "No oceano profundo, o rádio-228 aparece em níveis extremamente baixos, o que torna a medição trabalhosa." Ficou: "No oceano profundo, o rádio-228 aparece em níveis extremamente baixos, e o mesmo artigo lembra que perfis confiáveis na água profunda exigem amostras de mais de mil litros." Motivo: Cho et al. (2022): "a sample volume of >1000 L for deep water is required to obtain reliable vertical profiles"; dado concreto do dossiê que faltava.

### Contexto externo acrescentado

Nenhum. Os acréscimos acima vêm da fonte principal ou das páginas de apoio já citadas na matéria.

### Metadados

12. editorial.json, estimativa_palavras. Estava: 5394. Ficou: 5479. Motivo: número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, coerente com as matérias anteriores do Space Today ou confirmado nas páginas de apoio):

- Everest com 8.849 m (§4), usado só na conta da reportagem.
- Pressão crescendo cerca de uma atmosfera a cada 10 metros (§4), a mesma regra da matéria de 16 de dezembro; coerente com as 15 mil libras por polegada quadrada da UH em 2014.
- Fossas como vales de subducção; em Kermadec, a placa do Pacífico desce sob a placa Australiana, e a dorsal de Kermadec é a borda soerguida e vulcânica da Australiana (§5). Confirmado por busca na web (resumo do Te Ara, a enciclopédia da Nova Zelândia, e do verbete da Wikipédia); algumas fontes chamam a placa de cima de Indo-Australiana ou falam numa microplaca de Kermadec, sem mudar a geometria.
- Origem do nome hadal (Hades); zona hadal quase só no interior das fossas; Fossa das Marianas perto de 11 mil metros (§5), como na matéria de 16 de dezembro.
- No escuro não há fotossíntese; o oxigênio do fundo chega dissolvido, de cima; animais e sobretudo micróbios o consomem ao decompor a neve marinha (§6).
- Formação da água antártica de fundo: resfriamento, sal expulso pelo gelo marinho, afundamento; água fria dissolve mais gás (§7); o oceano Austral circunda a Antártida, onde se forma a água mais densa do planeta (§17).
- Ondas internas entre camadas de densidades diferentes, que podem ter dezenas de metros, geradas também pelas marés sobre o relevo e que quebram contra cordilheiras submarinas (§9).
- Definição de oceanografia física (§11); explicação do CTD, da roseta de garrafas e do cabo do CTD tradicional (§18, §19), como na matéria de 18 de dezembro.
- Princípio do lastro (§20); meia-vida independente de temperatura e pressão (§26); carbono-14 e argônio-39 formados na atmosfera (§27, §28); DNA ambiental (§25); respiração liberando gás carbônico e nutrientes (§37); salinidade e temperatura definindo a densidade (§36).
- Descrições de NSF, NOAA e do Escritório de Resposta e Restauração (derramamentos de óleo e produtos químicos e recuperação de áreas atingidas), WHOI, Scripps (Universidade da Califórnia em San Diego) e AGU (§10, §12, §33, §36).
- Fossa de Porto Rico no Atlântico (§12).
- Europa e Encélado com oceanos sob a casca de gelo; sonda Europa Clipper, da NASA, lançada em outubro de 2024, com chegada a Júpiter prevista para 2030 (§42); Keith Cowing como editor do Astrobiology.com (confere com a assinatura do post).

Confiança média (confirmado só por resumos de busca, sem página aberta, ou raciocínio geral sem fonte específica):

- A principal entrada de água profunda de origem antártica no Pacífico é uma corrente de fundo que segue para o norte a leste da Nova Zelândia, ao longo das dorsais de Tonga e de Kermadec (§17). Confirmado por busca na web (resumos de trabalhos no repositório da NOAA, no repositório público da NSF e numa página do NIWA, da Nova Zelândia); usado de forma qualitativa, sem números de transporte.
- Descer um instrumento ao fundo de Kermadec exige mais de 10 quilômetros de cabo, que precisa aguentar o próprio peso, o da carga e os solavancos do navio, e poucos navios dispõem de cabos assim (§19). Raciocínio de engenharia geral; o equipamento do *Thompson* não foi conferido.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a geologia da fossa (§5, Te Ara) e a corrente de fundo para o norte ao longo das dorsais de Tonga e de Kermadec (§17); as páginas não foram abertas.
2. Instalação de carbono-14 da WHOI: o nome (NOSAMS) foi retirado do texto por não estar confirmado em página aberta (whoi.edu não está liberado). Se o editor confirmar, pode voltar como "a instalação nacional de espectrometria de massa com acelerador da WHOI", sem atribuir o nome à URI.
3. Valores lidos em gráficos: nenhum. Descrições tiradas das fotos, não do texto: o Sol baixo e a Lua (fig02, fig03), a bandeirinha e a parte submersa do DAP (fig06, §1), os galões brancos (fig02, fig04, fig05), o monitor com um mapa (fig07, §32), o HWCP como o instrumento amarelo deitado (fig03, §14, coerente com a legenda "at left"). Na foto da fig06 as garrafas cinzentas não aparecem; o §1 as menciona com base nas outras fotos.
4. Inconsistências da fonte, registradas e não resolvidas em silêncio: 32.962 pés na URI e 32.963 pés na UH (2014) para os mesmos 10.047 m (a matéria usa os metros); "six miles deep" para uma fossa de cerca de 6,24 milhas; Smith diz que a profundidade da fossa é "almost" a distância de seis milhas entre os campi, mas os 10.047 m da fossa são um pouco mais que as seis milhas (9,66 km), de modo que o "quase" está invertido (a matéria traduz a fala como está e dá a conta); "Tim Burbank" no texto e "Timothy Burbank" nos créditos; "Art Spivack" na legenda e "Arthur Spivack" no texto; "University of Hawaiʻi" e "University of Hawaii"; Kern como "visiting student researcher" e como "visiting environmental physicist"; Megan Schwinden fotografada e autora das fotos de coleta; "landers" no plural e "the lander" para o DAP; "a month of nonstop operation" para uma expedição de 43 dias; zona hadal abaixo de 6.000 m (URI) e "deeper than 6500m" (OECI, ao dizer onde quase nada se sabe); a alegação de "first physical oceanography survey" ao lado do registro do OECI de "a handful of moored and hydrographic measurements" (a matéria atribui a alegação e registra a ressalva no §11); o amostrador de 11 garrafas do HWCP (OECI) e a frase de que o DAP coletou toda a água abaixo de 6.000 m (nada foi deduzido); o erro "would-" e os restos de nome de arquivo nas legendas são do Astrobiology.com, não da URI.
5. Estágio de publicação: notícia institucional sobre uma expedição concluída, sem artigo e sem resultados; as análises levarão "months to years". Qualquer resultado futuro (idade da água, taxa de ventilação, difusividade) não está na matéria e exigirá atualização.
6. Licença e direitos das figuras: nenhuma das sete fotos tem licença aberta; entram como reprodução jornalística com crédito. A foto do grupo é de Stanley Lio, da University of Hawaiʻi, publicada pela URI como cortesia.
7. Inferências da redação, sinalizadas no texto ou de baixo risco: as "deep underwater waves" da URI tratadas como ondas internas (§9); a consequência de tempos de residência curtos ou longos para a margem de oxigênio (§16); a leitura sobre espécies compartilhadas entre fossas e circulação da água, marcada no texto como da reportagem (§38); a ligação entre a renovação da água e o tempo que o carbono fica longe da atmosfera (§41); a ponte com a astrobiologia, marcada como da reportagem e não da URI (§42, §43); "pelo relógio de bordo" para os turnos, porque a fonte não dá o fuso (§21); "mais de uma descida por dia, em média", condicionada a tomar "um mês" ao pé da letra (§22); a cena de abertura, que junta a foto do DAP boiando com a profundidade de outras descidas (§1).
8. Endereços que não abriram ou não foram tentados (registro da apuração, sem nova tentativa nesta checagem): a notícia de 2022 da URI News sobre o perfilador (www.uri.edu, recusada pelo proxy); o DOI dado por uma busca para o artigo técnico do DAP, que não resolve; a segunda busca no Crossref (limite de pedidos); os hosts não liberados whoi.edu, par.nsf.gov, journals.ametsoc.org, oceannews.com, nsf.gov, washington.edu, uni-heidelberg.de e soest.hawaii.edu.
9. Não confirmado e mantido fora da matéria: datas, porto e número do cruzeiro; operador do navio; número do projeto da NSF; método de Kern para o argônio-39; isótopos de rádio a medir; o que o HWCP mediu em Kermadec; idade da água de Porto Rico; profundidade máxima atingida pelo DAP.
10. Versão conferida: a página original da URI e a republicação do Astrobiology.com nas cópias salvas em 24 de dezembro de 2026; as fotos na maior resolução oferecida pela página da URI.

## 5. Contas refeitas

- 10.047 m em pés: 10.047 ÷ 0,3048 = 32.962,6 pés. A URI dá 32.962 (truncado); a UH, 32.963 (arredondado).
- 10.047 m em milhas: 10.047 ÷ 1.609,344 = 6,243 milhas, "cerca de 6,2 milhas" (§24). Confere.
- Seis milhas em quilômetros: 6 × 1,609344 = 9,656 km, "cerca de 9,7 quilômetros" (§24). Confere.
- Everest no fundo da fossa: 10.047 − 8.849 = 1.198 m, "perto de 1,2 quilômetro abaixo das ondas" (§4). Confere.
- Pressão no fundo: 15.000 psi × 6.894,76 Pa/psi = 103,4 MPa; 103,4 MPa ÷ 101.325 Pa/atm = 1.020,7 atm, "algo como mil atmosferas" (§4). Confere. Pela regra de uma atmosfera a cada 10 m: 10.047 ÷ 10 = 1.004,7 atm, mais 1 atm de superfície, cerca de 1.006 atm, coerente.
- Peso sobre um centímetro quadrado: 103,4 MPa = 103,4 milhões de N/m² = 10.342 N/cm²; 10.342 ÷ 9,80665 = 1.054,6 kgf/cm², "pouco mais de uma tonelada sobre cada centímetro quadrado" (§4). Confere. A comparação com um carro pequeno (cerca de uma tonelada) sobre a unha de um dedo (cerca de 1 cm²) é coerente.
- Descidas por dia: 42 ÷ 30 dias = 1,4 por dia, "mais de uma descida por dia, em média", se o "mês" de Burbank for tomado ao pé da letra (§22). Confere com a condição do texto; sobre os 43 dias da expedição inteira, daria 42 ÷ 43 = 0,98 por dia.
- 420 dias: 420 − 365 = 55 dias; 420 ÷ 30,44 = 13,8 meses, "cerca de um ano e dois meses" (§32). Confere.
- Raridade do argônio-39: 1 ÷ (8 × 10⁻¹⁶) = 1,25 × 10¹⁵, "um átomo para cada 1,25 quatrilhão" (§28). Confere.
- Volume de água para o argônio-39: de cerca de 1.000 litros para 5 litros (Ebser et al., 2018), redução de 200 vezes (a matéria dá os dois números, sem a razão).
- Prova de 10 km: 10.047 m equivalem a 10,05 km, "uma prova de rua de 10 quilômetros" (§24). Confere como comparação aproximada.
- Meias-vidas citadas: carbono-14, 5.730 anos; rádio-228, 5,75 anos; rádio-226, 1.622 anos (Cho et al., 2022); argônio-39, 269 anos (Ebser et al., 2018). Conferem.

## 6. Figuras

- fig01 (foto do grupo; marcador depois do §3, que apresenta a equipe e o DAP): legenda confere com a original (navio, Pacífico Sul, nordeste da Ilha Norte, ordem da esquerda para a direita); o equipamento atrás do grupo é o mesmo das fotos do DAP (flutuador amarelo octogonal, roseta de garrafas cinzentas com a marca Sea-Bird); nenhuma posição atribuída além da ordem da legenda; crédito de Stanley Lio/University of Hawaiʻi, cortesia, via URI. Sem correção.
- fig02 (DAP de dia e de noite; marcador depois do §21, que trata dos turnos): dois painéis, à esquerda com o Sol baixo e uma bandeirola, à direita à noite, com a Lua, uma pessoa de colete laranja e outra na escada; legenda e turnos (15h às 3h e 3h às 15h) conferem; crédito Timothy Burbank/URI. Sem correção.
- fig03 (convés com o HWCP e o DAP; marcador depois do §13 e antes do §14, que descreve a foto): à esquerda, três pessoas junto a um instrumento amarelo deitado; à direita, o DAP de pé, com duas pessoas; Sol baixo no horizonte, sem dizer se é manhã ou tarde; ninguém identificado dentro dos grupos; a legenda não diz que o HWCP mediu ou coletou algo. Corrigido "os dois instrumentos" para "os dois perfiladores" (item 6). Crédito Megan Schwinden/URI.
- fig04 (Kern e Schwinden na coleta; marcador depois do §29, que fala de Kern e das fotos de coleta): Kern à esquerda, de casaco verde e colete laranja, como diz a legenda original; as outras pessoas ao fundo não foram identificadas; a frase de que toda a água abaixo de 6.000 m veio do DAP está atribuída à universidade. Sem correção.
- fig05 (Kern e Schwinden com os galões; marcador depois do §36, que trata da divisão das amostras): legenda corrigida para o que a original diz e a foto mostra (item 4). Crédito Megan Schwinden/URI.
- fig06 (DAP boiando; marcador depois do §23, que trata da recuperação, e cena do §1): flutuador amarelo octogonal com bandeirinha, parte submersa visível sob a água; legenda e rotina do turno conferem; deixa claro que é um robô sem tripulação e que o "mergulho" é a descida do robô. Sem correção.
- fig07 (Spivack e Smith; marcador depois do §32, que trata das gerações a bordo): Spivack à esquerda, Smith à direita, num laboratório de bordo, com um monitor com mapa acima deles; 420 dias e quatro estudantes de primeira viagem conferem. Sem correção.
- Nenhuma legenda cita figura da fonte pelo número; os créditos seguem o formato da ficha (autor, instituição, ano, direitos reservados, reprodução jornalística com crédito). A ordem dos marcadores no texto (fig01, fig03, fig02, fig06, fig04, fig07, fig05) segue o assunto dos parágrafos; figuras.json mantém a ordem da página da URI. Nenhuma imagem do Astrobiology.com foi usada.

## 7. Rodadas finais

### 7.1. Numeração e contagens

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.479 palavras, 44 parágrafos, 7 figuras). A revisão de texto não juntou nem dividiu parágrafos nem moveu marcadores de figura: os 44 parágrafos e as 7 figuras continuam na mesma ordem, e a numeração das seções anteriores vale para a versão final. O que mudou foi o número de palavras (5.584 na versão final).

### 7.2. O que a revisão de texto mudou e a conferência dessas frases

A revisão reescreveu trechos de 43 dos 44 parágrafos (só o §34, a fala de Schwinden, ficou intacto), quase sempre troca de palavras e ordem de frases. Diff parágrafo a parágrafo entre a versão conferida e a final; cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra o texto da URI e as páginas de apoio.

Explicações acrescentadas pela revisão, conferidas e mantidas: radiotraçadores como "marcadores radioativos" e ventilação como "a renovação da água" (§2); tradução de HADES, "estudos de ecossistemas hadais" (§10); definição de oceanografia física integrada à frase sobre os poucos precedentes, sem mudar o sentido da ressalva do OECI ("only a handful of moored and hydrographic measurements") (§11); definição de coluna d'água e de perfilador (§14); radionuclídeos e tempo de residência explicados, com o "suggesting" do OECI mantido no condicional ("indicariam") (§16); sigla do CTD na primeira menção (§18); definição de isótopo (§26); a NOAA por extenso (§33).

Números e contas reescritos, conferidos: "aproximadamente 10.047 metros" (§4, "roughly"); 15 mil libras por polegada quadrada "na casa das" (§4, "about", UH 2014); "a quase 10.000 metros" (§3); "uns 9,7 quilômetros" e "perto de 6,2 milhas" (§24); "uns 5 quilômetros" da passagem de Samoa (§15, UH 2017: "~5km deep"); "o equivalente a quase um ano e dois meses" para 420 dias (§32; um ano e dois meses dão cerca de 424 dias, então "quase" está certo); "a conta dá mais de uma descida por dia", ainda condicionada ao "mês" de Burbank (§22); "aproximadamente mil amostras" de DNA ambiental (§40, "roughly 1,000"). A revisão tirou "pelas contas da reportagem" do §22 e do §32, mas as duas frases continuam marcadas como conta ("a conta dá", "o equivalente a"); no §28 a marca ficou "numa conta feita pela reportagem a partir do artigo".

Citações e atribuições reescritas, conferidas: a fala de D'Hondt sobre a divisão do trabalho, agora introduzida por "o desenho do projeto previa" (§13, fiel a "We built the collaborative proposal for..."); a de Kelly, com "O termo, explica a notícia, designa a mistura turbulenta..." (§30, fiel a "referring to the turbulent mixing that drives deep-ocean circulation"); a frase de Shank de 2014, reescrita como "destino final da maior parte do carbono e de outras substâncias químicas sequestradas no oceano" (§41, fiel a "the final location of where most of the carbon and other chemicals get sequestered in our ocean"); a do artigo de 2018 sobre a ventilação (§41) e o argônio-39 como "o traçador ideal" (§28); "workhorse" traduzido como "burro de carga", "na expressão da notícia" (§19); "Kern, à esquerda, e Megan Schwinden recolhem a água" (§29, como a legenda original, "Victor Kern (left) and Megan Schwinden"); "Assinavam com ele, como coinvestigadores principais" (§12, "alongside co-principal investigators"); Schwinden no "mestrado profissional on-line" (§33). Grau de certeza: no §16, "seria reposto" virou "é reposto" dentro de uma condicional ("Se a água ... for trocada em poucos anos"); a frase continua hipotética e a inferência já consta da pendência 7. No §42, o acréscimo "para estudar Europa de perto" sobre a Europa Clipper é contexto consolidado.

Três frases mudaram de sentido na revisão e foram corrigidas nesta rodada:

1. §7. Estava (depois da revisão): "correntes antárticas frias que fluem por toda a extensão da fossa". Ficou: "correntes antárticas frias que correm ao longo da fossa". Motivo: a fonte diz "cold Antarctic currents flowing along its length" (p. 1, [URI §2]); "por toda a extensão" afirmava mais do que o texto (a versão conferida dizia "ao longo do seu comprimento").
2. §15. Estava: "Essa passagem, a uns 5 quilômetros de profundidade, é o principal caminho da água antártica de fundo rumo ao Pacífico Norte." Ficou: "Segundo a mesma página, essa passagem, a uns 5 quilômetros de profundidade, é o principal caminho...". Motivo: ao separar a frase, a revisão tirou a atribuição; o dado é da descrição de Carter na página da UH de 2017 ("the ~5km deep Samoan Passage, the primary flow pathway of Antarctic Bottom Water into the North Pacific").
3. §20. Estava: "Afunda porque, carregado, pesa mais do que a água que desloca. Livre da carga, sobe sozinho". Ficou: "Afunda porque, com os pesos, fica mais pesado do que a água que desloca. Livre deles, sobe sozinho". Motivo: "carga" sugeria que o robô solta o que carrega (as garrafas com as amostras); a fonte diz que ele "drops weights to return to the surface" (p. 1, [URI §13]), e a versão conferida falava nos pesos.

### 7.3. Auditoria da postagem curta e do kit

post-blog.md: conferidos contra a matéria e a fonte os números (42 descidas, quase 10.000 m, 10.047 m, 6.000 m, 8.849 m e 1,2 km pela conta da reportagem, 43 dias, 12 horas, 5.730 e 269 anos, cerca de 1.000 amostras), os nomes e cargos, as datas (17 e 23 de dezembro), as duas falas (Smith e Burbank, inteiras, entre aspas curvas, "no comunicado da URI") e o estágio (expedição concluída, nenhum resultado divulgado, "de meses a anos de análise"). A descrição da fossa como "estrada submarina" está atribuída à GSO, com a ressalva de que o texto não diz se vem dos dados da viagem; a hipótese de Smith aparece como hipótese; a alegação do "primeiro levantamento de oceanografia física" está atribuída; a ponte com Europa e Encélado não é atribuída à URI. Sem linha da revista (não há artigo). Aspas e apóstrofos curvos; "Saiba mais" igual a url_principal de fonte.json; palavra-chave e as quatro secundárias presentes. Correções:

4. §4 da postagem. Estava: "foi paga pela Fundação Nacional de Ciência (NSF)". Ficou: "foi financiada pela...". Motivo: "National Science Foundation-funded cruise"; financiamento de pesquisa, não pagamento.
5. §10 da postagem. Estava: "trouxe todas as amostras colhidas abaixo de 6.000 metros". Ficou: "trouxe toda a água colhida abaixo de 6.000 metros". Motivo: a fonte fala em "every water sample retrieved below 6,000 meters"; a frase ficou restrita à água, com o mesmo número de palavras.

kit.json: título SEO (72 caracteres, palavra-chave no começo, analogia entre aspas simples retas, como pede o formato do blog), alternativos (66 e 66), linha fina, meta-descrição (147 caracteres), chamada, manchete, os três parágrafos do meta-texto, hashtags e as três cenas do briefing (posições "antes do parágrafo 1, 7 e 15" iguais às de [IMAGEM n]; nenhuma copia foto real nem mostra pessoa identificável) conferidos. Nenhuma promessa maior que a fonte: "para descobrir" e "para entender" falam do objetivo, e linha fina e meta-texto dizem que as respostas levarão de meses a anos. Sem correção.

editorial.json: título, linha fina, chamada para redes e cartola conferidos, sem correção. Correção de metadado:

6. editorial.json, fontes[3].titulo. Estava: "Exploring the ocean's deepest zone…" (apóstrofo reto). Ficou: "Exploring the ocean’s deepest zone…", como no título da página da UH.

### 7.4. Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição. estimativa_palavras atualizada de 5.580 para 5.584 (correção 7 desta rodada), igual ao validador; seo.contagem_palavras/contagem_paragrafos = 829/18, iguais ao validador (as correções 4 e 5 não mudaram a contagem). fonte.json traz veiculo_curto ("URI · notícia institucional") e licenca_curta ("Direitos reservados (URI); reprodução jornalística com crédito") publicáveis, com url_principal, url_astrobiology e as duas datas como na ficha. Os sete créditos têm autor, instituição, ano e licença (direitos reservados, reprodução jornalística com crédito); nenhuma legenda cita figura da fonte pelo número. Nenhum arquivo da pasta (textos, JSON e os PNG, sem metadados de texto) traz caminho de máquina, endereço de e-mail ou anotação de trabalho.

7. editorial.json, estimativa_palavras. Estava: 5580. Ficou: 5584. Motivo: número do validador depois das correções 1 a 3.

### 7.5. Pendências

Nenhuma pendência nova; a seção 4 continua valendo como está.

### 7.6. Alterado por último sem nova conferência

As sete correções desta rodada foram feitas na auditoria final e conferidas pelo próprio auditor contra a fonte, sem nova checagem independente. Nada mudou depois delas.

Estado final: reportagem com 5.584 palavras, 44 parágrafos e 7 figuras; corpo da postagem com 829 palavras em 18 parágrafos; total da postagem contando tudo o que o editor cola, 836 palavras (corpo 829, intertítulo 4, "Saiba mais" com o endereço 3; sem linha da revista); validadores: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, com 0 erro e 0 aviso cada (opções --mergulho-literal e --sem-artigo).
