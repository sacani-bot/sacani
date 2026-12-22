# VERIFICAÇÃO — matéria 02 (manual do COBRA para chefiar expedições ao mar profundo) · edição de 18 de dezembro de 2026

Checagem adversarial feita em 22 de dezembro de 2026. A base foi o PDF do manual *Operationalizing Deep-Sea Expedition Leadership: A COBRA Manual for Aspiring Chief Scientists* (Rotjan et al., *Oceanography* 39, suplemento 1, dezembro de 2026, doi:10.5670/oceanog.2026.s1), baixado do site da The Oceanography Society, versão de 82 páginas lida na íntegra com legendas e quadros. Também foram usados a página do suplemento no site da TOS, o texto republicado pelo Astrobiology.com em 18 de dezembro de 2026 (na cópia guardada pela apuração, sem abrir o site), o artigo de 2023 sobre a Master Class do COBRA (*Frontiers in Marine Science*, doi:10.3389/fmars.2023.1223197, lido na íntegra), o dossiê e a ficha de apuração da edição, e buscas na web para o contexto externo. Convenções: "p. N" é a página impressa do manual, que é a página do PDF menos 4 (o Prelúdio é a p. 1 e fica na p. 5 do PDF). "PDF p. N" indica as páginas sem número impresso: capa, créditos e contracapa. "Frontiers" é o artigo de 2023. "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações conferidas, entre números, unidades, conversões, datas, nomes, cargos, instituições, navios e veículos, atribuições e relações de causa e efeito, além dos 47 trechos entre aspas.
- figuras.json: cerca de 60 afirmações. Foram comparados com a legenda original e com a própria imagem 14 legendas, 14 textos alternativos, 14 créditos e 14 números de página. Também foram conferidos os 14 marcadores no texto.
- editorial.json e fonte.json: cerca de 20 afirmações (título, linha fina, chamada, tags, fontes, autoria, data, DOI, licença e número de figuras).
- Total aproximado: 380 afirmações.
- Saldo da checagem:
  - 17 erros ou imprecisões corrigidos: 13 no texto e 4 em legendas ou textos alternativos.
  - 26 suavizações.
  - 9 acréscimos de completude.
  - Nenhum contexto externo novo no texto. Uma referência de checagem foi acrescentada à lista de fontes.
  - 4 correções de metadados.
- Citações diretas: das 47, 46 conferem com frases que existem na fonte, traduzidas sem cortar nenhuma condição. A única corrigida foi a do item 12: "a couple of days" estava traduzido como "alguns dias".
- Validadores, todos APROVADO, com 0 erro e 0 aviso:
  - `validar.py materia --mergulho-literal`: 5.739 palavras, 47 parágrafos, 14 figuras.
  - `validar.py editorial`.
  - `validar.py figuras`: 14 figuras.
- Novo valor de `estimativa_palavras` em editorial.json: 5739. Antes, 5496.
- Formato:
  - O texto passou de 44 para 47 parágrafos, porque três parágrafos foram divididos (§14–15, §24–25 e §41–42).
  - Hoje os parágrafos vão de 70 a 146 palavras, nenhum acima de 160.
  - Não há intertítulos, listas nem negrito.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §2
   - **Estava:** "da The Oceanography Society, sociedade científica de oceanógrafos dos Estados Unidos".
   - **Ficou:** "da The Oceanography Society, sociedade científica sediada em Rockville, Maryland, nos Estados Unidos".
   - **Motivo:** o manual traz só o endereço da sociedade em Rockville. "De oceanógrafos dos Estados Unidos" sugere uma entidade nacional e restrita a uma profissão, o que a fonte não diz.
   - **Fonte:** PDF p. 82.
2. §7
   - **Estava:** "isso dá menos de 3.400 km²".
   - **Ficou:** "esse teto de 0,001% equivale a uns 3.350 km²".
   - **Motivo:** a conta refeita dá 3.355 km² (ver seção 5). O "menos de 0,001%" do manual é um teto, e a reportagem não pode tratar o valor derivado como um número observado. "Levantamentos" também virou "estudos publicados", porque o manual cita artigos de 2023 a 2026.
   - **Fonte:** p. 3.
3. §9
   - **Estava:** "As descobertas muito divulgadas de Robert Ballard [...] levaram a área da observação à pesquisa guiada por hipóteses."
   - **Ficou:** "Impulsionada, segundo o manual, pelas descobertas muito divulgadas de Robert Ballard [...], a área passou da exploração e da observação à pesquisa guiada por hipóteses."
   - **Motivo:** o manual diz "Fueled by" (impulsionada por). Ele não atribui às descobertas a causa única da mudança.
   - **Fonte:** p. 2.
4. §12
   - **Estava:** "Entre os dois grupos ficam as equipes dos veículos submarinos".
   - **Ficou:** "À parte, ou dentro de um dos dois grupos, conforme o navio, ficam as equipes dos veículos submarinos".
   - **Motivo:** segundo o manual, conforme o navio, a equipe do veículo conta como parte da tripulação, como parte da equipe científica ou como grupo à parte.
   - **Fonte:** p. 5.
5. §17
   - **Estava:** "Os cavalos de batalha da ciência de mar profundo são os ROVs [...] São lentos, de 0,5 a 1 metro por segundo, mais devagar que uma pessoa andando sem pressa".
   - **Ficou:** "Os ROVs [...] São lentos, não passam de 0,5 a 1 metro por segundo, de 1,8 a 3,6 km/h, no máximo o passo de uma caminhada lenta".
   - **Motivo:** "cavalos de batalha" não está no manual. Além disso, 1 m/s equivale a 3,6 km/h, que é o ritmo de uma caminhada lenta, e não algo "mais devagar" que ela.
   - **Fonte:** p. 11.
6. §19
   - **Estava:** "além das boias à deriva do programa Argo".
   - **Ficou:** "além dos flutuadores do programa Argo, que derivam em profundidade".
   - **Motivo:** o manual descreve flutuadores que regulam a flutuação para ficar numa profundidade escolhida e derivam com as correntes. Não são boias de superfície.
   - **Fonte:** p. 13.
7. §25
   - **Estava:** "Sempre suponha que vai perder pelo menos alguns dias".
   - **Ficou:** "Sempre suponha que vai perder pelo menos uns dois dias".
   - **Motivo:** fidelidade da citação. O original diz "at least a couple of days".
   - **Fonte:** p. 21.
8. §31
   - **Estava:** "Em operações longas entram os elevadores [...] Num caso relatado, um robô trabalhou sete dias seguidos com elevadores diários."
   - **Ficou:** "Quando falta espaço no robô ou é preciso trocar amostradores num mesmo local, entram os elevadores [...] Num caso relatado pelos autores, uma operação de robô durou sete dias, com elevadores diários."
   - **Motivo:** o Quadro 5.1 justifica o uso de elevadores pela falta de espaço no veículo e pela troca de amostradores, e não pela duração da operação. Também não diz que o robô ficou sete dias seguidos na água.
   - **Fonte:** p. 35.
9. §32
   - **Estava:** "fotografa cada lançamento".
   - **Ficou:** "garante boas fotos e vídeos, sobretudo de lançamentos e recuperações de equipamento".
   - **Motivo:** o manual pede boas fotos e vídeos durante todo o mergulho, em especial no lançamento e na recuperação de equipamento.
   - **Fonte:** p. 37.
10. §33
    - **Estava:** "e o relatório da expedição começado antes de zarpar e atualizado todo dia".
    - **Ficou:** "e relatórios começados antes de zarpar e atualizados todo dia, com a meta de desembarcar com o relatório da expedição quase pronto".
    - **Motivo:** o quadro de lições fala de "reports" em geral (p. 41). O relatório da expedição propriamente dito começa no primeiro mergulho, e a meta é desembarcar com ele quase pronto (p. 38).
11. §34, relatório ao operador
    - **Estava:** "os autores sugerem uma carta ao operador elogiando quem se destacou".
    - **Ficou:** "os autores sugerem usar o relatório ao operador do navio para elogiar quem se destacou".
    - **Motivo:** o elogio entra no "operator report", o relatório pedido pelo operador. As "cartas" do manual são outra coisa: os poucos avisos confidenciais sobre problemas graves.
    - **Fonte:** p. 47.
12. §34, queixas de assédio
    - **Estava:** "em vários casos alguém que agia como valentão e fazia colegas se sentirem inseguros".
    - **Ficou:** "em vários casos, alguém de bordo agia como valentão e fazia pesquisadores se sentirem indesejados e inseguros".
    - **Motivo:** segundo o manual, quem agia assim era um tripulante ou técnico, e quem sofria eram pesquisadores, e não "colegas". Também faltava "indesejados" ("unwelcome").
    - **Fonte:** p. 47.
13. §34, relatórios ao governo
    - **Estava:** "Pesquisadores americanos ainda devem ao Departamento de Estado um relatório preliminar em até 90 dias e um final 21 meses depois."
    - **Ficou:** "Quando o trabalho foi em águas de outro país, pesquisadores americanos podem ainda dever ao Departamento de Estado um relatório preliminar em até 90 dias e um final 21 meses depois."
    - **Motivo:** o relatório ao Departamento de Estado só vale para trabalho em águas territoriais ou na zona econômica exclusiva de outro país (p. 46), e os prazos aparecem com "may be due" (p. 48). A frase antiga generalizava e suprimia a condição.
14. §42
    - **Estava:** "("cruzeiro dos sonhos", no jargão do meio)".
    - **Ficou:** "("cruzeiro dos sonhos", nome do projeto final do curso)".
    - **Motivo:** *Dream Cruise Project* é o nome do projeto que cada bolsista preparou na Master Class, e não um jargão da oceanografia.
    - **Fonte:** Frontiers, descrição das atividades da Master Class.
15. fig02, legenda
    - **Estava:** "Os autores usam a imagem para lembrar que o mar profundo, o maior ecossistema da Terra, continua quase todo por observar."
    - **Ficou:** "O manual cita a imagem ao lembrar que a tecnologia para fotografar o fundo do mar e seus habitantes só surgiu em meados do século 20."
    - **Motivo:** a Figura 1.1 é citada no trecho sobre a tecnologia de imagem, e não no trecho sobre a parcela inexplorada.
    - **Fonte:** p. 2.
16. fig10, texto alternativo
    - **Estava:** "cada uma com um quadro antes, durante e depois da expedição".
    - **Ficou:** "equipes coordenadas (antes da expedição), colocalizadas (no mar) e integradas (depois da expedição), cada uma com dois quadros de características".
    - **Motivo:** no diagrama, cada coluna corresponde a uma fase e tem dois quadros. Não há um quadro por fase dentro de cada coluna.
    - **Fonte:** p. 56.
17. fig13, legenda
    - **Estava:** "estão entre os destinos típicos das expedições de que o manual trata".
    - **Ficou:** "estão entre os ambientes que o programa COBRA estuda, segundo um artigo de 2023 da equipe".
    - **Motivo:** o manual não chama as fontes hidrotermais de destino típico. O Frontiers põe as fontes hidrotermais entre os ambientes da biosfera da crosta oceânica que o COBRA estuda.
    - **Fonte:** Frontiers, introdução.

### Suavização

18. §1: "A cena, imaginada pelo próprio guia" → "A cena, sugerida pelo próprio guia". O turno das 3h do 15º dia aparece numa dica do Quadro 4.1, e não numa cena narrada (p. 29).
19. §2: "onze pesquisadores do COBRA" → "onze pesquisadores ligados ao COBRA". Entre os autores há líderes do programa e ex-bolsistas da Master Class (PDF p. 2; Frontiers).
20. §3: "Expedições ao mar profundo duram de semanas a meses" → "costumam durar". O original diz "generally last" (p. 1).
21. §4: "O que vem a seguir sai do próprio manual" → "sai sobretudo do próprio manual". A matéria também usa o artigo de 2023, a postagem de Huber e contexto externo.
22. §11, três ajustes, com base nas p. 3 e 4:
    - "O trabalho de campo é perigoso" → "pode ser perigoso" ("can also be dangerous").
    - "muitas vezes em águas de outros países" → "às vezes" ("can take place").
    - "por semanas" → "por semanas ou meses".
23. §13: "a começar pela escolha de um colíder" → "inclusive nomeando um colíder". O manual não põe essa escolha em primeiro lugar (p. 6).
24. §14: "boa parte dos navios é agendada cerca de um ano antes" → "a maioria dos navios". O original diz "Most ships" (p. 8).
25. §17: "passam mais de 24 horas na água" → "podem passar" (p. 11).
26. §22: "as câmeras alcançam só alguns metros" → "muitas vezes alcançam". O original diz "often limited to only a few meters" (p. 14).
27. §23: "não têm meios para pesquisá-lo sozinhos" → "podem não ter meios próprios". O original diz "may not have the in-country assets" (p. 19).
28. §24, dois ajustes (p. 19–20):
    - Primeiro ajuste:
      - **Estava:** "que têm frotas mantidas pelo governo".
      - **Ficou:** "que muitas vezes têm frotas mantidas pelo governo".
      - **Motivo:** o manual usa "often have".
    - Segundo ajuste:
      - **Estava:** "salários, que precisam vir de fontes como a NSF, a NASA e fundações privadas".
      - **Ficou:** "salários; para cobrir esses custos, cientistas já combinaram verbas da NSF, da NASA e de fundações privadas".
      - **Motivo:** o manual dá esses financiadores como exemplos do que cientistas já fizeram ("have leveraged funding from"). A frase antiga os tratava como regra.
29. §25: "e um leigo [...] deveria entender quase tudo nelas" → "e um não especialista [...] deveria entender quase tudo nelas, exceto métodos muito específicos". Tradução fiel de "non-specialist", com a ressalva do original (p. 20).
30. §26: "Nos dois últimos meses, fecham-se..." → "De um a dois meses antes, fecham-se...". O intervalo segue a Tabela 4.1 (p. 31).
31. §28, dois ajustes (p. 25–26):
    - "o que obriga a equilibrar seniores e juniores" → "e é preciso equilibrar". A fonte não liga o equilíbrio à falta de leitos como causa.
    - "Passaportes devem valer pelo menos seis meses" → "Muitas vezes, os passaportes precisam valer". O original diz "Often".
32. §29, dois ajustes (p. 29):
    - "Três discos externos" → "De preferência três discos externos" ("ideally three").
    - "o laboratório é mantido gelado" → "costuma ser mantido gelado" ("usually kept freezing cold").
33. §35: "A rede compartilhada [...] é apagada" → "O disco compartilhado da rede de bordo [...] é apagado". Quem é apagado é o disco científico compartilhado, chamado Sci0 nos navios UNOLS, e não a rede (p. 54).
34. §36, dois ajustes (p. 56):
    - "papéis pouco claros" → "compreensão limitada dos papéis" ("limited understanding of roles").
    - "a equipe deve incluir pelo menos um cientista local" → "costuma incluir". O original é descritivo: "is typically".
35. §39: "a divulgação também treina gente" → "também pode treinar gente" (p. 63).
36. §44, dois ajustes:
    - "com um título que chama a Terra de planeta oceano" → "com um título que fala em expedição no planeta oceano". O título do site não nomeia a Terra.
    - "estão no centro da busca por vida fora da Terra" → "interessam diretamente à busca". "No centro" era um exagero da reportagem.
37. §45: "publicado na *Science* em 13 de abril de 2017" → "em abril de 2017". A busca mostrou 13 de abril para a publicação on-line e 14 de abril para a edição impressa. O mês é seguro, o dia não.
38. §46: "converse com operadores de navios, porque 'ferramentas, tecnologias e navios vão mudar...'" → "converse com operadores de navios, lembram que 'ferramentas...'". O manual não liga as duas frases por causa e efeito (p. 68–69).
39. fig08, legenda: "é parte central do trabalho durante o mergulho" → "é importante durante o mergulho". A legenda da Figura 5.5 diz "is important" (p. 37).
40. §6: depois dos números de área e volume, entrou a oração "números que o manual, numa imprecisão, atribui só ao mar profundo". O manual atribui 361,9 milhões de km² e 1,335 bilhão de km³ ao "deep sea", mas esses valores, que equivalem a 71% da superfície da Terra, são do oceano inteiro, e a matéria já os apresentava assim (p. 2). Já "92,7% dele" virou "92,7% do oceano", para não ficar ambíguo.
41. §8: "uma esfera de aço baixada por cabo a partir de um navio" → "baixada por cabo de uma embarcação". O manual não diz de onde a Batisfera foi baixada, e as descidas de 1930 e 1934 foram feitas a partir de uma barcaça rebocada, e não de um navio (contexto externo).
42. §42: depois de "13 semanas de encontros virtuais de duas horas", entrou o parêntese "(o artigo ora fala em curso de 13, ora de 14 semanas)". O Frontiers diz 14 semanas no resumo e 13 no corpo do texto, e a ficha mandava registrar a divergência em vez de resolvê-la em silêncio.
43. §34: "interações impróprias entre tripulantes ou técnicos e pesquisadores" → "entre a tripulação ou a equipe técnica e pesquisadores". O texto ficou mais próximo de "ship/technical crew" (p. 47).

### Completude

44. §5: depois de "A NSF pagou a publicação, pelo projeto 2114593", entrou ", com apoio do Schmidt Ocean Institute" (PDF p. 2).
45. §14: entraram dados do Quadro 2.1 (p. 7):
    - para os navios globais, "chegam a percorrer de 15 mil a 18 mil milhas náuticas por viagem e levam equipes científicas de 30 ou mais pessoas", e "em geral" antes de "mais de 70 metros";
    - para os regionais, "com 15 a 20 pesquisadores".
46. §15: entrou o segundo navio da Tabela 2.1 (p. 8): "O Neil Armstrong, de 72,5 metros, tem autonomia de 40 dias, alcance de 11.500 milhas náuticas e leitos para 20 tripulantes e 22 cientistas". A abertura do parágrafo também mudou para "A tabela de exemplos do manual traz três navios da frota acadêmica americana operados pela WHOI". A classe do Neil Armstrong ficou de fora de propósito (ver seção 4).
47. §25: entrou "E a agência pode conceder menos do que se pediu, como duas das três semanas solicitadas, exemplifica o manual" (p. 23).
48. §26: entrou "a reunião formal com o operador do navio costuma acontecer uns seis meses antes, às vezes só 90 dias antes" (p. 25).
49. §33: entrou a meta de desembarcar com o relatório da expedição quase pronto (p. 38; ver item 10).
50. §37: a lista "ouvidos, seguros e valorizados" ganhou "informados", que está na fonte: "heard, informed, safe, and valued" (p. 55 e 57).
51. §41: o perfil dos bolsistas ganhou "e jovens profissionais de governos, ONGs ou empresas", que entram na definição de início de carreira do Frontiers (critérios de seleção).
52. §42: o parêntese das 13 ou 14 semanas (item 42) também conta como completude, porque registra uma inconsistência da fonte.

### Contexto externo acrescentado

53. Nenhum no texto. Em editorial.json, a lista de fontes ganhou a referência de checagem Bell, K.L.C. et al. (2025), "How little we've seen: A visual coverage estimate of the deep seafloor", *Science Advances* 11, eadp8602, doi:10.1126/sciadv.adp8602. É uma das obras que o manual cita para o "menos de 0,001%". A estimativa do estudo, de 0,0006% a 0,001% do fundo profundo visto desde 1958, com teto de 3.823 km², e o DOI foram conferidos em resumos de notícias e de bases bibliográficas devolvidos pela busca. O texto integral não foi lido.

### Metadados

54. editorial.json, `chamada_redes`: "do dinheiro às licenças e ao moral da tripulação" → "ao moral da equipe". Na matéria e no manual, "tripulação" designa o pessoal do navio, que o manual separa da equipe científica (p. 5). A dica do chocolate (p. 29) trata do moral do grupo que o cientista-chefe lidera. A troca também deixa a chamada coerente com a linha fina.
55. editorial.json, `estimativa_palavras`: 5496 → 5739, a contagem do validador.
56. editorial.json, `fontes`: entrou a referência do item 53.
57. materia.md, marcador `[[FIGURA:fig12]]`: saiu de depois do parágrafo sobre divulgação (§39) e foi para depois do parágrafo sobre telepresença (§40), que é o assunto do diagrama de satélite e transmissão.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta. São fatos consolidados, conferidos em busca na web ou de conhecimento geral firme:

- Linha de Kármán a 100 km, usada como referência de altitude. É convenção consolidada.
- Cada 10 metros de água somam cerca de uma atmosfera de pressão. É física básica e foi refeita na seção 5.
- O posicionamento dinâmico usa propulsores e posicionamento por satélite. É prática consolidada, e o manual fala do círculo de vigia do posicionamento dinâmico.
- Luz e ondas de rádio quase não atravessam a água, e por isso não há mapeamento por satélite do fundo com o detalhe dos mapas de Marte. É física consolidada, coerente com o argumento do manual (p. 2).
- O Alvin é operado pela WHOI, o Victor6000 pelo Ifremer e o Autosub5 pelo National Oceanography Centre. Os operadores batem com os créditos da Figura 2.1 (p. 10).
- A Batisfera era uma esfera de aço baixada a partir de uma barcaça.
- O isopor é poliestireno expandido.
- As fontes hidrotermais do Rifte de Galápagos foram descobertas por mergulhos do Alvin em fevereiro de 1977, e as comunidades em volta delas vivem de quimiossíntese. Conferido em resumos devolvidos por busca (WHOI e NOAA Ocean Exploration). As páginas não foram abertas.
- A Convenção das Nações Unidas sobre o Direito do Mar foi aberta à assinatura em 10 de dezembro de 1982. Conferido em resumos de busca. O manual escreve 1983, e a matéria usa 1982 (ver seção 4).
- A Cassini, da NASA, da ESA e da ASI, detectou hidrogênio molecular na pluma de Encélado num sobrevoo de 28 de outubro de 2015, num resultado publicado na *Science* em abril de 2017 (Waite et al.). O sobrevoo e o mês da publicação foram conferidos em resumos de busca (NASA e Eos).
- A Europa Clipper foi lançada em 14 de outubro de 2024 e deve chegar a Júpiter em abril de 2030. Conferido na página da missão listada em editorial.json, por resumo de busca.
- O município de São Paulo tem 1.521 km², e o Brasil, 8,51 milhões de km². São dados do IBGE, de conhecimento firme, usados só nas contas da reportagem.

Confiança média:

- O dia exato de publicação do artigo de Waite et al. (13 ou 14 de abril de 2017). Por isso a matéria passou a dizer só "abril de 2017" (item 37).

## 4. Pendências para o editor humano

- **0,001% do fundo profundo.** O manual diz "menos de 0,001%". O estudo de Bell et al. (2025), que ele cita, dá de 0,0006% a 0,001% e um teto de 3.823 km², calculado sobre a área de fundo profundo que esse estudo usa. A matéria chega a uns 3.350 km² com a área que os números do próprio manual permitem calcular, deixa claro que a conta é da reportagem e trata o valor como teto. Se o editor preferir, pode trocar pela cifra do estudo, "até uns 3.800 km², pouco menos que o estado americano de Rhode Island". Ver item 53 sobre o grau de conferência dessa cifra.
- **Área e volume do oceano.** O manual atribui ao "deep sea" a área e o volume do oceano inteiro (p. 2). A matéria corrige a atribuição e registra a imprecisão (item 40).
- **Data da Convenção do Mar.** O manual dá 1983 para a Convenção das Nações Unidas sobre o Direito do Mar, e a data consolidada de abertura à assinatura é 1982. A matéria usa 1982, e editorial.json registra a divergência.
- **13 ou 14 semanas.** O Frontiers fala em 13 e em 14 semanas de curso. A matéria registra a inconsistência em vez de escolher um número.
- **Classe do Neil Armstrong.** Pela ordem das colunas da Tabela 2.1, o Neil Armstrong aparece como "Regional", mas com 72,5 m ele passa dos 70 m que o Quadro 2.1 dá para a classe global. Seguindo a ficha, a matéria cita os dados do navio sem atribuir classe.
- **Nome do monumento da capa.** A legenda da capa no PDF diz "Pacific Islands Heritage Marine National Monument", e a página da TOS diz "Pacific Remote Islands Marine National Monument". O texto e a legenda da fig01 seguem o que a ficha decidiu. Vale uma confirmação com a TOS ou com a autora correspondente, cujo contato está no PDF e não é reproduzido aqui.
- **Direitos das imagens.** As imagens de terceiros (Schmidt Ocean Institute, WHOI, Ifremer, NOC e NOAA) saem com o crédito "reprodução para fins jornalísticos". Os diagramas e tabelas dos autores estão sob CC BY 4.0, e a ilustração do sonar sob CC BY 2.0. Convém o editor confirmar que esse uso é aceitável para a newsletter.
- **Contexto externo conferido só por busca.** A descoberta de Galápagos em 1977, a data da Convenção do Mar, o mês do artigo de Waite et al., a Europa Clipper e a estimativa de Bell et al. foram conferidos em resumos devolvidos pela busca na web, sem abrir as páginas.
- **Fontes não abertas nesta checagem.** Não foram abertos a postagem de Julie Huber no LinkedIn (a data e o texto vêm da republicação do Astrobiology.com), as páginas e imagens do Astrobiology.com (proibido nesta produção), a versão de folhear do manual nem o site cobra.pubpub.org. Os números de alcance do material (1.256 usuários, 69 países, 22.902 visualizações e 82 semanas) vêm do Frontiers.
- **URLs vazias.** Em editorial.json, duas fontes estão sem URL: a descoberta de Galápagos e a Convenção do Mar. O validador aceita assim, mas o editor pode querer completar.
- **Contas e termos da reportagem.** A contagem de 60 bolsistas em cinco turmas de 12 é da reportagem, a partir do desenho do programa descrito no Frontiers. A expressão "cavalos de batalha" foi retirada do texto.
- **Versão conferida.** A checagem usou o PDF de 82 páginas baixado da TOS. A citação recomendada fala em 76 páginas. A página do suplemento aceita correções até 1º de abril de 2027, e uma atualização do manual pode mudar números de página.

## 5. Contas refeitas

- **Custo do tempo de navio:** 100.000 dólares por dia ÷ 24 = cerca de 4.170 dólares por hora. A conta da matéria confere (Frontiers, p. 8).
- **Profundidade média:** 1,335 bilhão de km³ ÷ 361,9 milhões de km² = 3,69 km. Confere.
- **Toda a água do oceano sobre o território do Brasil:** 1,335 bilhão de km³ ÷ 8,51 milhões de km² = 157 km de altura. Confere.
- **Fração do planeta coberta por oceano profundo:** 0,71 × 0,927 = 0,658, cerca de 66%. Bate com o número do manual.
- **0,001% do fundo profundo:** 361,9 milhões × 0,927 = 335,5 milhões de km², e 0,001% disso dá 3.355 km². Comparado ao município de São Paulo, de 1.521 km², dá 2,2 vezes. A matéria dizia "menos de 3.400 km²" e foi corrigida (item 2).
- **Fundo profundo maior que todos os continentes:** cerca de 335 milhões de km² contra cerca de 149 milhões de km² de terras emersas. Confere.
- **Alcance do Atlantis:** 17.280 milhas náuticas × 1,852 = 32.003 km, o que dá 0,80 da circunferência equatorial de 40.075 km, ou "quatro quintos". Confere.
- **AUVs:** de 1 a 3 m/s = de 3,6 a 10,8 km/h. Confere.
- **ROVs:** de 0,5 a 1 m/s = de 1,8 a 3,6 km/h. A comparação com o passo de caminhada foi corrigida (item 5).
- **Pressão a 6.000 m:** ρgh = 1.025 kg/m³ × 9,81 m/s² × 6.000 m = 60,3 MPa, cerca de 595 atm, mais 1 atm na superfície, o que dá cerca de 596 atm, ou uns 616 kgf/cm². A matéria arredonda para cerca de 600 atmosferas, e a conta confere.
- **Mar territorial e zona econômica exclusiva:** 12 milhas náuticas = 22,2 km, e 200 milhas náuticas = 370,4 km. Confere.
- **Velocidades do navio:** de 10 a 11 nós = de 18,5 a 20,4 km/h, e 1 nó = 1,85 km/h. Confere.
- **Duração do site da Master Class:** de 17 de fevereiro de 2022 a 17 de setembro de 2023 são 577 dias, ou 82,4 semanas, o que fecha com as "82 semanas" do Frontiers. Confere.
- **Bolsistas e autores:** 12 bolsistas por turma × 5 turmas = 60, conta da reportagem. Quatro dos onze autores foram bolsistas: Shomberg e Van Audenhaege em 2022, Barnhill e Weston em 2023. Confere com o Frontiers e a lista de autores.
- **Leitos:** de 40% a 60% dos leitos ficam com a equipe científica. Os 34 cientistas em 56 leitos do Atlantis dão 61%, perto do teto e coerente com o manual.

## 6. Figuras

- **Imagens conferidas:** as 14 imagens foram abertas e comparadas com a legenda original do manual e com a legenda traduzida.
  - Os números de página em figuras.json (`pagina`) são páginas do PDF, de 1 a 82, e conferem.
  - Os créditos seguem a ficha: "Crédito: <autor>, em Rotjan et al. (2026), Oceanography 39 (suplemento 1), doi:10.5670/oceanog.2026.s1", com "reprodução para fins jornalísticos" nas fotos de terceiros, CC BY 4.0 nos diagramas e tabelas dos autores e CC BY 2.0 na ilustração do sonar.
- **Figura por figura:**
  - fig01: capa, com coral branco e estrelas-do-mar. Confere.
  - fig02: vida num monte submarino do Pacífico equatorial. Confere. A legenda foi corrigida (item 15), e o marcador ficou ao lado do parágrafo sobre a chegada das imagens do fundo (§9).
  - fig03: Alvin, Victor6000 e Autosub5. Confere. O marcador fica depois dos ROVs (§17).
  - fig04 a fig06: amostradores e braços mecânicos, CTD com garrafas Niskin e sonar multifeixe. Legendas e textos alternativos conferem com as imagens, e os marcadores ficam junto dos parágrafos de cada tema (§19 a §21).
  - fig07: tabela do cronograma de preparação. Confere, e o marcador fica junto do cronograma (§26 e §27).
  - fig08: sala de controle, em duas fotos. Confere. A legenda foi suavizada (item 39).
  - fig09: dados batimétricos. Confere, junto do capítulo de dados (§35).
  - fig10: diagrama dos níveis de integração das equipes. A legenda confere, e o texto alternativo foi corrigido (item 16).
  - fig11: polvo do #OCTO ODYSSEY e nove copos de isopor decorados e encolhidos pela pressão. Confere, junto do parágrafo sobre moral (§38).
  - fig12: diagrama da telepresença, com satélite geossíncrono, antena VSAT, estações em terra, navio da NOAA e dois veículos. Confere. O marcador foi movido para depois do parágrafo sobre telepresença (item 57).
  - fig13: fumarolas negras na Dorsal Mesoatlântica, com animais brancos fixos nas chaminés. A imagem confere, e a legenda foi corrigida (item 17). O marcador fica junto do parágrafo sobre fontes hidrotermais (§44).
  - fig14: polvo-de-vidro da expedição FK210605 às Ilhas Fênix, com Rotjan, primeira autora e autora correspondente do manual, como cientista-chefe a bordo do Falkor. Confere, junto do parágrafo da contracapa (§47).
- **Validador:** `validar.py figuras` dá APROVADO, com 14 figuras, 0 erro e 0 aviso.

## 7. Rodadas finais

Auditoria final feita em 22 de dezembro de 2026, depois da revisão de texto, contra o PDF do manual (texto corrido e texto com a diagramação das tabelas), a página do suplemento no site da TOS, a cópia do post do Astrobiology.com e o artigo de 2023 da *Frontiers in Marine Science*.

- **Numeração e contagens.** Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.739 palavras, 47 parágrafos, 14 figuras). A revisão de texto dividiu o §43 daquela versão em dois: o primeiro fecha o balanço da Master Class, e o segundo traz os agradecimentos às cinco turmas e as ligações com o Brasil. Assim, os §1 a §43 continuam valendo, e os §44 a §47 da checagem correspondem aos §45 a §48 da versão final. A revisão também levou o texto a 6.232 palavras, e a versão final tem 6.231.
- **O que a revisão de texto mudou.** Houve frases reescritas em quase todos os parágrafos:
  - divisão de períodos longos (§2, §4, §6, §11, §14, §15, §17, §26, §28, §40, §42 e §43 da checagem, entre outros);
  - troca de palavras e de verbos de atribuição ("lembra" por "registra", "aponta", "ressalva" e "observa"; "dinheiro" por "verba"; "a autora correspondente" por "a primeira autora", ambas verdadeiras para Rotjan);
  - explicações novas para o leigo: o DOI, a licença CC BY 4.0, a milha náutica (1.852 metros), o nó, a sigla HOV, o DNA ambiental, a bioluminescência, a zona econômica exclusiva e o que é cientista-chefe;
  - acréscimos tirados da fonte: os tripulantes e cientistas do Tioga; a frase do manual sobre as propostas adicionais que o modelo do Schmidt Ocean Institute exige; o Falkor (too) como navio do Schmidt Ocean Institute; a Master Class definida já na abertura do parágrafo;
  - uma analogia nova para o sonar (o grito que volta de um paredão) e uma oração nova no fecho ("que quase ninguém verá com os próprios olhos");
  - três marcas "pelas contas da reportagem" trocadas por "Dividido um número pelo outro" (§6), "Num cálculo feito para esta reportagem" (§7) e "feitas as contas" (§20). Em §15, o cálculo do Atlantis continua com "Pelas contas da reportagem";
  - as conversões do mar territorial e da zona econômica exclusiva ficaram mais precisas: de "uns 22 km" e "cerca de 370 km" para 22,2 km e 370,4 km.
- **Conferência dessas frases contra a fonte.** Uma comparação automática das duas versões mostra que nenhum número da checagem mudou de valor. Saiu a repetição de "0,001%" no §7 ("esse teto"). Entraram 1.852, 22,2, 370,4 e "2023", na referência ao texto de 2023. Os números escritos por extenso que entraram (Tioga com dois tripulantes e de quatro a oito cientistas) conferem com a Tabela 2.1, que dá "Science: 4–8 multi-day vs. single day" (p. 8). As citações entre aspas são as mesmas da checagem. A única nova é a tradução livre da sigla COBRA, que não é citação da fonte. Foram conferidas, uma a uma, as frases reescritas que trazem número, nome, data, citação, causa ou grau de certeza:
  - 66% "de toda a superfície do globo" ("66% of our planet overall", p. 2), ligado aos 92,7% por "o que corresponde a", com a conta 0,927 × 0,71 = 0,658 da seção 5;
  - a representação "inédita" de 2025, ao estilo de Humboldt, "1800s naturalist" (p. 2);
  - o trabalho de campo que "às vezes se dá em águas de outros países" (p. 4);
  - a "fatia modesta" do calendário ("relatively small portion", p. 4);
  - as classes de navios e as 15 mil a 18 mil milhas "por viagem" (Quadro 2.1, p. 7);
  - os 40% a 60% dos leitos "nos navios grandes" (p. 8–9);
  - a velocidade dos ROVs, que "não passa de" 0,5 a 1 m/s (p. 11);
  - a frase sobre as propostas adicionais ("scientists need to write additional proposals to other entities", p. 19);
  - "duas das três semanas solicitadas" (p. 23);
  - "o resto é só logística" (p. 22);
  - a reunião com o operador "por volta de seis meses antes", "às vezes só a 90 dias" (p. 25);
  - o cronograma de 6 a 12 meses e de 1 a 2 meses (Tabela 4.1, p. 31);
  - o plano do dia "de preferência" com perspectiva de 48 horas ("It is best to have", p. 34);
  - os relatórios ao Departamento de Estado em 90 dias e 21 meses (p. 48);
  - as cartas sobre problemas graves de pessoal, com "integrantes da equipe científica" ("research personnel", p. 47);
  - a ferramenta de inteligência artificial (p. 52);
  - o disco compartilhado apagado e a nuvem (p. 54);
  - a tradição dos copos, que "ajuda a unir o grupo" e vira "lembrança da viagem" ("team-building activity", "unique mementos", Figura 8.2, p. 59);
  - o blog e a atividade entre o navio e a terra (p. 64);
  - a telepresença e a economia de custos (p. 66);
  - a Master Class (Frontiers).
  
  Tudo confere, com uma exceção, que foi corrigida:
  1. §44 da versão final (frase nova da revisão)
     - **Estava:** "O Brasil aparece duas vezes no guia."
     - **Ficou:** "Há também ligações com o Brasil."
     - **Motivo:** o manual só cita o Brasil uma vez, no Apêndice 3, com o Vital de Oliveira e o Alpha Crucis (p. 74). Fabiana Paula aparece na lista de bolsistas sem afiliação nem país. A ligação dela com a USP vem do artigo de 2023, e a frase da revisão atribuía ao guia duas menções ao país.
  
  Também por coerência com as edições de 9, 16 e 17 de dezembro, em que a coordenação fixou o nome "Fenda de Galápagos", "no Rifte de Galápagos" virou "na Fenda de Galápagos" no §46 da versão final e no título da fonte correspondente em editorial.json. A seção 3 acima, escrita antes, ainda diz "Rifte". O fato, a data e o local são os mesmos.
- **Auditoria da postagem curta e do kit.**
  - Foram conferidos contra a matéria e a fonte todos os números da postagem (onze autores, 200 metros, de 10 mil a mais de 100 mil dólares por dia, 4 mil por hora, cinco turmas de 2022 a 2026, 92,7%, 66%, 0,001%, 3.350 km², de 0,5 a 1 m/s, de 18 a 36 meses, 12 meses, 370 km, seis meses, mais de um ano, 3h, 15º dia, 1º de abril de 2027), os nomes, as datas e as duas citações. As citações são traduções fiéis (p. 1 e p. 29) e estão em aspas curvas.
  - Sem artigo científico, a postagem não tem linha da revista nem "segundo um novo estudo". O estágio está certo: manual publicado em dezembro de 2026 como suplemento da *Oceanography*, sem afirmar revisão por pares. O "Saiba mais" é o `url_principal` de fonte.json.
  - A palavra-chave "mar profundo" e as quatro secundárias aparecem no texto. As posições do briefing (antes dos parágrafos 1, 9 e 15) conferem com os marcadores.
  - Uma correção na postagem, no parágrafo 12 do corpo: "em que cientistas de países mais ricos fazem o trabalho de campo" virou "em que cientistas, em geral de países mais ricos, fazem o trabalho de campo". A definição citada pelo manual diz "typically from higher-income countries" (p. 18), e sem a ressalva a frase generalizava.
  - No kit, o título SEO, os alternativos, a linha fina, a meta-descrição, a chamada, a manchete, os três parágrafos do meta-texto e o briefing não prometem mais que a fonte e ficaram como estavam. O segundo alternativo usa aspas simples retas em ‘vila flutuante’, convenção aceita pelo blog para títulos SEO (formatos.md, seção 9).
  - Contagens regravadas: `seo.contagem_palavras` de 828 para 830, em kit.json, e `estimativa_palavras` de 6232 para 6231, em editorial.json.
- **Metadados.**
  - As 30 tags de `tags_blog` e de `tags_maiusculas` são idênticas e estão em maiúsculas.
  - fonte.json traz `veiculo_curto` ("Oceanography · suplemento (manual COBRA)") e `licenca_curta` publicáveis.
  - Os 14 créditos têm autor, ano (2026), veículo e estágio (*Oceanography* 39, suplemento 1, com DOI) e licença.
  - Nenhuma legenda cita figura pelo número do manual.
  - Nenhum arquivo da matéria traz caminho de máquina, e-mail ou anotação de trabalho.
- **Alterado por último sem nova conferência independente.** As três mudanças desta auditoria (a frase do Brasil, a ressalva da ciência de paraquedas e o nome "Fenda de Galápagos") e as contagens regravadas. Esta auditoria conferiu as três mudanças contra a fonte no momento da troca, e nada mais mudou depois disso.
- **Pendências.** A seção 4 continua valendo sem acréscimos. Nenhuma pendência nova surgiu nesta rodada.

Estado final: reportagem com 6.231 palavras, 48 parágrafos e 14 figuras; corpo da postagem com 830 palavras e 18 parágrafos, 837 palavras contando tudo (corpo, intertítulo e "Saiba mais"; sem linha da revista, por não haver artigo); validadores fonte, figuras, materia, editorial, kit e post aprovados, com 0 erro e 0 aviso.

Revisão final da edição (coordenação, 22 de dezembro de 2026): (1) post-blog.md, parágrafo 3 do corpo: "conta que muitos líderes aprenderam no próprio trabalho, com erros caros, num ofício em que cada dia de navio custa de 10 mil a mais de 100 mil dólares. No topo da faixa, são mais de 4 mil dólares por hora" → "relata que muitos líderes aprenderam no próprio trabalho, com erros caros, e que cada dia de navio custa de 10 mil a mais de 100 mil dólares. No topo, pelas contas da reportagem, são mais de 4 mil dólares por hora". O artigo de 2023 só dá o custo por dia ("$10,000-100,000+ USD per day", Frontiers, p. 8; "on the job", p. 2), e a divisão por 24 é conta da reportagem (seção 5), agora marcada como no §3 da matéria; "relata" evita o eco com "pelas contas". O parágrafo continua com 49 palavras. (2) post-blog.md, parágrafo 7: "Pelas nossas contas" → "Pelas contas da reportagem", a terceira pessoa da regra consolidada; o resto da frase ficou igual. A variante proposta por uma das lentes ("equivale a … da capital paulista") não foi adotada, para manter "município de São Paulo", o nome da matéria e da conta da seção 5. O parágrafo passa de 48 para 49 palavras. (3) post-blog.md, parágrafo 8: "As barreiras, segundo o texto, são a opacidade da superfície do oceano" → "As principais barreiras, segundo o texto, são a opacidade da superfície oceânica", porque o manual fala em "key barriers" e não fecha a lista (PDF p. 6, impressa 2). O parágrafo continua com 42 palavras. (4) fonte.json, licenca_curta: "CC BY 4.0 (texto e diagramas); fotos de terceiros: uso jornalístico com crédito" → "autores: CC BY 4.0; sonar: CC BY 2.0; demais imagens: uso jornalístico" (70 caracteres). A linha antiga deixava de fora a CC BY 2.0 da ilustração do sonar (fig06; "CC-BY-2.0", PDF p. 20, impressa 16) e chamava de foto o esquema da telepresença da NOAA (fig12, PDF p. 69, impressa 65). (5) figuras.json, alt da fig04, painel b: "uma garra inserindo um tubo numerado no sedimento" → "uma garra segurando um tubo transparente cheio de sedimento, com a ponta enterrada no leito, junto a dois cilindros pretos numerados 1 e 2". Na imagem, o tubo seguro pela garra não tem número, os números estão em dois outros testemunhadores, e não se vê se o tubo entra ou sai; a legenda original diz só "(b) ROV push core" (PDF p. 16, impressa 12). Isso corrige o que a seção 6 dava como conferido. Na conferência da rodada, "ao lado de … marcados com os números 1 e 2" virou "junto a … numerados 1 e 2", para o alt caber em 50 palavras, o teto de frase. (6) figuras.json, fig11: aspas retas trocadas por curvas no alt ("#OCTO ODYSSEY" → “#OCTO ODYSSEY”) e na legenda_pt ("encolhidos" → “encolhidos”), porque o montador não converte as aspas do alt nem as do título da galeria (PDF p. 63, impressa 59). (7) kit.json, seo.contagem_palavras: 830 → 831, número do validador depois da troca (2). Todos os achados confirmados foram aplicados, com uma só troca por problema onde as propostas se sobrepunham.

Estado final: reportagem com 6.231 palavras, 48 parágrafos e 14 figuras; corpo da postagem com 831 palavras e 18 parágrafos, 838 palavras contando tudo (corpo, intertítulo e "Saiba mais"; sem linha da revista, por não haver artigo); validadores fonte, figuras, materia, editorial, kit e post aprovados, com 0 erro e 0 aviso; alt da fig04 com 50 palavras.
