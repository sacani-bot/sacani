# VERIFICAÇÃO — matéria 01 (padrões de evidência, alegações de vida, Haqq-Misra) · edição de 24 de dezembro de 2026

Checagem feita em 25 de dezembro de 2026 contra o PDF integral do preprint arXiv:2612.31440v1 (13 páginas, 2 figuras, conferidas também como imagem), o registro do arXiv, o registro do arXiv de Meadows et al. (2022) e o registro do Crossref de Stevenson et al. (2025); "p. N" é a página do PDF, que coincide com a numeração impressa (a p. 1 não traz número).

## 1. Quanto foi conferido

- materia.md: cerca de 420 afirmações (números, datas, nomes, instituições, instrumentos, atribuições, relações de causa e efeito, os 56 trechos entre aspas, entre citações diretas e termos, e as 110 respostas sim, não ou incerto das duas figuras).
- figuras.json: cerca de 35 afirmações (legendas, textos alternativos, créditos, páginas, legendas originais).
- editorial.json: cerca de 25 afirmações (título, linha fina, chamada, tags, fontes).
- fonte.json: cerca de 25 campos (autoria, afiliação, estágio, identificadores, datas, licença, financiamento).
- Saldo: 14 erros ou imprecisões corrigidos, 10 suavizações, 5 acréscimos de completude, nenhum contexto externo acrescentado, 2 correções de metadados. Nenhum número da fonte estava trocado; os erros mais graves foram uma citação de Popper que perdia o "algumas" e virava afirmação universal, a faixa de 6 a 12 µm apresentada como alcance do instrumento MIRI (é a faixa das observações) e a alegação de DMDS datada de 2023 (veio em 2025).
- Validadores, depois das correções: materia APROVADO (6.555 palavras, 48 parágrafos, 2 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada com 6555.

## 2. Correções (como estava → como ficou)

Os parágrafos seguem a numeração final (o parágrafo do ALH 84001 e o da combinação Q4′ e Q5′ foram divididos em dois; os marcadores de figura não contam).

Erros e imprecisões

1. Citação de Popper (parágrafo 12). Estava: «Popper advertia, na página 37 de Conjectures and Refutations, que “teorias genuinamente testáveis, quando se descobre que são falsas, continuam sendo sustentadas por seus admiradores”». Ficou: «Popper advertia, num trecho de Conjectures and Refutations (p. 37) citado no artigo, que algumas “teorias genuinamente testáveis […]”». Motivo: o original diz «some “genuinely testable theories, when found to be false, are still upheld by their admirers”»; sem o "algumas", a frase vira afirmação sobre todas as teorias. A atribuição "citado no artigo" segue a ficha. p. 3.
2. Datação da alegação de K2-18 b (parágrafo 31). Estava: «Em 2023, Nikku Madhusudhan e colegas alegaram ter visto sulfeto de dimetila (DMS) e dissulfeto de dimetila (DMDS)». Ficou: «A partir de 2023, Nikku Madhusudhan e colegas alegaram […]». Motivo: o artigo atribui a alegação a Madhusudhan et al. (2023, 2025), e o DMDS aparece com os dados do MIRI de 2025 («evidence for DMS or DMDS»). p. 7.
3. Faixa do MIRI (parágrafo 31). Estava: «no alcance do instrumento de infravermelho médio MIRI, de cerca de 6 a 12 µm, e em 2025 relatou tê-la visto». Ficou: «na faixa das observações do instrumento de infravermelho médio MIRI, de cerca de 6 a 12 µm, e em 2025 relatou que esses dados traziam tal evidência, de DMS ou DMDS». Motivo: o artigo dá «the follow-up MIRI observations (∼6–12 µm)», a faixa daquelas observações, não o alcance do instrumento (que vai mais longe no infravermelho médio); e diz que Madhusudhan et al. (2025) «reported that the MIRI observations provide such evidence for DMS or DMDS». p. 7.
4. Sistemáticas (parágrafo 31). Estava: «esses dados sofrem de efeitos sistemáticos». Ficou: «sofrem de efeitos sistemáticos do instrumento». Motivo: «affected by instrumental systematics». p. 7.
5. NIRISS e NIRSpec (parágrafo 32). Estava: «Os espectrógrafos NIRISS e NIRSpec, de 0,9 a 5,2 µm, confirmam metano». Ficou: «As observações anteriores dos espectrógrafos NIRISS e NIRSpec, de 0,9 a 5,2 µm, confirmam metano». Motivo: «The earlier NIRISS and NIRSpec observations (0.9–5.2 µm)»; de novo, faixa das observações, não dos instrumentos. p. 7.
6. As 661 moléculas (parágrafo 32). Estava: «Pica-Ciamarra e colegas (2026) testaram 661 delas» (das "outras moléculas"). Ficou: «buscaram 661 moléculas». Motivo: «searched for 661 molecules and found that DMS was the only one with a consistent, if modest, preference»; o DMS está entre as 661. p. 7.
7. Previsão da destruição da fosfina pela luz solar (parágrafo 25). Estava: «ele deveria aparecer mais quando a região observada passa da noite para o dia». Ficou: «ele deveria ser detectado com mais facilidade quando a região observada passa da noite para o dia do que no sentido inverso». Motivo: a previsão é comparativa: «more readily detected as the observed part of the atmosphere moves from night into day than as it moves from day into night». p. 6.
8. Experimento de Golden e idade do ALH 84001 (parágrafo 21). Estava: «Golden e colegas fizeram esses minerais sem vida» e «Com eventos de quatro bilhões de anos». Ficou: «Golden e colegas produziram minerais semelhantes por um processo inorgânico» e «Com eventos de cerca de quatro bilhões de anos». Motivo: «produced similar carbonates, magnetite, and sulfides through a simple inorganic process»; «about four billion years ago». p. 5.
9. Posição do 1I/‘Oumuamua (parágrafo 23). Estava: «Com o objeto já fora do Sistema Solar». Ficou: «Com o objeto já longe, de saída do Sistema Solar». Motivo: o artigo fala da partida («The departure of 1I/’Oumuamua from the Solar System»); o objeto segue em trajetória de saída, inobservável, mas não "fora" do Sistema Solar. p. 5.
10. Coautoria com Vidal (parágrafo 46). Estava: «Pelo Crossref, Haqq-Misra assina o trabalho de Stevenson e colegas […] e um artigo de 2025 com Vidal». Ficou: «Pelo Crossref, Haqq-Misra assina o trabalho de Stevenson e colegas […]; pela lista de referências, assina também um artigo de 2025 com Vidal». Motivo: a coautoria com Vidal (Haqq-Misra, Vidal e Profitiliotis 2025, Acta Astronautica 229, 831) vem da lista de referências do próprio artigo; o registro do Crossref consultado é só o de Stevenson et al. (2025), que lista Kopparapu e Haqq-Misra entre os autores. p. 12.
11. Raios gama dos pulsares-aranha (parágrafo 36). Estava: «Raios gama batem com outra previsão […]» e «a previsão de que no máximo cerca de 50% dos raios gama variem a cada órbita». Ficou: «Segundo Vidal, observações recentes de raios gama batem com outra previsão […]» e «a previsão de que a fração da emissão de raios gama que varia a cada órbita não passe de cerca de 50%». Motivo: quem relata a concordância é Vidal (2026), sobre os dados de Satybaldiev et al. (2026); e a previsão é sobre «the fraction of gamma-ray emission that varies over each orbit». p. 8.
12. Teste do Wow! (parágrafo 47). Estava: na lista de testes, «e a busca por abrilhantamentos de nuvens de hidrogênio». Ficou: «[…], que testaria a explicação natural do Wow!, não a tecnológica». Motivo: o artigo diz que essa observação mostraria que um processo natural basta, mas a alegação «would still remain stranded rather than refuted»; sem a ressalva, a lista sugeria um teste da alegação. p. 5.
13. Bayes (parágrafo 45). Estava: «Muita gente julga essas alegações pelo teorema do matemático inglês Thomas Bayes». Ficou: «Muita gente não julga essas alegações por testes superados, e sim como descreve o teorema do matemático inglês Thomas Bayes». Motivo: «Many people do not evaluate claims of life detection by asking whether they have survived a test. Bayes’ theorem describes the practice of holding a degree of belief». p. 11.
14. Project Lost Light e placas simultâneas (parágrafo 30). Estava: «com métodos registrados de antemão e resultados nulos valendo tanto quanto os positivos» e «o que provaria o evento». Ficou: «com amostra e métodos registrados de antemão, e resultados nulos ou refutadores concorrem em igualdade de condições» e «o que provaria que o evento foi real». Motivo: «Each team is required to register its sample and methods in advance, and null and refuting results are equally eligible»; «would establish that the event was real». Também no parágrafo 37, «passariam por ser uma dupla» virou «passariam na Q4 por ser uma dupla», porque o exemplo do oxigênio com metano é sobre satisfazer a Q4 («would satisfy Q4»). pp. 7 e 9.

Suavização

15. Máxima das alegações extraordinárias (parágrafo 5). Estava: «ela não diz que tipo de evidência bastaria nem como comunicar». Ficou: «ela orienta pouco sobre o tipo de evidência que bastaria e sobre como comunicar». Motivo: «offers little guidance». p. 1.
16. Alegações recentes (parágrafo 8). Estava: «Nos casos recentes, a maioria dos cientistas fica cética». Ficou: «Em muitos casos recentes […]». Motivo: «Many more recent claims remain unresolved». p. 2.
17. Perclorato irradiado (parágrafo 16). Estava: «também explicam o LR». Ficou: «também podem explicar o LR». Motivo: «can also account for the LR results». p. 4.
18. Thomas-Keprta (parágrafo 21). Estava: «embora Thomas-Keprta e colegas vejam biologia em parte da magnetita». Ficou: «embora Thomas-Keprta e colegas sustentem que parte da magnetita é compatível com origem biológica». Motivo: «some of the magnetite is consistent with a biological origin». p. 5.
19. Hipótese de Loeb (parágrafo 22). Estava: «sem a nuvem de gás que empurra os cometas» e «propôs […] que fosse um artefato». Ficou: «sem a nuvem de gás visível […]» e «propôs […] que pudesse ser um artefato». Motivo: «without visible outgassing»; «may be a technological extraterrestrial artifact». p. 5.
20. Placas fotográficas (parágrafo 28). Estava: «Seriam, segundo o grupo, reflexos de objetos», «Hambly e Blair (2024) viram ali defeitos da emulsão, talvez da cópia» e «Busko achou nos transientes as aberrações ópticas de luz que passou pelo telescópio». Ficou: «Seriam compatíveis, segundo o grupo, com reflexos de objetos», «os atribuíram a prováveis defeitos da emulsão, talvez introduzidos na cópia» e «Busko sustentou que eles mostram as aberrações ópticas esperadas de luz que passou pelo telescópio». Motivo: «would be consistent with glint»; «argued that […] are likely to be emulsion defects that may have been introduced»; «argued that the transients show the optical aberrations expected». p. 6.
21. Mecanismo de Cann (parágrafo 30). Estava: «formaria corpos gelados refletores». Ficou: «poderia formar corpos gelados refletores». Motivo: «could aggregate into reflective icy bodies». p. 7.
22. Ideias de Vidal (parágrafo 35). Estava: «algumas estrelas binárias seriam organismos» e «Vidal propôs que pulsares-aranha seriam motores estelares para viajar até outras estrelas». Ficou: «poderiam ser organismos» e «Vidal propôs os pulsares-aranha como candidatos a motores estelares, sistemas que usariam a própria estrela para viajar até outras». Motivo: «might be living organisms»; «claimed that spider pulsars […] are candidate examples». p. 8.
23. Fatores de resolução (parágrafo 39). Estava: «O que separa resolvidos de abertos, conclui o autor, são fatores». Ficou: «O que parece separar resolvidos de abertos, segundo o autor, são fatores». Motivo: «appear to be distinguished […] by factors». p. 9.
24. Escolha dos casos (parágrafo 46). Estava: «a escolha dos onze casos não segue amostragem sistemática». Ficou: «o artigo não descreve um critério sistemático para escolher os onze casos». Motivo: o artigo fala apenas em «several historical and recent» alegações; a afirmação é da reportagem e foi reduzida ao que se pode verificar. p. 2.

Completude

25. ALH 84001 (parágrafos 20 e 21). Acrescentado: «O meteorito segue disponível para novas análises, mas cada processo abiótico demonstrado só mostra que a vida não é necessária para explicar uma feição. “Nenhuma análise do meteorito poderia mostrar que a vida estava ausente”, escreve Haqq-Misra.» Motivo: explica por que o caso está encalhado mesmo com a rocha disponível («No analysis of the meteorite could show that life was absent»). O parágrafo foi dividido em dois para não passar de 160 palavras. p. 5.
26. Candidatas a esfera de Dyson (parágrafo 33). Acrescentado: «(candidatas A a G)». Motivo: as letras G, D, E, B e C aparecem no parágrafo seguinte sem a lista completa («candidates A through G»). p. 7.
27. Troca da Q4 (parágrafo 40). Estava: «e o sinal estranho não deve pesar contra a alegação». Ficou: «e nem a estranheza do sinal nem uma hipótese de vida criada depois da observação devem enfraquecer a alegação». Motivo: «a claim should not be weakened because the signal is unfamiliar or because the life hypothesis was introduced after the observation». p. 10.
28. Combinação Q4′ e Q5′ (parágrafos 42 e 43). Acrescentado: «As encalhadas não satisfazem nenhuma das duas, as refutadas, no todo ou em parte, satisfazem a Q4′ mas não a Q5′, e as testáveis satisfazem a Q4′ e ficam incertas na Q5′.» Motivo: é o resultado central da proposta e estava só na legenda («the stranded claims satisfy neither question, the claims refuted in whole or in part satisfy Q4′ but not Q5′, and the testable claims satisfy Q4′ but remain unsure for Q5′»). Parágrafo dividido em dois. p. 10.
29. Altitude da fosfina (parágrafo 25). Estava: «perto de 55 quilômetros». Ficou: «perto de 55 quilômetros de altitude». Motivo: «at an altitude near 55 km». p. 6.

Contexto externo acrescentado

Nenhum.

Metadados

30. figuras.json, legendas. fig01: acrescentados os rótulos em inglês que aparecem na imagem (Yes, No, Unsure; Outcome; Refuted, Refuted in part, Testable, Stranded) e "As colunas Q1 a Q5"; «se a vida produziria aquilo» virou «se é provável que a vida produza aquilo» («Life likely to produce it?»). fig02: acrescentados os rótulos das colunas (Q3′ revised, Q4′ new, Q5′ revised), as cores com os rótulos em inglês, «com as mesmas respostas» para Q1 e Q2 («assessments carried over from Figure 1») e «no todo ou em parte» nas refutadas. pp. 4 e 10.
31. editorial.json. Chamada para redes: «conclui que só três caíram» virou «conclui que só três caíram, uma delas em parte» (as candidatas a esfera de Dyson estão como «Refuted in part», p. 4). estimativa_palavras: 6362 → 6555 (número do validador depois das correções).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado; conferido também contra matérias anteriores do Space Today quando indicado):

- Observatório de Lowell numa colina de Flagstaff, Arizona; Lowell americano; Giovanni Schiaparelli italiano; Alfred Russel Wallace naturalista.
- Mariner 4, da NASA, primeira sonda a sobrevoar Marte com sucesso (1965).
- Pousos das Viking em julho e setembro de 1976; carbono-14 como versão radioativa do carbono; regolito como solo solto; nomes Gilbert Levin e Patricia Straat.
- Phoenix, da NASA, achou perclorato em 2008 (o artigo cita Hecht et al. 2009, data da publicação); perclorato como sal oxidante.
- Vida terrestre usa quase só aminoácidos levógiros e açúcares dextrógiros.
- Big Ear como antena que varria o céu com a rotação da Terra; 1.420 MHz como frequência natural do hidrogênio; nomes Giuseppe Cocconi e Philip Morrison; magnetar como estrela de nêutrons de campo extremo.
- David McKay, da NASA; ALH 84001 recolhido na Antártida na temporada 1984-85 (como na edição de 17/12); hidrocarbonetos policíclicos aromáticos como orgânicos em anéis.
- 1I/‘Oumuamua achado em outubro de 2017 pelo Pan-STARRS1, no Havaí, primeiro objeto interestelar (como na edição de 11/12); aceleração ao se afastar do Sol; Avi Loeb, da Universidade Harvard; 3I/ATLAS achado em 2025.
- Fosfina anunciada em 2020 (artigo on-line em setembro de 2020; volume de 2021); Jane Greaves; JCMT (submilimétrico, Havaí); ALMA (Chile); SOFIA (NASA e DLR, Boeing 747).
- Parkes, de 64 metros, na Austrália; Proxima Centauri a cerca de 4,2 anos-luz; Breakthrough Listen lançado em 2015 com recursos de Yuri Milner; explicação da intermodulação.
- Sputnik 1 lançado pela União Soviética em 4 de outubro de 1957; Observatório Palomar, na Califórnia; Beatriz Villarroel; órbita geossíncrona a cerca de 35.800 km; Hamburgo, na Alemanha.
- Nikku Madhusudhan; subnetuno; K2-18 b a cerca de 124 anos-luz (como na edição de 12/12); espectro de transmissão; Sara Seager.
- Freeman Dyson físico; Projeto Hephaistos da Universidade de Uppsala, na Suécia (como na edição de 15/12); Gaia europeu, 2MASS, WISE da NASA; anã M.
- Escala de Kardashev; definição de pulsar; pulsares de milissegundo com centenas de voltas por segundo; PSR J1959+2048 como o primeiro pulsar viúva-negra.
- Karl Popper (1902-1994), austro-britânico; Carol Cleland, filósofa; Thomas Bayes, matemático inglês do século XVIII; escala de Rio revista por Forgan et al. (2019), a "Rio 2.0".
- Victoria Meadows, da Universidade de Washington; oficina virtual de 19 a 22 de julho de 2021; relatório de 86 páginas; 75 autores; envio ao arXiv em 25 de outubro de 2022: tudo conferido no registro do arXiv de Meadows et al. (2022).

Confiança alta, mas confirmada nesta checagem só por resumo de busca:

- Máxima "alegações extraordinárias exigem evidências extraordinárias" popularizada por Carl Sagan (livro de 1979 e série Cosmos, de 1980), com formulações anteriores (Marcello Truzzi). O texto deixa claro que o artigo a cita sem autoria.
- Cena final: Jerry Ehman revisou a impressão do Big Ear dias depois da detecção (15 de agosto de 1977), circulou a sequência 6EQUJ5, que registra a variação de intensidade do sinal, e escreveu "Wow!" na margem.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint submetido à The Open Journal of Astrophysics, sem revisão por pares (campo Comments do arXiv). Pode mudar com aceite, revisão ou nova versão. Versão conferida: v1, enviada em 18 de dezembro de 2026; o cabeçalho "Version December 22, 2026" e o rodapé do modelo LaTeX da revista são da compilação do PDF, não de publicação.
2. Licença e direitos das figuras: CC BY 4.0 na versão do arXiv; as duas figuras entram inteiras, sem retoque, com o crédito da ficha. A imagem de destaque do post do Astrobiology.com (cópia recortada da Figura 2) não foi usada.
3. Inconsistência da fonte, fosfina (p. 6): a abundância inicial de até 20 ppb foi revista para cerca de 1 ppb, e logo adiante uma análise preliminar do JCMT «suggests a broadly consistent abundance of about 0.3 ppm at an altitude near 55 km». 0,3 ppm equivalem a 300 ppb; o artigo não diz consistente com quê. A matéria reproduz o valor como está, sem converter nem harmonizar.
4. Inconsistência entre resumo e corpo, esferas de Dyson: o resumo e a conclusão (pp. 1 e 11) falam em «several Dyson sphere candidates» refutadas; o corpo (p. 8) diz «at least three of the seven» (G, D e E), com B e C apenas suspeitas, e a figura marca «Refuted in part». A matéria usa "pelo menos três das sete" e "em parte".
5. Inferências da reportagem, marcadas no texto: quatro bioassinaturas e sete tecnoassinaturas (parágrafo 4; o artigo não tabula, mas diz que a Q4 é incerta "para todas as bioassinaturas", p. 9); "cinco das sete estão sob suspeita ou já caíram" e "o artigo não comenta A e F" (parágrafo 34); contagens de Q4′ e Q5′ (parágrafo 43). As contagens saem das palavras impressas na Figura 2 (um quadro com texto, não um gráfico), sem leitura aproximada.
6. Leitura da reportagem sem marca explícita: "Os anos do quadro marcam as alegações e podem diferir da data da descoberta" (parágrafo 13). Exemplos: 1I/‘Oumuamua aparece em 2018 (achado em 2017) e o BLC-1 em 2021 (detectado em 2019).
7. Avaliação da reportagem sobre o próprio artigo (parágrafo 46): julgamentos qualitativos de um autor, sem protocolo de pontuação nem avaliadores independentes. Corresponde ao que o artigo mostra, mas é juízo da redação. Relações do autor (coautoria de Stevenson et al. 2025 pelo Crossref; artigo de 2025 com Vidal pela lista de referências) entram como fato, sem insinuação; o artigo não traz declaração de conflito de interesses.
8. Contexto confirmado só por resumo de busca: a atribuição da máxima a Carl Sagan e a cena de Jerry Ehman (seção 3). O detalhe "caneta vermelha" é do conhecimento da redação e não apareceu no resumo de busca; se houver dúvida, pode ser trocado por "circulou".
9. Muitos trabalhos que sustentam as avaliações são preprints, segundo a lista de referências (Spacek et al. 2026, Méndez et al. 2025, Zackrisson et al. 2026, Korn et al. 2026, Cann 2026, Doherty 2026, Hayes 2026, Busko 2026a, Yang e Villarroel 2026, Villarroel et al. 2025a, 2026a e 2026b, Hu et al. 2025, além do próprio Meadows et al. 2022), e Vidal (2026) é um pôster. Nenhum foi baixado; tudo vai "segundo o artigo".
10. Meadows et al. (2022): 75 autores contados nos metadados do registro do arXiv (a linha de exibição da página pode mostrar outro número); "86 pages" vem do campo Comments da versão 2, de 8 de dezembro de 2022. A matéria diz "proposto em 2022" (parágrafo 2), como o próprio artigo ("developed by Meadows et al. (2022)"), e explica no parágrafo 6 que a oficina foi em 2021.
11. Endereços que não abriram ou não foram tentados: o site da revista (astro.theoj.org) não está entre os hosts liberados e não foi tentado; o endereço do Project Lost Light, na nota de rodapé da p. 7, não foi consultado; nada foi baixado do Astrobiology.com nesta etapa.
12. Data do Wow!: o artigo dá só "agosto de 1977"; a matéria segue assim no corpo e não usa o dia 15 (que aparece na edição de 23/12).

## 5. Contas refeitas

- Canais de Marte: de 1906 (livro de Lowell) a 1965 (Mariner 4) são 1965 − 1906 = 59 anos, coerente com "cerca de sessenta anos" do artigo.
- "Setenta anos depois do livro de Lowell": 1976 − 1906 = 70 anos. Confere.
- Wow!: de 1977 a 2026 são 2026 − 1977 = 49 anos, coerente com "quase cinquenta anos" (usado duas vezes).
- Placas "da década de 1950" e "o céu de setenta anos atrás" (p. 7): de 1950 a 1957 até 2026, 69 a 76 anos. Confere.
- 20 ppb = 20 partes por bilhão = 20 moléculas em cada bilhão. Confere.
- Pelas contas da reportagem (não usado no texto), 0,3 ppm = 0,3 × 1.000 = 300 ppb, 15 vezes os 20 ppb iniciais (300 ÷ 20) e cerca de 300 vezes o valor revisto de cerca de 1 ppb.
- 1 µm = 10⁻⁶ m = 10⁻³ mm, um milésimo de milímetro. Confere.
- 1 MHz = 10⁶ hertz, um milhão de oscilações por segundo. Confere.
- Órbita geossíncrona: cerca de 35.786 km de altitude, arredondados para 35.800 km. Confere.
- Figura 1, Q4: incerto em 6 (Viking, ALH 84001, fosfina, K2-18 b, esferas de Dyson, pulsares), sim em 4 (Wow!, 1I/‘Oumuamua, BLC-1, placas), não em 1 (canais); 6 + 4 + 1 = 11. Confere com "seis dos onze" e "as quatro".
- Figura 1, Q1 e Q2 ambas "sim": Viking, 1I/‘Oumuamua e pulsares-aranha, 3 casos. Confere.
- Figura 1, pares idênticos: Wow! e BLC-1 (sim, não, não, sim, não); ALH 84001 e esferas de Dyson (sim, não, não, incerto, não); Viking e pulsares (sim, sim, não, incerto, não). Três pares, seis casos; só o último com o mesmo desfecho. Confere.
- Figura 1, linha só de "não": apenas os canais de Marte. Confere com "a única só de negativas".
- Desfechos: 3 refutadas (uma em parte) + 5 testáveis + 3 encalhadas = 11; abertas = 5 + 3 = 8. Confere.
- Figura 2, Q4′: sim em 8 (canais, Viking, fosfina, BLC-1, placas, K2-18 b, Dyson, pulsares), não em 3 (Wow!, ALH 84001, 1I/‘Oumuamua). Q5′: incerto em 5 (Viking, fosfina, placas, K2-18 b, pulsares), não em 6, sim em nenhum. 8 + 3 = 11 e 5 + 6 = 11. Confere com o parágrafo 43.
- Figura 2, pares idênticos: Viking e pulsares (sim, sim, não, sim, incerto); Wow! e ALH 84001 (sim, não, não, não, não); BLC-1 e Dyson (sim, não, não, sim, não). Nenhum outro par coincide. Confere.
- Esferas de Dyson: caídas G, D e E (3) + suspeitas B e C (2) = 5 de 7; restam A e F, não comentadas. Confere com a conta marcada no parágrafo 34.
- Bioassinaturas e tecnoassinaturas: 4 (Viking, ALH 84001, fosfina, K2-18 b) + 7 (canais, Wow!, 1I/‘Oumuamua, BLC-1, placas, Dyson, pulsares) = 11. Confere com a conta marcada no parágrafo 4.

## 6. Figuras

- fig01 (Figura 1, p. 4): recorte conferido contra a página, com as 11 linhas, as colunas Year, Claim, Q1 a Q5 e Outcome e os subtítulos das perguntas, sem texto vizinho. Cada uma das 55 respostas e dos 11 desfechos foi conferida contra o texto das seções 3.1 a 3.11; todas coincidem. Legenda própria corrigida (item 30); afirmações conferidas: julgamentos com o conhecimento atual, Q3 a Q5 condicionais, cores, desfechos e nenhuma alegação com Q3 ou Q5 satisfeitas. Marcador depois do parágrafo 13 (definição dos três desfechos e das respostas condicionais) e antes do parágrafo 14, que lê a primeira linha do quadro: posição correta.
- fig02 (Figura 2, p. 10): recorte manual conferido; começa nos rótulos revised, new e revised e termina na linha dos pulsares-aranha, sem o parágrafo de texto de cima. As 55 respostas e os 11 desfechos foram conferidos contra a p. 10 e contra os critérios do texto. Legenda própria corrigida (item 30). Marcador depois do parágrafo 41 (critérios de Q3′, Q4′ e Q5′) e antes do parágrafo 42 (o que muda no segundo quadro): posição correta.
- Nenhuma legenda cita figura do artigo pelo número. Crédito das duas no formato da ficha: "Crédito: Haqq-Misra (2026), preprint submetido ao The Open Journal of Astrophysics, arXiv:2612.31440 · CC BY 4.0". Os textos alternativos descrevem corretamente as imagens.
