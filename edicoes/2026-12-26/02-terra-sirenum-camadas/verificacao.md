# VERIFICAÇÃO — matéria 02 (camadas expostas por uma cratera dentro de outra, em Terra Sirenum, Marte) · edição de 26 de dezembro de 2026

Checagem feita em 27 de dezembro de 2026, contra a legenda da imagem do dia da HiRISE (“Ancient Layers Exposed by a Crater within a Crater”, HiPOD de 29 de outubro de 2026, assinada por James Wray), a página técnica da observação ESP_092552_1420, o post do Astrobiology.com de 26 de dezembro de 2026 e as páginas de apoio: equipe da HiRISE (“About Us”), catálogo de legendas da HiRISE, guia dos produtos de cor de McEwen e Eliason (2007), páginas da NASA sobre a missão MRO, os instrumentos da MRO, a 100.000ª imagem da HiRISE, o desligamento do CRISM (2023) e a cratera Gale, NASA Photojournal PIA21767, PIA24861 e PIA09027, páginas das missões Spirit, Opportunity, Curiosity e Perseverance e registros do Crossref. A fonte tem uma página só: “p. 1” é a legenda da HiPOD com sua nota técnica; “obs.” é a página técnica da observação, que reproduz a legenda com a assinatura de Wray e traz os dados da foto; as páginas de apoio são citadas pelo nome. “§N” é o parágrafo N da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 260 afirmações conferidas (números, unidades, datas, dias da semana, nomes, cargos, instituições, citações, comparações, conversões e relações de causa e efeito), em 44 parágrafos.
- figuras.json: cerca de 35 (legendas, textos alternativos, créditos, datas, orientação, comparação com as quatro imagens).
- editorial.json: cerca de 30 (título, linha fina, chamada, tags, fontes).
- fonte.json: cerca de 25 (títulos, endereços, datas, autoria, veículo, licença, observações).
- Total aproximado: 350 afirmações.
- Saldo: 7 erros ou imprecisões corrigidos na matéria; 2 suavizações; nenhum acréscimo de completude (nenhum dado concreto da fonte faltava); 1 contexto externo acrescentado (desligamento do CRISM, dentro do item 3); 4 ajustes de metadados em editorial.json. Nenhuma correção em figuras.json e fonte.json; nenhum marcador de figura movido.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.653 palavras, 44 parágrafos, 4 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO (estimativa_palavras regravada em 5.653); `validar.py figuras` APROVADO (4 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §2. Estava: “mas a página técnica da observação, para onde a própria legenda manda o leitor, termina com a linha de assinatura”. Ficou: “mas a página técnica da observação, para onde a nota da imagem do dia manda o leitor, traz no fim da legenda a linha de assinatura”. Motivo: quem remete à página da observação é a nota final da HiPOD (“For full observation details, visit the ID link”), não as seis frases de Wray; e a página não termina com a assinatura, que fecha a legenda e é seguida pelos dados técnicos. Fontes: p. 1; obs.
2. §27. Estava: “valor que a imagem do dia arredonda para 251”. Ficou: “valor que a imagem do dia registra como 251”. Motivo: 251,9 arredondado dá 252; a HiPOD dá “251 km”, valor truncado. Fontes: p. 1 (“altitude: 251 km (155.62 mi)”); obs. (“251.9 km (156.6 miles)”).
3. §39. Estava: “Segundo a NASA, ele mapeia a superfície em escalas de 18 metros a partir de 300 quilômetros de altitude.” Ficou: “Segundo a NASA, ele mapeava a superfície em escalas de 18 metros a partir de 300 quilômetros de altitude, até ser desligado em 3 de abril de 2023, depois de 17 anos revelando minerais como argilas, hematita e sulfatos pelo planeta.” Motivo: o presente vinha da página de instrumentos, de 2024, que não foi atualizada; a NASA desligou o CRISM em 3 de abril de 2023. Fontes: página de instrumentos da MRO (“map them at scales as small as 60 feet (18 meters) across, from an altitude of 186 miles (300 kilometers)”); nota da NASA de 25 de abril de 2023 (“NASA switched off one of its oldest instruments studying Mars on April 3”; “revealed minerals such as clays, hematite [...] and sulfates across the Red Planet’s surface for 17 years”).
4. §21. Estava: “e a terceira faixa cai quase toda fora do que vemos”. Ficou: “e a terceira faixa cai inteira fora do que vemos”. Motivo: a faixa do infravermelho próximo vai de 800 a 1.000 nanômetros e fica toda fora da faixa visível de 400 a 700 nanômetros citada na mesma frase. Fonte: página de instrumentos da MRO (“800 to 1000 nanometers (near infrared)”).
5. §34. Estava: “com estimativas que vão de 3,5 a 3,8 bilhões”. Ficou: “com estimativas que vão de cerca de 3,5 a 3,7 bilhões”. Motivo: o limite de 3,8 bilhões não foi confirmado; os resumos de busca dão 3,7 bilhões (Wikipédia) e de 3,5 a 3,7 bilhões (relatório das Academias Nacionais dos EUA de 2003, com as cronologias de Hartmann e Neukum). Contexto externo; ver pendência 1.
6. §38. Estava: “as camadas de baixo aparecem deslocadas por uma falha, e há blocos que podem ter sido lançados de partes mais profundas pelo impacto.” Ficou: “[...] e nas camadas de cima há blocos que podem ter sido lançados de partes mais profundas da cratera pelo impacto.” Motivo: a NASA situa os blocos nas camadas de cima, não no trecho da falha. Fonte: PIA24861 (“the upper layers show a patchy distribution of colors, with some blocks that might have been ejected from deeper locations within the crater during impact”).
7. §14. Estava: “Dois quilômetros são a distância que uma pessoa percorre a pé, sem pressa, em menos de meia hora.” Ficou: “[...] a pé, em passo normal, em menos de meia hora.” Motivo: sem pressa, a uns 4 km/h, 2 km levam 30 minutos; em passo normal, a 5 km/h, 24 minutos (conta na seção 5). Comparação da reportagem.

### Suavização

8. §10. Estava: “Nessa parte do hemisfério sul marciano, a rocha antiga quase nunca aparece.” Ficou: “Nessa parte do hemisfério sul marciano, boa parte da rocha antiga fica escondida.” Motivo: a legenda diz que o manto de poeira cobre “much of” (boa parte da) rocha antiga; “quase nunca aparece” exagera. Fonte: p. 1, frase 2.
9. §5. Estava: “no raciocínio geológico comprimido em poucas linhas, que serve para boa parte do hemisfério sul de Marte.” Ficou: “[...] que vale para outras partes das latitudes médias de Marte.” Motivo: a legenda fala das “Martian middle latitudes”, não de boa parte do hemisfério sul; a generalização era da reportagem e ia além da fonte. Fonte: p. 1, frase 2.

### Completude

Nenhum acréscimo. A matéria já trazia as seis frases da legenda (todas traduzidas com fidelidade e com “possivelmente”, “provavelmente” e o par “seja... seja” preservados), as três datas (foto, imagem do dia, republicação), a altitude da HiPOD e a da página da observação, as larguras em preto e branco e em cor, e todos os dados técnicos da página da observação (tema científico, hora local, coordenadas, escalas, binning, projeção, ângulos de emissão, fase e incidência, altura do Sol, longitude solar, azimutes, produtos, política de uso e pós-escrito).

### Contexto externo acrescentado

- §39: data do desligamento do CRISM (3 de abril de 2023) e o balanço de 17 anos com argilas, hematita e sulfatos, conferidos na nota da NASA de 25 de abril de 2023, baixada nesta checagem (item 3).

### Metadados

10. editorial.json, estimativa_palavras. Estava: 5616. Ficou: 5653. Motivo: número do validador depois das correções.
11. editorial.json, fontes. A entrada dos resumos de busca sobre a transição Noachiano–Hesperiano passou de “de 3,5 a 3,8 bilhões” para “com estimativas de cerca de 3,5 a 3,7 bilhões, inclusive a das Academias Nacionais dos EUA, de 2003”, coerente com o item 5.
12. editorial.json, fontes. Acrescentada a nota da NASA “NASA Retires Mineral Mapping Instrument on Mars Orbiter” (25 de abril de 2023), origem do item 3.
13. editorial.json, fontes. Acrescentada a página da NASA “Gale Crater’s History Book” (2012), que dá o diâmetro de “about 154 kilometers (96 miles)”; antes o número vinha só da apuração da edição de 23 de dezembro. O papel da página do Curiosity ficou só com o pouso em Gale.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado ou confirmado em página oficial baixada nesta checagem ou na apuração):
- §1: a Estação Espacial Internacional orbita a Terra a cerca de 400 quilômetros, mais alto que os 251,9 km da MRO sobre Marte. Conhecimento consolidado.
- §3: definições de fotometria e de estratigrafia; CaSSIS como câmera da ExoMars Trace Gas Orbiter, missão da Agência Espacial Europeia. Consolidado.
- §9: dicotomia de Marte (terras altas do sul, mais antigas e crateradas; planícies do norte, mais baixas e mais jovens) e idade relativa por contagem de crateras. Consolidado; o dossiê registra a confirmação por busca.
- §10: o nome Terra Sirenum vem do latim e da mancha Mare Sirenum dos antigos mapas telescópicos; Melbourne (37,8° S) e Mar del Plata (38,0° S) perto do paralelo de 38° sul; 37,8° fica mais perto do equador que do polo. Consolidado.
- §11, §12, §13, §15: cimentação por gelo como analogia; impactos a vários quilômetros por segundo escavam crateras muito maiores que o projétil; analogia do corte de estrada; testemunhos de sondagem. Conceitos gerais; a ideia do corte de estrada é atribuída à NASA (PIA24861).
- §17: “material claro” como termo descritivo da geologia de Marte. Consolidado.
- §21: faixa visível de cerca de 400 a 700 nanômetros; 1 nanômetro = milionésima parte do milímetro. Consolidado.
- §25 a §27: definições de binning, de projeção em mapa e da projeção equiretangular; 1 microrradiano como o ângulo de 1 mm visto a 1 km; ângulo de emissão. Consolidado.
- §28: definição de ângulo de incidência e de fase; longitude solar medida a partir do equinócio de primavera do hemisfério norte; ano marciano de 687 dias terrestres. Consolidado.
- §30, §31: definições de sedimento, intemperismo e intemperismo diferencial. Consolidado.
- §32: princípio da superposição, formulado pelo dinamarquês Nicolau Steno no século 17 (obra de 1669). Consolidado.
- §36: alunita é um mineral de sulfato. Consolidado.
- §39: espectrômetro e padrão de absorção dos minerais; desligamento do CRISM em 3 de abril de 2023 (nota da NASA baixada).
- §40: cratera Gale com cerca de 154 km de diâmetro (página da NASA “Gale Crater’s History Book”, baixada nesta checagem).

Confiança média (sem página oficial baixada, ou confirmada só por resumo de busca):
- §34: transição Noachiano–Hesperiano em torno de 3,7 bilhões de anos, com estimativas de cerca de 3,5 a 3,7 bilhões, dependentes do modelo de cronologia. Resumos de busca (Wikipédia; Academias Nacionais dos EUA, 2003); coerente com as matérias de 6, 10 e 16 de dezembro, que usam “uns 3,7 bilhões”.
- §15: crateras antigas costumam ser entulhadas por material trazido pelo vento, pela água, por erupções ou pelo gelo. Conhecimento geral de geologia planetária, sem fonte baixada; a matéria deixa claro que a legenda não diz com o que esta cratera foi preenchida.
- §25: três pixels como largura mínima para reconhecer um objeto. Convenção deduzida da própria página (154 ÷ 51,3 = 3,0), não escrita nela.

## 4. Pendências para o editor humano

1. Idade da transição Noachiano–Hesperiano (§34): confirmada só por resumos de busca, sem página aberta na íntegra. Alternativa segura: tirar os números e deixar só os nomes dos períodos.
2. Mesma cena nas figuras 1 e 2 (§18, legenda da fig02): a identidade das duas imagens, giradas cerca de 180 graus uma em relação à outra e com realces de cor diferentes, é comparação da apuração (a olho e por correlação de imagem); nenhuma página da HiRISE diz isso. A matéria a apresenta como “comparação feita pela reportagem”. Conferida de novo a olho nesta checagem: as feições batem.
3. Orientação da vista aproximada (§19): a ideia de que ela saiu de um produto não projetado em mapa, com o norte para baixo, é inferência da reportagem, marcada como tal no texto. O azimute do norte de 96 graus é citado sem explicar a convenção de medida, que não está nas fontes.
4. Realce de cor da imagem do dia (§22): que a HiPOD use esticamento de cor parecido com o dos produtos “Extras” é suposição da reportagem, marcada como tal; o guia de 2007 não fala das imagens do dia.
5. Inconsistências da fonte: altitude de “251 km (155.62 mi)” na HiPOD contra “251.9 km (156.6 miles)” na página da observação (nenhuma das conversões em milhas é exata; a matéria usa 251,9 km, sem milhas); larguras “less than 5 km” e “less than 1 km” na HiPOD contra “5 km” e “about 1 km” na página (a matéria dá as duas formas); crédito “University of Arizona” na HiPOD e “UArizona” na política de uso.
6. Estação: a página classifica a longitude solar de 269,9° como “Northern Autumn”, mas o lugar fica no hemisfério sul. Por instrução da coordenação, a matéria não converte para a estação do sul.
7. Cargo de Wray: a página da equipe da HiRISE não tem data; “professor associado” e “coinvestigador do CRISM” podem estar desatualizados (o CRISM foi desligado em 2023). A matéria atribui tudo à página (“segundo a página”, “aparece como”).
8. Identidade de “J. J. Wray” (§36): o registro de 2011 do Crossref traz só as iniciais; a identidade com o autor da legenda é muito provável, não confirmada no registro. Os artigos de 2011 e 2016 não foram lidos; a matéria só cita os títulos.
9. Keith Cowing como “editor” do Astrobiology.com (§4): vem da ficha da coordenação; a descrição do autor no post não usa a palavra “editor”.
10. Inferência da redação (§14): que a cratera de 2 km é “necessariamente posterior ao entulho” é dedução lógica (ela corta o fundo preenchido e expõe o que há por baixo); a legenda não diz isso com essas palavras.
11. Licença: imagens da HiRISE em domínio público, com crédito pedido (política de uso na página da observação, conferida); imagens do Photojournal (fig03 e fig04) dadas como “uso livre com crédito”, segundo a ficha; a página de política de imagens da NASA não foi aberta nesta checagem.
12. Endereços: o endereço curto impresso na legenda (uahirise.org) não foi testado; o conteúdo conferido é o de hirise.lpl.arizona.edu. A página do Opportunity traz o erro “By June 1, 2001”, que a matéria não usa.
13. Datas do Spirit e do Opportunity (§40): 3 e 24 de janeiro de 2004 no horário do Pacífico dão 21 dias (“três semanas”); a página do Opportunity diz “just 20 days after”.
14. Versão conferida: páginas da HiRISE e da NASA baixadas em 27 de dezembro de 2026; post do Astrobiology.com na versão modificada às 22h00 UTC de 26 de dezembro de 2026; catálogo de legendas com 2.406 imagens nessa data (o número muda a cada nova legenda).

## 5. Contas refeitas

- Datas: de 25 de abril a 29 de outubro de 2026, 5 + 31 + 30 + 31 + 31 + 30 + 29 = 187 dias; de 29 de outubro a 26 de dezembro, 2 + 30 + 26 = 58 dias; da foto ao post, 245 dias. 187 dias ≈ seis meses; 58 dias ≈ quase dois meses. Conferem com §1, §4.
- Dias da semana: 25 de abril de 2026, sábado; 29 de outubro de 2026, quinta-feira. Conferem com a HiPOD e com §1, §2.
- Longitude: 360 − 224,446 = 135,554 graus oeste. Confere (§10).
- MRO em órbita: de 10 de março de 2006 a 25 de abril de 2026, 20 anos, 1 mês e 15 dias. Confere com “20 anos e cerca de um mês e meio” (§6).
- Caminhada: 2 km ÷ 5 km/h = 0,4 h = 24 minutos; a 4 km/h, 30 minutos. Motivou o item 7.
- Altura do Sol: 90° − 40° de incidência = 50°. Confere com a página.
- Faixas: 1 km ÷ 5 km = 1/5 = 20%, igual aos “20% centrais” do guia; 5 km ÷ 2 km = 2,5 (“duas vezes e meia o diâmetro”); 1 km ÷ 2 km = 0,5 (“metade”). Conferem (§24).
- Faixa a 251,9 km: 6 km × 251,9 ÷ 300 = 5,04 km (“cerca de 5”). Confere (§24).
- Resolução: 154 cm ÷ 51,3 cm = 3,0 pixels; carro de 4 m: 400 ÷ 51,3 = 7,8 pixels (“cerca de oito”). Conferem (§25).
- Distância oblíqua: 251,9 km ÷ cos 10,3° = 251,9 ÷ 0,9839 = 256,0 km; com a curvatura de Marte (raio de 3.389,5 km), 255,7 km. Confere com “perto de 256 quilômetros” (§27).
- Pixel do detector: 256 km × 1 microrradiano = 256.000 m × 0,000001 = 0,256 m = 25,6 cm; em blocos de 2 por 2, 51,2 cm, perto dos 51,3 cm informados. Confere (§27).
- Microrradiano: 1 mm ÷ 1 km = 0,001 m ÷ 1.000 m = 0,000001 rad. Confere (§27). Nanômetro: 10⁻⁹ m = 10⁻⁶ mm. Confere (§21).
- Distância até a ravina de PIA09027: arco de círculo máximo entre 37,848° S, 135,554° O e 36,6° S, 161,8° O, com raio médio de 3.389,5 km: 1.234 km. Confere com “cerca de 1.230 quilômetros” (§35).
- Spirit e Opportunity: de 3 a 24 de janeiro de 2004, 21 dias (“três semanas”). Confere (§40).
- Milhas (não usadas na matéria): 251 km ÷ 1,609 = 155,96 milhas (a HiPOD dá 155,62 = 251 × 0,62); 251,9 km ÷ 1,609 = 156,52 milhas (a página dá 156,6).
- Estação Espacial Internacional: cerca de 400 km contra 251,9 km; a MRO voava uns 150 km mais perto do solo marciano. Confere com §1.

## 6. Figuras

- fig01 (imagem do dia, cor realçada): a legenda confere com a imagem e com a fonte. Vê-se, no alto, uma encosta acastanhada com pontos escuros que termina num degrau; no meio, faixas claras esbranquiçadas e rosadas, com tons azulados junto à borda de baixo; uma crista diagonal e, embaixo e à direita, terreno escuro e rugoso. Datas (foto de 25 de abril, imagem do dia de 29 de outubro de 2026), código da observação, “cor realçada” e crédito no formato da ficha estão corretos; a legenda não dá orientação nem largura, como a fonte. Marcador depois do §16, que descreve a imagem: posição correta.
- fig02 (vista aproximada): a legenda confere. Norte para baixo e borda da cratera no alto, segundo a legenda de Wray; terreno escuro e encaroçado no alto, à esquerda; faixas finas azuladas e claras ao longo dele; faixas largas amareladas no meio; encosta lisa e pontilhada embaixo, à direita. A identidade com a fig01 é comparação da apuração (pendência 2). Marcador depois do §19, entre a apresentação da vista aproximada (§18 e §19) e a descrição dela (§20): posição correta.
- fig03 (PIA21767, bacia Gorgonum, 2017): a legenda confere com a página da NASA (morros claros, muitos com argilas; hipótese do lago atribuída a “cientistas” e com “pode ter”; norte para cima) e deixa claro que é outro ponto de Terra Sirenum. A imagem mostra terreno acinzentado com relevo irregular claro, esbranquiçado e alaranjado, e feições escuras alongadas no canto superior direito. Marcador depois do §33, que trata da bacia Gorgonum: posição correta.
- fig04 (PIA24861, parede de cratera, 2021): a legenda confere com a página da NASA (recorte de cerca de 1 km, cratera de uns 20 km, camadas que descem da borda, à direita, para o fundo, fora da imagem à esquerda; argilas; duas interpretações; norte para cima) e deixa claro que é outro lugar, não identificado. A imagem mostra camadas esverdeadas, rosadas e esbranquiçadas entre um terreno escuro e alaranjado, embaixo à direita, e uma superfície lisa e alaranjada, à esquerda. A linha com degrau que atravessa o meio do recorte não é chamada de falha, porque a NASA situa a falha “elsewhere”. Marcador depois do §37, que descreve a imagem de 2021: posição correta.
- Nenhuma legenda cita outra figura pelo número de um artigo; todas as imagens são fotos reais da HiRISE; nenhuma é gerada por inteligência artificial.

## 7. Rodadas finais

Auditoria de fechamento feita em 27 de dezembro de 2026, depois da revisão de texto, da postagem curta e do kit.

- Referências das seções anteriores: os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.653 palavras, 44 parágrafos). A revisão de texto não juntou nem dividiu parágrafos e não moveu marcadores de figura, então cada §N das seções anteriores continua apontando para o mesmo parágrafo da versão final, que também tem 44. A contagem passou de 5.653 para 5.893 palavras na revisão e para 5.894 nesta rodada.
- O que a revisão de texto mudou: 43 dos 44 parágrafos (só o §29 ficou igual). As mudanças são de estilo e de explicação para o leigo: frases reordenadas (no §10, as coordenadas foram para depois da origem do nome Terra Sirenum); “cerca de” trocado por “aproximadamente”, “perto de”, “uns” ou “grosso modo”; atribuições variadas (“prossegue o autor”, “acrescenta a HiRISE”, “o mesmo texto diz”, “pela descrição da agência”); a cautela “Ao que tudo indica” no começo do §36; e glosas novas para coinvestigador (§2), a sigla do CRISM (levada do §39 para o §3), revisão por pares (§5), gigabit (§7), mesas e HiPOD (§8), cor realçada (§16), correlação de imagens (§18), azimute do norte (§19), comprimento de onda (§21), esticamento de contraste (§22), pixel e ruído (§25), distância focal (§27), bacia (§33), ravina (§35), Crossref (§36), gradiente e falha (§38), habitabilidade (§42) e formato JP2 (§43).
- Conferência dessas frases contra a fonte: cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com a legenda da imagem do dia e a página da observação (seis frases, datas, altitude, escala, binning, ângulos, longitude solar, larguras), a página da equipe (cargo, CRISM, CaSSIS, Curiosity, tema de composição e fotometria, McEwen como investigador principal emérito, “centenas de artigos”), a página de instrumentos da MRO (65 kg, 60 W, 28 gigabits em 6 segundos, 200 a 400 km, 14 detectores e três faixas, cor só na porção central, 6 km de faixa a 300 km, 1 microrradiano, distância focal de 12 m), o guia de cores de 2007 (geometria das imagens não projetadas, norte para baixo com uns 7 graus de inclinação, esticamento por canal nos produtos extras, comparação com os mapas do CRISM de 18 m por pixel), a nota da 100.000ª imagem (estudante do ensino médio, HiWish, fala de Byrne, 80 km), PIA21767, PIA24861, PIA09027 (ravina na parede da cratera; fluxo de detritos com um líquido de propriedades de água; a água do subsolo como proposta da equipe), os registros do Crossref (J. J. Wray primeiro de 14 autores em 2011; James J. Wray entre os autores do artigo de 2016 encabeçado por Bethany L. Ehlmann) e as páginas do Opportunity e do Perseverance. Contas refeitas: de 10 de março de 2006 a 25 de abril de 2026, 20 anos, 1 mês e 15 dias (“20 anos e um mês e meio”); 2 × 25,6 = 51,2 cm (“pouco mais de 51”); 400 ÷ 51,3 = 7,8 pixels (“quase oito”); 1.234 km (“pouco mais de 1.230”); 28 gigabits = 28 bilhões de bits. “Possivelmente”, “provavelmente” e o par “seja... seja” continuam no lugar; nenhuma inferência da reportagem virou fato. As glosas novas conferem com as fontes ou são conhecimento consolidado; a do azimute do norte (“ângulo que mostra para onde o norte aponta na imagem”) é genérica e não explica a convenção de medida, de modo que a pendência 3 continua valendo. Uma frase tinha mudado de sentido e foi corrigida:
  - §38. Estava (depois da revisão): “Na segunda, camadas de composição variada foram depositadas em épocas distintas”. Ficou: “Na segunda, camadas que diferem na composição foram depositadas em épocas distintas”. Motivo: “composição variada” sugere camadas misturadas por dentro; a NASA fala de camadas que diferem umas das outras, como dizia a versão conferida. Fonte: PIA24861 (“the layers of different compositions were laid down at different times”).
- Auditoria da postagem curta e do kit: conferidos contra a matéria e a fonte cada número, nome, data e citação de post-blog.md (18 parágrafos), de kit.json (título SEO, alternativos, linha fina, meta-descrição, palavra-chave e secundárias, chamada, manchete, os três parágrafos do meta-texto, hashtags e briefing de imagens) e do título, da linha fina e da chamada de editorial.json. Conferem as três datas (25 de abril, 29 de outubro e 26 de dezembro de 2026), os 2 km, os 37,848 graus sul, os 251,9 km, os 51,3 cm por pixel, os 400 km da Estação Espacial, a entrada em órbita em 10 de março de 2006, a 100.000ª imagem em outubro de 2025, os pousos em Gusev (2004), Eagle, Gale (2012) e Jezero (2021) e a correspondência dos canais azul-esverdeado, vermelho e infravermelho com azul, verde e vermelho. Citações curtas, fiéis e com aspas curvas; sem linha da revista (não há artigo); “Saiba mais” igual a url_principal de fonte.json; palavra-chave e as quatro secundárias presentes no texto; posições do briefing iguais às dos marcadores (antes dos parágrafos 1, 11 e 16). Corrigido:
  1. post-blog.md, parágrafo 17: “A cor realçada separa materiais” → “A cor realçada ajuda a separar materiais” (a promessa era maior que a da matéria, §23, que diz que a cor sozinha não basta).
  2. post-blog.md, parágrafo 16: “mandamos tantos jipes marcianos” → “mandamos tantos jipes de Marte” (mesma tradução da frase de Wray usada na matéria, §40).
  3. kit.json, primeiro parágrafo do meta-texto: “da sonda MRO, da NASA” → “da sonda Mars Reconnaissance Orbiter, da NASA” (sigla sem explicação; 42 palavras).
  4. editorial.json, chamada_redes: “expôs camadas que a poeira escondia” → “expôs camadas que estavam enterradas” (a legenda fala do manto de poeira da região em geral; o que a cratera de 2 km expôs estava sob o fundo preenchido da cratera maior, e a legenda não diz que fosse poeira); “da sonda MRO, da NASA” → “da sonda Mars Reconnaissance Orbiter, da NASA” (336 caracteres).
  5. editorial.json, fontes: “Gale Crater's History Book” → “Gale Crater’s History Book” (apóstrofo curvo).
  6. figuras.json: aspas retas → curvas em rotulo_original da fig03 e da fig04 e na moldura em português da legenda_original da fig02 (os textos originais em inglês ficaram como estão).
  7. Contagens: editorial.json, estimativa_palavras 5893 → 5894; kit.json, seo.contagem_palavras 829 → 832 (seo.contagem_paragrafos continua 18).
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras e as contagens de seo iguais às do validador; veiculo_curto (“HiRISE/UArizona · imagem do dia”) e licenca_curta presentes e publicáveis; créditos das quatro figuras com autor, ano, veículo e licença; nenhuma legenda cita figura pelo número de artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria (busca no texto e conferidor de fechamento da edição).
- Alterado por último sem nova conferência: nada. As correções desta rodada foram conferidas pelo próprio auditor contra a fonte e passaram pelos validadores; não houve checagem independente depois delas.
- Seção 4: nenhuma pendência nova.

Estado final: reportagem com 5.894 palavras, 44 parágrafos e 4 figuras; postagem com 832 palavras e 18 parágrafos no corpo, 841 palavras contando tudo (corpo 832, intertítulo 6, sem linha da revista, “Saiba mais” com o endereço 3); validadores fonte, figuras, materia, editorial, kit e post (com --sem-artigo): todos APROVADO, com 0 erro e 0 aviso.
