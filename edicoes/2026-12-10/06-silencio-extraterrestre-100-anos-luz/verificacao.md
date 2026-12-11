# VERIFICAÇÃO — matéria 06 (o silêncio extraterrestre num raio de 100 anos-luz) · edição de 10 de dezembro de 2026

Checagem feita em 11 de dezembro de 2026 contra o texto integral do preprint de Geoffrey W. Marcy, "Extraterrestrial Silence within 100 Light-Years Despite Earth's Detectable Biosphere" (arXiv:2612.12114v1, 14 páginas, PDF conferido página a página, com tabelas, eixos das figuras e equações lidos na própria página), a página do registro no arXiv (data de envio, categorias, comentários e licença), o post do Astrobiology.com de 10 de dezembro de 2026 e as quatro imagens extraídas; "p. N" indica a página N do PDF, conforme a numeração impressa no rodapé ("Page N"). Para o contexto da busca do MeerKAT, a referência é a matéria publicada pelo Space Today na edição de 7 de dezembro de 2026.

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações (números, unidades, conversões, datas, nomes, instrumentos, instituições, atribuições ao autor, relações de causa e efeito, citações entre aspas e comparações da reportagem).
- figuras.json: cerca de 45 (quatro legendas, textos alternativos, rótulos, páginas, legendas originais e créditos), com cada imagem aberta e comparada com a página do PDF.
- editorial.json: cerca de 45 (título, linha fina, chamada para redes, 30 tags, nível técnico e as três fontes com papéis e endereços).
- fonte.json: cerca de 20 (títulos, autoria, afiliação, veículo, identificadores, data, categorias, licença, crédito, financiamento, conflito de interesses e citação completa).
- Total aproximado: 410 afirmações.
- Saldo: 9 erros ou imprecisões corrigidos (a troca de "chegou" por "foi captado", no item 8, também suaviza o texto), 6 suavizações, 5 acréscimos de completude, nenhum contexto externo novo e 2 ajustes de metadados. Nenhum parágrafo passou de 160 palavras (o maior ficou com 155); o texto segue com 45 parágrafos.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.625 palavras, 45 parágrafos, 4 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (4 figuras); `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada para 5625.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 35 (sondas em órbita alta). Estava: "mesmo um telescópio de 10 metros, no limite teórico, distinguiria ali apenas detalhes maiores que uns 2 metros." Ficou: "distinguiria na órbita geoestacionária apenas detalhes maiores que uns 2 metros." Motivo: "ali" estendia a conta a toda a faixa de 10.000 a 40.000 quilômetros citada pelo artigo (p. 6); os 2 metros valem perto dos 36.000 quilômetros, e a 10.000 quilômetros o mesmo telescópio separaria cerca de 0,7 metro (ver seção 5).
2. Parágrafo 32 (buscas ópticas). Estava: "a caça a pulsos ópticos de nanossegundos feita em Harvard no início dos anos 2000." Ficou: "a caça a pulsos ópticos de nanossegundos de Harvard e do Smithsonian, relatada em 2001." Motivo: a referência 34 (p. 13) é o relato de 2001 da busca "at Harvard-Smithsonian"; a busca dirigida começou em outubro de 1998, segundo a página do projeto de SETI óptico de Harvard (confirmado em busca na web).
3. Parágrafo 44 (próximos passos). Estava: "dariam à humanidade a capacidade de fazer com as 1.400 estrelas vizinhas o que o artigo imagina que elas poderiam ter feito conosco." Ficou: "começariam a dar à humanidade a capacidade que o artigo atribui aos vizinhos, a de procurar sinais de vida em planetas de estrelas próximas." Motivo: o artigo não diz que o Habitable Worlds Observatory ou o LIFE examinariam as 1.400 estrelas (p. 1–2 e p. 6), e "elas" tinha como referente as estrelas, não as civilizações.
4. Parágrafo 7 (Fig. 1). Estava: "a barra mais alta [...] chega perto de 100 milhões, em leitura do gráfico feita pela reportagem." Ficou: "fica na casa das dezenas de milhões, pouco abaixo da marca de 100 milhões, em leitura aproximada do gráfico feita pela reportagem." Motivo: medida nos pixels da imagem, a barra de Gajjar et al. 2021 fica perto de 6 × 10⁷ estrelas, abaixo da marca de 10⁸ (Fig. 1, p. 4).
5. Parágrafo 37 (o caso dos 50 anos-luz). Estava: "A 50 anos-luz, o argumento fica mais incisivo." Ficou: "A menos de 50 anos-luz, o argumento fica mais incisivo." Motivo: o artigo fala de civilizações "within 50 ly" (p. 6).
6. Parágrafo 41 (limites declarados). Estava: "Entre as referências da passagem está a hipótese da estivação". Ficou: "A passagem cita a hipótese da estivação". Motivo: a frase do artigo cita uma única referência, a de número 45 (p. 7).
7. Parágrafo 19 (EIRP). Estava: "Em 1 gigahertz, os 32 megawatts equivalem a 3,5 × 10²¹ watts." Ficou: "equivalem a uma EIRP de 3,5 × 10²¹ watts." Motivo: sem a sigla, a frase podia ser lida como se a potência real fosse de 3,5 × 10²¹ watts; o valor é a potência isotrópica equivalente da Tabela 1 (p. 3).
8. Parágrafo 45 (fecho). Estava: "bastaria a eles um transmissor com uma fração da potência de uma grande usina [...]. Nenhum chamado chegou, nem aos radiotelescópios [...]". Ficou: "bastaria a eles um transmissor de algumas dezenas de megawatts, uma fração da potência de uma grande usina, [...]. Nenhum chamado foi captado, nem pelos radiotelescópios [...]". Motivo: a conta de Marcy é a das dezenas de megawatts (p. 1 e p. 6); a comparação com a usina é da reportagem. "Chegou" afirmava algo que os dados não mostram: o artigo registra não detecções nas bandas e épocas observadas (p. 3).
9. figuras.json, fig01, legenda_pt. Estava: "Cada barra colorida é um levantamento, identificado por autores e ano". Ficou: "Cada cor corresponde a um levantamento, identificado por autores e ano na legenda à direita (alguns ocupam mais de uma barra, e um deles aparece como ponto)". Motivo: na imagem (p. 4), Traas et al. 2021 e Manunza et al. 2025 têm duas barras cada, e Anderson et al. 2025 é um ponto.

### Suavização

10. Parágrafo 1 (abertura). Estava: "cada peça dela se apoia em tecnologia que a humanidade já opera ou projeta." Ficou: "cada peça dela é uma extrapolação modesta de tecnologia que a humanidade já opera ou projeta." Motivo: o interferômetro da cena tem 1 quilômetro de linha de base, contra até 0,6 quilômetro do LIFE, e o modelo supõe tecnologia "2–10 times more capable" que a humana (p. 1–2).
11. Parágrafo 3 (a cadeia de condições). Estava: "ela terá notado há muito tempo que a Terra abriga vida." Ficou: "ela poderia ter notado". Motivo: o artigo usa "could detect" e "could have detected" (p. 1).
12. Parágrafo 9 (zona habitável). Estava: "onde um planeta manteria água líquida." Ficou: "onde um planeta poderia manter água líquida na superfície." Motivo: definição condicional; o artigo fala apenas em "viable habitable zone" (p. 3).
13. Parágrafo 33 (2MASS). Estava: "e as que exibiam excesso de infravermelho acabaram explicadas por poeira, anãs marrons ou galáxias ao fundo." Ficou: "entre elas objetos com excesso de infravermelho que acabaram explicados por poeira, anãs marrons ou galáxias ao fundo." Motivo: o artigo diz "including infrared-excess objects subsequently explained", sem afirmar que todos foram explicados (p. 5).
14. Parágrafo 33 (rajadas rápidas). Estava: "clarões de milissegundos vindos de outras galáxias." Ficou: "vindos, em geral, de outras galáxias." Motivo: contexto externo; ao menos uma rajada parecida foi associada a um magnetar da própria Via Láctea, em 2020, e a afirmação absoluta não se sustenta.
15. Parágrafo 36 (resolução e origem). Estava: "E uma resolução de alguns metros não classifica a origem de nada." Ficou: "E uma resolução de alguns metros não basta para classificar com segurança a origem de um objeto, porque não revela detalhes estruturais que demonstrem construção não humana." Motivo: tradução fiel de "does not provide a reliable classifier of origin, i.e. structural details demonstrating a non-human construction" (p. 8).

### Completude

16. Parágrafo 9. Acrescentado: "e gravidade superficial entre 3,0 e 5,0 na escala logarítmica que os astrônomos chamam de log g." Fonte: Apêndice B.1 (p. 11).
17. Parágrafo 17. Estava: "e manter faróis quase sempre ligados para eles." Ficou: "manter faróis quase sempre ligados para eles e despachar naves." Fonte: "directing high-duty-cycle beacons toward them and dispatching spacecraft" (p. 6).
18. Parágrafo 25. Acrescentado: "A tabela do artigo inclui ainda o TGSS, do indiano GMRT, o WENSS, do holandês Westerbork, e o SUMSS, do australiano Molonglo, com limites de 2 a 3,5 milijanskys." Fonte: Tabela 2 (p. 5).
19. Parágrafo 33. Estava: "Esses levantamentos, nas palavras do autor, 'descobriram [...]'". Ficou: "Os levantamentos astronômicos comuns, que cobrem do rádio aos raios gama, 'descobriram [...]', escreve Marcy no resumo." Fonte: resumo (p. 1); a frase original se refere aos levantamentos "from radio waves to gamma rays", dado que faltava na matéria, e a citação passa a ter local identificado.
20. Parágrafo 32. Acrescentado ao exame das 2.821 estrelas do HARPS: "divulgado como preprint em 2025". Fonte: referência 36 (p. 14), arXiv 2025.

### Contexto externo acrescentado

Nenhum. As correções 2 e 14 apoiam-se em contexto externo, mas só para corrigir ou matizar o que o texto já dizia.

### Metadados

21. editorial.json: estimativa_palavras de 5520 para 5625, número do validador.
22. fonte.json, editorial.json (exceto a estimativa) e as demais legendas de figuras.json: conferidos sem alteração. Título, autor único, afiliação, identificador arXiv:2612.12114v1, DOI 10.48550/arXiv.2612.12114, envio em 7 de dezembro de 2026, categorias physics.pop-ph e astro-ph.IM, licença CC BY-NC-SA 4.0 e "14 pages, 3 tables, 4 figures" batem com o PDF e com a página do arXiv.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos por conhecimento de referência):
- Almoço de Enrico Fermi em Los Alamos, 1950; Michael Hart, 1975, no Quarterly Journal of the Royal Astronomical Society (o periódico consta da referência 19); a tese de Hart de que a melhor explicação é não haver outras civilizações avançadas na Galáxia.
- Cocconi e Morrison, 1959, perto dos 1.420 megahertz do hidrogênio; Projeto Ozma, 1960, antena de 26 metros em Green Bank, Tau Ceti e Epsilon Eridani; Charles Townes como um dos inventores do maser; "masers ópticos" como nome antigo dos lasers.
- Breakthrough Listen: anunciado em julho de 2015 por Yuri Milner, 100 milhões de dólares para dez anos; Green Bank (100 metros, Virgínia Ocidental) e Parkes (64 metros, Austrália).
- Jansky = 10⁻²⁶ W m⁻² Hz⁻¹; ano-luz ≈ 9,46 trilhões de quilômetros; unidade astronômica ≈ 150 milhões de quilômetros; segundo de arco = 1/3.600 de grau; um angstrom = 0,1 nanômetro; declinação como latitude celeste.
- Gaia (ESA), lançado em dezembro de 2013; DR3 em junho de 2022.
- Habitable Worlds Observatory em estudo pela NASA, recomendado pelo levantamento decenal de 2021; LIFE coordenado a partir da ETH Zurich; Terrestrial Planet Finder (NASA) e Darwin (ESA) estudados nas décadas de 1990 e 2000 e nunca construídos; interferometria de anulação proposta por Ronald Bracewell em 1978.
- Fotossíntese mantendo o oxigênio; oxigênio e metano fora de equilíbrio; Grande Evento de Oxidação há cerca de 2,4 bilhões de anos e níveis próximos dos atuais só nas últimas centenas de milhões de anos; a Terra emite seu calor perto de 10 micrômetros.
- VLA com 27 antenas no Novo México; ngVLA como sucessor proposto; SKA em construção na Austrália e na África do Sul; Itaipu com 14.000 megawatts instalados; FAST com 500 metros; Arecibo em Porto Rico; TESS da NASA; MWA australiano, LOFAR europeu, GMRT indiano, Westerbork holandês, Molonglo australiano; HARPS do ESO; Keck de 10 metros no Maunakea.
- Efeito Doppler e deriva de frequência; prisma objetivo; esfera de Dyson (Freeman Dyson, 1960); WISE da NASA; pulsares desde 1967 e o apelido LGM-1; quasares movidos por buracos negros; rajadas rápidas de milissegundos, em geral extragalácticas.
- Voyager 1 a cerca de 17 quilômetros por segundo; satélites GPS a cerca de 20.200 quilômetros; órbita geoestacionária a 35.786 quilômetros.
- Hipótese da estivação, de Anders Sandberg e colegas (a referência 45 traz "A. Sandberg, et al."; o prenome é conhecimento de referência).

Confiança alta, confirmada também em busca na web nesta etapa (só pelo resumo dos resultados):
- AN/FPS-85: radar de vigilância espacial na base aérea de Eglin, na Flórida, operado hoje pela Força Espacial dos EUA, 442 megahertz e 32 megawatts de pico.
- Busca dirigida de pulsos ópticos de Harvard e do Smithsonian iniciada em outubro de 1998 (relato de 2001, referência 34).

Confiança média:
- "Faixa de menor ruído natural para antenas em solo" para 1–10 gigahertz (parágrafo 7): é a chamada janela de micro-ondas terrestre, limitada pela emissão da Galáxia nas frequências baixas e pela atmosfera nas altas. Conceito corrente em SETI, mas não está no artigo.
- Dados da busca do MeerKAT (18 aglomerados, perto de dois trilhões de estrelas, EIRP de 5 × 10²⁸ watts ou mais), tirados da matéria do Space Today de 7 de dezembro de 2026; o artigo original não foi reaberto nesta etapa.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint, versão v1 (7 de dezembro de 2026), ainda sem revisão por pares. Números, tabelas e conclusões podem mudar numa versão nova ou na publicação em revista; a checagem vale para a v1.
2. Licença e direitos das figuras: CC BY-NC-SA 4.0. A cláusula NC (uso não comercial) precisa ser avaliada diante de qualquer monetização da newsletter ou do blog, e a cláusula SA (compartilhamento pela mesma licença) se aplica a adaptações das figuras. As quatro figuras entram inteiras, sem recorte de painéis nem retoque.
3. Material de terceiros na Fig. A.3 (fig04): o espectro de base é de Klein et al. (2021), publicado em The Astrophysical Journal 914:61, cujo cabeçalho aparece na imagem. A licença do preprint de Marcy pode não cobrir os direitos desse material de terceiros; convém confirmar antes de publicar.
4. Valores lidos em gráficos, não escritos no texto da fonte: a barra mais alta da Fig. 1 (Gajjar et al. 2021, perto de 6 × 10⁷ estrelas, parágrafo 7 e legenda); "quase todas as barras entre 1 e 10 gigahertz" (parágrafo 7); o pico sintético "entre 3.133 e 3.134 angstroms" e as quedas "em torno de 3.130 angstroms" da Fig. A.3 (parágrafo 30 e legenda).
5. Inconsistências da fonte: (a) o texto e o Apêndice B.2 dão θ = λ/b, mas as larguras de feixe e as pegadas das Tabelas 1 e A.1 correspondem a 1,22λ/b, e os fluxos tabelados ficam 6% a 9% acima do recálculo direto (a matéria registra isso no parágrafo 42); (b) o resumo da página do arXiv e do post fala em "spectroscopy of hundreds of thousands of nearby stars", enquanto o resumo do PDF diz só "nearby stars" (a matéria segue o PDF); (c) "mais de 6.000" estrelas do Keck no texto (p. 5) contra 5.600 no título da referência 31 (a matéria atribui cada número à sua origem); (d) limiares típicos de 5–20 Jy na legenda da Fig. 1 contra 4 a 25 Jy no texto (p. 3–4); (e) a legenda interna da Fig. 1 escreve "Shiekh et al. 2020" (a referência 16 é de Sheikh), e seis dos 13 levantamentos da figura não estão na lista de referências; (f) cerca de 1.400 no corpo e 1.418 no apêndice; a Fig. A.1 parece ter mais pontos que 1.418 estrelas; (g) o critério log g 3,0–5,0 do Apêndice B.1 admite estrelas mais evoluídas que as de sequência principal; (h) o texto cita o FAST entre as buscas de 7–25 Jy, mas as referências daquela frase (6, 7 e 16) são da Sardenha, do SETI@home (Arecibo) e do Green Bank; (i) a Via Láctea "100.000 vezes maior em volume" é estimativa do autor: com um disco de 100 mil anos-luz de diâmetro e mil de espessura, a razão para a esfera de 100 anos-luz daria cerca de 1,9 milhão; a matéria mantém a frase entre aspas, atribuída a Marcy.
6. Afirmações do artigo sem cálculo de apoio: o caso dos 50 anos-luz (luzes das cidades, cidades e monumentos registrados há mais de 2.000 anos, gases industriais, resposta no século XX), p. 6. A matéria já as apresenta como argumento do autor (parágrafo 37).
7. Inferências da redação, todas marcadas no texto como conta ou cálculo da reportagem: a pegada de 2,31 ua cobrindo a órbita da Terra o ano inteiro; Itaipu mais de 400 vezes o transmissor; o farol mais de um bilhão de vezes acima do limiar do Breakthrough Listen; centenas de milhares de vezes acima do NVSS; 50 milhões e 10 mil vezes a 500 anos-luz; 600 mil fótons por segundo num espelho de 10 metros; a moeda a 170 quilômetros; a Voyager 1; a resolução de 2 metros na órbita geoestacionária; a travessia da esfera em 1,25 milhão de anos; o farol de Marcy com 14 milhões de vezes menos EIRP que o limite do MeerKAT.
8. Contexto confirmado só pelo resumo de resultados de busca: AN/FPS-85 em Eglin e o início da busca óptica de Harvard em 1998 (seção 3).
9. A afiliação do autor e as declarações de financiamento seguem apenas o texto do artigo, como pede a ficha; não houve apuração biográfica.
10. Endereços: nenhuma página nova foi aberta nesta etapa além da busca na web; a checagem usou as cópias do PDF, da página do arXiv e do post baixadas na apuração. Nenhum endereço deixou de abrir.
11. Versão conferida: arXiv:2612.12114v1, PDF de 14 páginas.
12. Numeração dos parágrafos (acrescentado na auditoria final): os números citados nesta seção e nas seções 2, 5 e 6 são os da versão conferida, de 45 parágrafos. Na versão publicada, de 47, valem os mesmos números até o 25; daí em diante, ver a tabela de correspondência na seção 7 (por exemplo, o parágrafo 30 citado no item 4 é hoje o 31; o 37 do item 6, o 39; o 42 do item 5, o 44).
13. Contexto externo acrescentado na revisão de texto, depois da checagem, e conferido na auditoria final só por conhecimento de referência (confiança alta; lista na seção 7).
14. Teto da postagem curta: com corpo, intertítulo, linha da revista e "Saiba mais", ela soma 849 palavras, uma abaixo do teto de 850. Qualquer acréscimo na edição precisa vir com corte equivalente.

## 5. Contas refeitas

- Ano-luz: 9,4607 × 10¹² quilômetros; 100 anos-luz = 9,46 × 10¹⁴ quilômetros, "uns 946 trilhões" (parágrafo 8). Confere.
- Separação Terra–Sol vista de 100 anos-luz: 100 anos-luz = 30,66 parsecs; 1 ua / 30,66 pc = 0,0326 segundo de arco ≈ 0,033 (p. 2). Confere.
- Resolução do interferômetro: λ/b = 10 × 10⁻⁶ m / 1.000 m = 1 × 10⁻⁸ rad × 206.265 = 0,00206 segundo de arco ≈ 0,002 (p. 2). Confere. Razão: 0,033 / 0,002 = 16,5, "cerca de 16 vezes" (parágrafo 13). Confere.
- Moeda: 0,033 segundo de arco = 0,033 / 206.265 = 1,6 × 10⁻⁷ rad; 2,7 cm / 1,6 × 10⁻⁷ = 168,8 quilômetros, "170 quilômetros". Confere.
- Itaipu: 14.000 MW / 32 MW = 437,5, "mais de 400 vezes". Confere.
- EIRP em 1 GHz: λ = 0,2998 m; G = (π × 10⁶ m / 0,2998 m)² = (1,048 × 10⁷)² = 1,098 × 10¹⁴; 3,2 × 10⁷ W × 1,098 × 10¹⁴ = 3,51 × 10²¹ W (Tabela 1: 3,5 × 10²¹). Confere; nas demais frequências, 3,51 × 10¹⁷ a 3,51 × 10²⁵ W. Confere.
- Largura do feixe em 10 MHz: λ/b = 29,98 m / 10⁶ m = 3,0 × 10⁻⁵ rad = 6,18 segundos de arco; 1,22 × 6,18 = 7,54 (Tabela 1: 7,54). Pegada: 3,0 × 10⁻⁵ × 9,46 × 10¹⁴ km = 2,84 × 10¹⁰ km = 189,6 ua; × 1,22 = 231,3 ua (Tabela 1: 230,66). Daí a observação de que a tabela usa 1,22λ/b.
- Fluxos em 1 GHz pela fórmula declarada: Sν = EIRP / (4πd²Δν); 4πd² = 4π × (9,46 × 10¹⁷ m)² = 1,125 × 10³⁷ m²; em 3 Hz: 3,51 × 10²¹ / (1,125 × 10³⁷ × 3) = 1,04 × 10⁻¹⁶ W m⁻² Hz⁻¹ = 1,04 × 10¹⁰ Jy (tabela: 1,1 × 10¹⁰, 5,6% acima); em 0,3 GHz: 104,1 Jy (tabela: 113,4, 8,9% acima). "6% a 9%" (parágrafo 42). Confere.
- Pegada de 2,31 ua: 2,31 × 149,6 milhões de km = 345,6 milhões de km, "uns 345 milhões". Raio de 1,155 ua, maior que a órbita da Terra (1 ua de raio, 2 ua de diâmetro). Confere.
- Pegada de 0,02 ua: 0,02 × 149,6 milhões = 2,99 milhões de km, "uns 3 milhões". Confere. Pegada de 230,66 ua contra a órbita de Netuno (cerca de 60 ua de diâmetro): "com folga". Confere.
- Breakthrough Listen: 1,1 × 10¹⁰ Jy / 9 Jy = 1,2 × 10⁹; em 1,1 GHz, com o fluxo crescendo com ν², 1,33 × 10¹⁰ / 9 = 1,5 × 10⁹; em 11,2 GHz, cerca de 1,5 × 10¹¹. "Mais de um bilhão de vezes" em toda a faixa de 1,1 a 11,2 GHz. Confere.
- NVSS: 113,4 Jy / 0,45 mJy = 252.000; corrigindo para 1,4 GHz (o fluxo diluído cresce com ν), 159 Jy / 0,45 mJy = 353.000. "Centenas de milhares de vezes". Confere.
- 500 anos-luz: (500/100)² = 25; 113,4 / 4,54 = 25,0; pegada 2,31 × 5 = 11,55 ≈ 11,53 ua. Breakthrough Listen: 4,5 × 10⁸ / 9 = 5 × 10⁷, "50 milhões". NVSS: 4,54 Jy / 0,45 mJy = 10.089, "uns 10 mil". Confere.
- Laser: θ = 2,44 × 500 × 10⁻⁹ m / 10 m = 1,22 × 10⁻⁷ rad = 0,0252 segundo de arco ≈ 0,025; pegada 1,22 × 10⁻⁷ × 9,46 × 10¹⁴ km = 1,15 × 10⁸ km = 0,77 ua ≈ 0,8 ua; 0,8 × 149,6 milhões = 119,7 milhões de km, "perto de 120 milhões". Fótons: 3,2 × 10⁷ W / (hc/λ = 3,97 × 10⁻¹⁹ J) = 8,06 × 10²⁵ fótons/s, divididos pela área da pegada, π × (5,77 × 10¹⁰ m)² = 1,05 × 10²² m², dão 7.700 fótons m⁻² s⁻¹ (p. 5). Confere. Espelho de 10 m: π × 5² = 78,5 m² × 7.700 = 604.000, "uns 600 mil fótons por segundo". Confere.
- Sonda: 0,03 × 299.792 km/s = 8.994 km/s, "cerca de 9.000"; 100 / 0,03 = 3.333 anos, "uns 3.300" (p. 5 e p. 8). Confere.
- Voyager 1: 9,46 × 10¹⁴ km / 17 km/s = 5,57 × 10¹³ s / 3,156 × 10⁷ s por ano = 1,76 milhão de anos, "perto de 1,8 milhão". Confere.
- Resolução na órbita alta: 1,22 × 550 × 10⁻⁹ m / 10 m = 6,7 × 10⁻⁸ rad; × 35.786 km = 2,4 m (com 500 nm, 2,2 m), "uns 2 metros" na órbita geoestacionária; a 10.000 km, 6,7 × 10⁻⁸ × 10⁷ m = 0,67 m. Motivo da correção 1.
- Estrelas de passagem: 200 anos-luz = 1,89 × 10¹⁵ km / 48 km/s = 3,94 × 10¹³ s = 1,25 milhão de anos (parágrafo 38). Confere. Conferência de ordem de grandeza: 500 milhões / 1,25 milhão = 400 renovações × 1.400 estrelas = 560.000, compatível com os 500.000 do artigo (p. 6 e p. 9).
- MeerKAT: 5 × 10²⁸ W / 3,5 × 10²¹ W = 1,43 × 10⁷, "cerca de 14 milhões de vezes". Confere.
- Fig. 1, leitura da barra mais alta: na imagem, as marcas de 10⁸ e 10⁷ estão separadas por cerca de 95 pixels, e o centro da barra fica cerca de 18 pixels abaixo da marca de 10⁸; 10^(8 − 18/95) ≈ 6 × 10⁷ estrelas. Motivo da correção 4.

## 6. Figuras

- fig01 (Fig. 1, p. 4): imagem inteira, eixos, barras e legenda interna conferidos. Legenda corrigida (correção 9); o resto confere com a legenda original (limiares de 5–20 Jy em cerca de 3 Hz, cobertura densa de 1 a 10 GHz, eixo vertical de 10¹ a 10⁸, eixo horizontal interrompido entre 20 e 90 GHz). Crédito no formato da ficha. Marcador depois do parágrafo 6 (Breakthrough Listen e as buscas sem sinal) e antes do parágrafo 7, que descreve o gráfico: posição correta.
- fig02 (Fig. A.1, p. 10): imagem inteira; legenda confere (Gaia DR3, 1.418 estrelas F8 a M2 atribuídas à legenda original, cone verde como farol hipotético, linha para o centro da Galáxia, elipses tracejadas). Não cita outra figura pelo número. Marcador depois do parágrafo 9 (as 1.418 estrelas do Gaia DR3) e antes do parágrafo 10, que descreve o esquema: posição correta.
- fig03 (Fig. A.2, p. 10): imagem inteira; legenda confere (quatro espelhos, combinador central, 1 km de linha de base, 10 micrômetros, 0,002 segundo de arco, caráter ilustrativo, semelhança com o Terrestrial Planet Finder e o LIFE). Marcador depois do parágrafo 13 (resolução do interferômetro) e antes do parágrafo 14 (anulação e o desenho do artigo): posição correta.
- fig04 (Fig. A.3, p. 11): imagem inteira, com o cabeçalho de The Astrophysical Journal que faz parte da figura; a legenda abre com "Simulação, não observação", como pede a ficha, e confere com a imagem (eixo de 3.128 a 3.136 angstroms, fluxo normalizado de 0,4 a cerca de 1,3, linhas de Cr II, Be II e Fe II, pico sintético liso). Crédito com a menção a Klein et al. (2021); ver pendência 3. Marcador depois do parágrafo 29 (a linha de laser no espectro) e antes do parágrafo 30, que explica a montagem: posição correta.
- Nenhuma legenda cita outra figura pelo número do artigo; os quatro créditos trazem autor, ano, veículo e estágio (arXiv, preprint) e a licença exata.

## 7. Rodadas finais

Auditoria final feita em 11 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF da v1 (texto integral e páginas das figuras), a cópia da reportagem guardada no fim da checagem, a postagem curta, o kit e os metadados.

### Numeração e contagens

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.625 palavras, 45 parágrafos). A revisão de texto levou a reportagem a 6.110 palavras e dividiu dois parágrafos, e a versão final tem 47. Correspondência (conferida → final): 1 a 25 → 1 a 25; 26 → 26 e 27 (o 27 começa em "O contraste ajuda"); 27 a 32 → 28 a 33; 33 → 34 e 35 (o 35 começa em "Os levantamentos astronômicos comuns"); 34 a 45 → 36 a 47. A frase sobre TGSS, WENSS e SUMSS passou do 25 para o 26, e a definição de quasar, do 33 para o 25.

### O que a revisão de texto mudou e o resultado da conferência

- Natureza das mudanças: explicações em meia frase de termos técnicos (gigahertz, limiar de detecção, resolução angular, interferômetro, pegada, ganho, EIRP, ordem de grandeza, alta cadência, limite de difração, fóton, razão sinal-ruído, poder de resolução, nanossegundo, anã branca, anã marrom, pulsar, órbita geoestacionária, dispersão de velocidades, fator de dois, tecnoemissão, estivação, distribuição posterior, *space domain awareness*), reordenação de frases, troca de palavras e troca de "cerca de" por "uns", "por volta de", "perto de", "aproximadamente", "da ordem de", "grosso modo" ou "em números redondos". Nenhum número da fonte foi trocado, e as 36 citações entre aspas são idênticas às da versão conferida.
- Método: diff por parágrafo entre a versão conferida e a revisada; cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi relido contra o PDF. Conferem, entre outros: "menos de uma década depois daquele almoço" (1950 e 1959); "3,5 sextilhões de watts" (3,5 × 10²¹ W, Tabela 1, p. 3); "11 bilhões de janskys" (1,1 × 10¹⁰ Jy, p. 2); "quase 9.000 quilômetros por segundo" (8.994) e "pouco mais de 3.300 anos" (3.333; p. 5); "quase 0,8 ua" (0,77 ua; "about 0.8 au", p. 5); "pouco mais de 1.400" estrelas (1.418, p. 11); "F, G e K e as M iniciais" (p. 3); "9,46 trilhões de quilômetros" e "946 trilhões", agora sem "cerca de", arredondamentos corretos de 9,4607 trilhões.
- Contexto externo acrescentado pela revisão, conferido por conhecimento de referência (confiança alta): o maser amplifica micro-ondas e antecedeu o laser; o levantamento decenal sai a cada dez anos e aponta as prioridades da astronomia americana; a abóbada celeste soma pouco mais de 41 mil graus quadrados (41.253); 10²¹ é um sextilhão; na órbita geoestacionária o satélite acompanha a rotação da Terra e parece parado no céu; anãs brancas são restos compactos de estrelas como o Sol; pulsares são restos de astros que explodiram; anãs marrons são pequenas demais para brilhar como estrelas; estivação é a dormência de alguns animais na estação quente; as M iniciais são as mais quentes da classe M. Ver pendência 13.
- Trechos que mudaram de sentido ou ficaram imprecisos na revisão e foram corrigidos nesta auditoria (numeração final dos parágrafos):
  23. Parágrafo 3. Estava: "ela pode ter notado há muito tempo". Ficou: "ela poderia ter notado há muito tempo". Motivo: a revisão desfez em parte a correção 11; o artigo fala de capacidade ("could have detected", p. 1).
  24. Parágrafo 14 (anulação). Estava: "a luz de um planeta, ligeiramente fora do eixo, passa intacta". Ficou: "escapa do cancelamento", como na versão conferida. Motivo: a luz do planeta não é cancelada, mas não passa inteira pelo combinador; "intacta" exagerava.
  25. Parágrafo 26. Estava: "Na mesma tabela aparecem ainda o TGSS". Ficou: "A tabela de levantamentos do artigo traz ainda o TGSS". Motivo: depois da divisão, "mesma tabela" remetia à tabela dos fluxos do farol (Tabela 1); TGSS, WENSS e SUMSS estão na tabela dos levantamentos (Tabela 2, p. 5).
  26. Parágrafo 29. Estava: "a nitidez do feixe só é restringida pelo espalhamento inevitável que toda onda sofre ao passar por uma abertura". Ficou: "só é restringida pela tendência inevitável de toda onda a se abrir ao passar por uma abertura". Motivo: "espalhamento" é o termo técnico de outro fenômeno (scattering); o limite de difração (p. 5 e Apêndice B.3, p. 11) trata da abertura do feixe.
  27. Parágrafo 33 (HARPS). Estava: "tampouco encontrou qualquer sinal". Ficou: "tampouco encontrou sinal de laser tecnológico". Motivo: o artigo diz "reported no technological laser signal" (p. 5).
  28. Parágrafo 33 (prisma objetivo). Estava: "examinaram centenas de milhares deles". Ficou: "centenas de milhares desses espectros". Motivo: referente ambíguo; o artigo diz "hundreds of thousands of spectra" (p. 5).
  29. Parágrafo 42 (MeerKAT). Estava: "aquela busca só podia descartar transmissores colossais". Ficou: "o limite daquela busca só valia para transmissores colossais". Motivo: a busca do MeerKAT fixou um teto para a fração de estrelas com transmissor (menos de duas por trilhão), não descartou transmissores; a versão conferida dizia "a distância restringia o limite".
  30. Parágrafo 47 (fecho). Estava: "que ele circularia sem ser notado". Ficou: "que ele circularia sem ser reconhecido". Motivo: segundo o artigo, a vigilância detecta objetos em órbita alta; o que falta é identificá-los como não humanos (p. 5 e p. 7).

### Auditoria da postagem curta e do kit

Conferidos contra a reportagem e o PDF todos os números, nomes, datas e citações de post-blog.md, kit.json (título SEO, alternativos, linha fina, meta-descrição, manchete, chamada e parágrafos do meta-texto, briefing) e os textos de editorial.json. Conferem: 1.400 e 1.418 estrelas, 0,002 e 0,033 segundo de arco, a moeda de 2,7 centímetros a 170 quilômetros, 32 megawatts, 14.000 megawatts, 1.000 quilômetros, 2,31 ua, 11 bilhões de janskys em 3 hertz, 1.700 estrelas e 9 janskys do Breakthrough Listen, 113 janskys diluídos contra mapas do VLA abaixo de um milésimo de jansky, 5.600 estrelas de Tellis e Marcy (2017), 3% da velocidade da luz e pouco mais de 3.300 anos, 7 de dezembro de 2026, a citação do resumo e a do parágrafo 8 da postagem (trecho fiel da p. 2), estágio de preprint, linha da revista e "Saiba mais" com o DOI do arXiv de fonte.json. Aspas curvas em toda a postagem; palavra-chave (SETI) e as quatro secundárias presentes. Corrigido:

  31. post-blog.md, lide. Estava: "apontado para a Terra". Ficou: "mantido apontado para a Terra". Motivo: o argumento vale para faróis persistentes (p. 1, p. 6 e p. 7); o lide sugeria qualquer farol.
  32. post-blog.md, parágrafo 2. Estava: "porque a Terra não passa despercebida". Ficou: "porque a Terra seria detectável". Motivo: o artigo trata de capacidade de detecção, não de observação feita.
  33. post-blog.md, parágrafo 2; kit.json, meta_texto.chamada; editorial.json, chamada_redes. Estava: "2 a 10 vezes mais capazes [melhores] que os nossos". Ficou: "que os nossos, atuais ou planejados". Motivo: o modelo compara com "technologies operating or planned on Earth" (p. 1); com os telescópios atuais apenas, a promessa ficava maior que a fonte.
  34. post-blog.md, parágrafo 14. Acrescentado: "e rajadas, clarões de milissegundos". Motivo: termo técnico da citação sem explicação (quasares e pulsares já eram explicados).
  35. post-blog.md, parágrafo 5. Estava: "A seleção feita no catálogo". Ficou: "A seleção no catálogo". Motivo: corte de uma palavra para manter o total abaixo do teto de 850.
  36. kit.json, meta_texto.paragrafos[0]. Estava: "como astrônomos de qualquer uma das cerca de 1.400 estrelas". Ficou: "como eventuais astrônomos em qualquer uma". Motivo: astrônomos hipotéticos; o texto sugeria que existem.
  37. kit.json, meta_texto.paragrafos[1]. Estava: "as contas de Geoffrey Marcy: um farol de rádio ou laser de 32 megawatts [...] chegaria mais de um bilhão de vezes acima do limite do Breakthrough Listen". Ficou: "as contas de Geoffrey Marcy e do Space Today: um farol de rádio de 32 megawatts [...]". Motivo: a razão de um bilhão é conta da reportagem com números do artigo, e o limiar de 9 janskys do Breakthrough Listen é de rádio, não se aplica ao laser.
  38. kit.json, seo.alternativos[0]. Estava: "Vizinhos extraterrestres comunicativos são improváveis, diz estudo". Ficou: "Civilizações comunicativas a até 100 anos-luz são improváveis, diz estudo" (73 caracteres). Motivo: o título omitia o raio de 100 anos-luz ao qual o resultado se limita (p. 1).
  39. Contagens: kit.json, seo.contagem_palavras de 822 para 828 (contagem_paragrafos segue 18); editorial.json, estimativa_palavras de 6110 para 6121, números do validador depois das correções.

Coerência dos metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas; veiculo_curto ("arXiv · preprint") e licenca_curta ("CC BY-NC-SA 4.0") presentes em fonte.json; os quatro créditos trazem autor, ano, veículo, estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina, e-mail ou anotação de trabalho nos arquivos da pasta; briefing nas posições reais de [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] (antes dos parágrafos 1, 11 e 16).

### Alterado por último sem nova conferência

Nada. As correções 23 a 39 foram feitas com o PDF ao lado e seguidas de nova rodada dos seis validadores; não houve edição depois dela.

Estado final: reportagem com 6.121 palavras, 47 parágrafos e 4 figuras; corpo da postagem com 828 palavras em 18 parágrafos, 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
