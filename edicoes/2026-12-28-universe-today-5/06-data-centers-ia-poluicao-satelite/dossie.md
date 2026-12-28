# Dossiê — Satélite mede a poluição da usina a gás que alimenta um centro de dados de IA

Siglas de página: **A** = artigo da PNAS (p. 1 a 3); **S** = material suplementar (p. 1 a 3); **MIT** = comunicado do MIT News, 8/12/2026; **UT** = post do Universe Today, 15/12/2026.

## 1. Fato central

Pesquisadores do MIT e da Carbon Mapper usaram o instrumento TEMPO, da NASA, em órbita geoestacionária, para detectar e quantificar, entre agosto de 2025 e agosto de 2026, os óxidos de nitrogênio (NOx) emitidos pela usina a gás em Southaven, Mississippi, que alimenta o centro de dados de IA Colossus 2, em Memphis, Tennessee: 870 ± 165 kg por hora, em média, depois de fevereiro de 2026, cerca de 19 ± 4 vezes o que se esperaria das 41 turbinas permanentes, com controle de emissões, descritas na licença de março de 2026. Importa porque, segundo os autores, essa poluição ainda não havia sido quantificada com observações atmosféricas, e o método permite acompanhar de forma independente fontes desse tipo.

**Natureza do trabalho:** observação por satélite com estimativa de emissão por modelo de fluxo, calibrada com medidores de chaminé de outras usinas. O instrumento mede a coluna de NO2; a taxa de NOx é inferida.

## 2. Inventário de dados

### Registro
- Título: "Quantifying AI data center nitrogen oxide (NOx) emissions from space". Brief Report, PNAS, vol. 123, n. 51, e2629795123 (A1).
- Recebido em 24/8/2026; aceito em 17/11/2026; publicado em 8/12/2026. Editor: Akkihebbal R. Ravishankara, Colorado State University (A1).
- Kevin D. Gauld (MIT, Departamento de Aeronáutica e Astronáutica); Daniel J. Varon (mesmo departamento e Instituto de Dados, Sistemas e Sociedade do MIT); Nicholas Balasus e Daniel H. Cusworth (Carbon Mapper, Pasadena, Califórnia) (A1).
- Gauld é estudante de pós-graduação e primeiro autor; Varon é professor assistente; Carbon Mapper é organização sem fins lucrativos da Califórnia (MIT).
- Os autores declaram não ter conflito de interesse (A1). Dados e código no Zenodo, doi 10.5281/zenodo.24574890 (A3).
- arXiv:2608.22153: v1 em 23/8/2026, v6 em 9/12/2026, CC BY 4.0. A v6 é posterior à publicação e traz os mesmos números e as mesmas três figuras.

### Introdução (A1)
- Poluentes que preocupam: NOx (NO + NO2), formaldeído e material particulado fino.
- As turbinas podem complementar a rede local e ficar no próprio terreno ou em instalações próximas.
- Colossus 2: "the largest operational data center in the United States" (ref. 2). Em julho de 2026, cerca de 770.000 GPUs e demanda computacional de quase 1 GW.
- Centro de dados em Memphis, Tennessee; usina dedicada a cerca de 1,5 km, em Southaven, Mississippi.
- Turbinas temporárias montadas em reboques: instalação e operação a partir do fim de 2025; 69 unidades até agosto de 2026.
- Março de 2026: licença para construir 41 turbinas permanentes com redução catalítica seletiva (SCR). O atraso na construção manteve o uso das temporárias.
- Fim de julho de 2026: só 14 das 69 turbinas tinham SCR.
- TEMPO: cobertura horária dos EUA contíguos, resolução de 2 × 4,5 km.

### Dados e métodos (A1-A2; S2-S3)
- Satélites em órbita baixa observam NO2 desde os anos 1990, com resolução que se aproxima de poucos quilômetros e revisita diária; os geoestacionários dão cobertura horária.
- Produto: colunas troposféricas verticais de NO2, TEMPO L2 V04; só pixels de melhor qualidade (QA = 0) e fração efetiva de nuvens abaixo de 0,2 (S2).
- Vento: análise meteorológica HRRR, média na camada limite planetária (CLP).
- Comparação antes/depois: abril a julho de 2025 contra abril a julho de 2026, raio de 20 km, grade de 2 × 2 km (A2).
- Séries quinzenais de 15/8/2025 a 15/8/2026; descartam-se cenas com vento abaixo de 3 m/s; as cenas são giradas para alinhar o vento (A2).
- Fundo urbano: média das cenas giradas de dezembro de 2024 a junho de 2025, antes das turbinas (A2), reescalada para igualar as colunas a barlavento (S2).
- Máscara da pluma: realces de pelo menos 2 a 3 desvios-padrão acima do ruído; início a até 10 km da fonte; regiões com menos de 5 pixels descartadas; setor de ±25° a sotavento (S2).
- Fluxo transversal (CSF): integra o NO2 em linhas que cortam a pluma, a várias distâncias, e multiplica pelo vento e pela razão NOx/NO2. Usa a média das estimativas acima do percentil 80 (A2, S2). Trocar o percentil entre 70 e 90 muda o resultado em menos de 1% (S2).
- Razão NOx/NO2 fixa: 1,38 ± 0,10, supondo estado fotoquímico estacionário no trecho intermediário da pluma (A2).
- Calibração: sete usinas dos EUA com medição contínua na chaminé (CEMS), dezembro de 2024 a junho de 2026: Intermountain, New Madrid, Laramie River, Colstrip, Fort Martin, Labadie e Scherer (figura da calibração, A2); 201 amostras; r = 0,77; inclinação 0,56 ± 0,05.
- O TEMPO subestima o CEMS por um fator de 1,78 ± 0,14 em média (1,44 a 1,89 por usina) (A2), o que equivale a viés sistemático de 44% para baixo (S2). As estimativas do Colossus 2 já estão corrigidas por esse fator.

### Resultados: antes e depois (A2; S2)
- Pico de NO2 em 2025: 3,2 × 10^15 moléculas/cm², sobre a área urbana de Memphis (nordeste). Em 2026: 5,3 × 10^15, logo ao norte da usina, no sentido do vento médio.
- Média num raio de 10 km: de 2,2 para 3,3 × 10^15 moléculas/cm², alta de 50%.
- Pico de 2024: 4,0 × 10^15, com vento de 1,9 m/s. O recuo de cerca de 20% até 2025 é compatível com o aumento de cerca de 32% no vento (S2).
- Alta de 66% no pico entre 2025 e 2026 não se explica pela queda de cerca de 15% no vento (de 2,5 para 2,1 m/s) (S2).
- Usina TVA Southaven, a cerca de 1,5 km ao norte: só cerca de 20 kg/h de NOx nos dois períodos; 21 ± 3 kg/h na média mensal da série, máximo de 25 kg/h em agosto de 2025 (A2-A3).

### Resultados: taxas de emissão (A3; S3)
- Primeira pluma: dezembro de 2025, 530 ± 220 kg/h (quadro iniciado em 15/12/2025).
- Média após fevereiro de 2026: 870 ± 165 kg/h (1σ), 11 quinzenas.
- Pico: cerca de 1.250 ± 235 kg/h em agosto de 2026.
- Conta: 489 kg/h antes da correção × 1,78; erros de 150 kg/h (dispersão entre amostras) e 68 kg/h (calibração), somados em quadratura (S3).
- Esperado pela licença: 47 kg/h. Razão: 19 ± 4, intervalo de confiança de 95% de 11 a 26.
- Emissões no nível esperado seriam indetectáveis por esta análise.
- Intensidade: 0,93 ± 0,18 g de NOx por kWh nas turbinas sem SCR (A3).
- As emissões parecem atrasadas em relação à capacidade instalada, sinal de operação parcial da frota (A3).

### Licença e capacidade (S3)
- Licença do MDEQ (órgão ambiental do Mississippi), 11/3/2026, n. 0680-00119, em nome da MZX Tech LLC: 41 turbinas a gás de ciclo simples, três blocos, com SCR e catalisador de oxidação.
- Limites por turbina: 1,45, 3,05 e 3,74 lb/h (0,66, 1,38 e 1,70 kg/h), média móvel de 3 horas, sem partida e parada. Limites anuais: 5,60, 11,38 e 15,47 toneladas curtas/ano (0,58, 1,18 e 1,60 kg/h), com partida e parada.
- Soma: 46,9 kg/h (base de 3 horas) ou 41,6 kg/h (anualizada).
- Capacidade nominal instalada: 1.770,72 MW, dos quais 1.540 MW sem SCR. Média da capacidade sem SCR no período: 933,5 MW. Primeira data de retirada de turbina nos registros: 18/8/2026, depois do fim da série (o registro é anterior à data: trata-se de data prevista).

### Conclusão (A3)
- Instalações próximas de 5 GW em desenvolvimento; cerca de 140 GW de nova capacidade de turbinas anunciada só nos EUA.

### Só no comunicado ou no post
- Colossus 2 começou a operar oficialmente em janeiro de 2026 (MIT).
- SCR pode remover mais de 90% dos NOx (MIT).
- TEMPO lançado em abril de 2023 (MIT; a página da NASA dá 7 de abril de 2023).
- Projeções de até 150 GW de turbinas "atrás do medidor" nos EUA (Varon, MIT).
- Cleanview: planos para mais de 100 usinas atrás do medidor, mais de 115 GW; 15,8 GW em construção (UT).

### Inconsistências registradas
1. O MIT diz que 870 kg/h é a média de "todo o período do estudo". No artigo, é a média **depois de fevereiro de 2026**. Vale o artigo.
2. Início da operação: o artigo fala em turbinas operando no fim de 2025; o MIT, em centro de dados operando em janeiro de 2026. São marcos diferentes (usina e centro de dados).
3. O MIT dá resolução de "cerca de 4 km²"; o artigo dá pixels de 2 × 4,5 km (9 km², conta da redação). Vale o artigo.
4. Nova capacidade: cerca de 140 GW (artigo), até 150 GW (Varon), mais de 115 GW (Cleanview via UT). Fontes diferentes; não misturar.
5. O artigo fala em períodos com CEMS abaixo de 1.500 kg/h, mas o gráfico mostra um ponto cortado na borda, perto de 1.600 kg/h.
6. A intensidade de 0,93 g/kWh divide a emissão pela capacidade **nominal** instalada, não pela energia gerada. Como os autores apontam operação parcial, o valor por energia de fato gerada pode ser maior (inferência da redação). Toda a emissão foi atribuída às turbinas sem SCR.
7. Nome da empresa: SpaceXAI (artigo), SpaceX (MIT), X.AI Corp. (título do processo) e MZX Tech LLC (licença).

## 3. Citações possíveis

Do artigo:
1. "The resulting nitrogen oxide (NOx) pollution is a growing concern but has not previously been quantified with atmospheric observations." (A1)
2. "In effect, some large AI data centers operate private gas power plants, with potentially limited emissions transparency and oversight." (A1)
3. "Emissions at the expected level would be undetectable by our TEMPO analysis." (A1)
4. "We therefore attribute the stark increase in local NO2 concentrations observed in Fig. 1 to gas turbine operations at the Colossus 2 power plant." (A2)
5. "Wind rotation aligns plumes that may be undetectable on a single pass, preserving plume signal while attenuating background noise" (A2)
6. "Emissions appear to lag behind capacity buildout, indicating partial operation of the deployed fleet over time." (A3)
7. "Our study demonstrates that satellites can detect and quantify NOx emissions from AI data centers powered by non-SCR-equipped gas turbines, enabling independent monitoring of air pollution and compliance with environmental regulations." (A3)
8. "Satellite observations provide a capability to monitor these emerging sources worldwide." (A3)

Do comunicado do MIT (atribuir ao comunicado; **não são entrevista ao Universe Today**, que as reproduz):
9. Varon: "Hopefully what we will see over time is that the emissions go down as the fleet is updated"
10. Varon: "This is a gigawatt-scale facility. A big coal-fired power plant is also gigawatt scale."
11. Varon: "Turbines that are not equipped with this technology will emit a lot of NOx, which is what we're seeing"
12. Gauld: "Even though we have these noisy and coarse single-pass estimates of NOx, by averaging over two weeks, we can improve our sensitivity to plumes"
13. Gauld: "The calibration process makes our estimations correct for U.S. power plants, so we can increase our certainty on Colossus' emissions as well"
14. Gauld: "We've shown a way to monitor these sites that don't have in-stack monitoring and don't have ground validation tools"

## 4. Ressalvas e limitações

- O satélite mede NO2; a taxa de NOx depende da razão fixa de 1,38 ± 0,10 e da suposição de equilíbrio fotoquímico (A2).
- Sem correção, o método subestima as emissões em 44%; o resultado depende da calibração com sete usinas (A2, S2). Causas possíveis: razão NOx/NO2, máscara da pluma e a própria coluna medida (A2).
- Erro aleatório de uma única passagem pode superar 50% (1σ); na média após fevereiro fica abaixo de 20% (S2).
- Emissão no nível da licença não seria detectada: o método serve para fontes grandes (A1, A3).
- Perto da fonte e longe dela o cálculo erra para baixo, por causa da química (A2).

Limites de leitura (redação):
- A razão de 19 compara a emissão estimada das turbinas em uso, na maioria temporárias e sem SCR, com o previsto para as 41 permanentes, ainda não concluídas. Não é decisão de órgão ambiental nem prova de infração.
- O estudo não mede concentração ao nível do solo, exposição de moradores nem efeito na saúde. A fonte medida é a usina, não os computadores.
- O artigo cita a capacidade de avaliar o cumprimento de normas, mas não declara violação.

## 5. Mapa de contexto

- TEMPO: Zoogman et al. (2017). Plumas urbanas de NO2 e rotação pelo vento: Valin et al. (2013).
- Varon et al. (2024): plumas de NO2 com Landsat e Sentinel-2. Gauld et al. (2026): fontes pontuais com o EMIT; origem do método CSF usado aqui.
- Beirle et al. (2023): catálogo de fontes de NOx, origem da razão 1,38.
- Sun et al. (2025): 14 grandes usinas com o TEMPO V03, viés para baixo de 75% (fator 4). Beaudry et al. (2026, preprint no EarthArXiv): cerca de 30% para baixo com outro produto; aplicado à V04, daria até 44%, em linha com este estudo (S2).
- Colossus 2 e GPUs: Trinetti (2026). Centros de quase 5 GW: Smith, IEEE Spectrum (2026). 140 GW: Environmental Integrity Project (2026).
- Documentos públicos: ordem acordada n. 7739-26 da Comissão de Qualidade Ambiental do Mississippi, de onde saem os dados das turbinas (ref. 4), e a licença do MDEQ (ref. 5).
- Processo: NAACP v. X.AI Corp., n. 3:26-cv-74-MPM-JMV, Tribunal Distrital dos EUA para o Distrito Norte do Mississippi, 2026 (ref. 1). O artigo o cita ao tratar de poluentes e comunidades vizinhas. Alegação de uma parte, não decisão; a petição não foi lida.
- Próximos passos: seguir o Colossus 2 e outros centros com o TEMPO e outros satélites (MIT); aplicar o método a instrumentos de órbita baixa com cobertura global (A3).

**Posição da empresa.** O artigo, o comunicado e o post não trazem resposta dela. Resumos de busca do Tesla North (9/12/2026) registram a resposta da SpaceX: as taxas são estimativas, não medições diretas, e o ar local atende aos padrões da EPA. A página não abriu e a nota original não foi localizada; usar só com atribuição ao site.

**Decisão judicial.** Resumos de busca do Mississippi Today, do Bloomberg Law e de outros veículos: em 30/10/2026 a juíza Debra Brown negou o pedido da empresa para encerrar a ação da NAACP e entendeu que as turbinas não são fontes móveis isentas de licença. Não é julgamento definitivo da responsabilidade.

## 6. Lacunas para o leitor leigo

- **NOx, NO e NO2.** FONTE: NOx é a soma de NO e NO2. CONTEXTO: na chama muito quente, nitrogênio e oxigênio do próprio ar se combinam, sobretudo em NO, que depois vira NO2 ao reagir com ozônio. O gás natural quase não precisa conter nitrogênio para isso acontecer.
- **Por que medir NO2 e converter.** FONTE: multiplica-se por 1,38 ± 0,10. CONTEXTO: o NO2 absorve luz visível e ultravioleta de modo característico, o que o torna visível a espectrômetros; o NO não é medido dessa forma. De dia, a luz solar desfaz NO2 e o ozônio o refaz, até um equilíbrio que permite estimar o total.
- **Coluna troposférica.** CONTEXTO: número de moléculas empilhadas sobre cada centímetro quadrado, do solo ao alto da troposfera. Não é a concentração que se respira na rua.
- **Órbita geoestacionária.** FONTE: medida de hora em hora. CONTEXTO: a cerca de 36 mil km sobre o equador, o satélite acompanha a rotação da Terra e fica sobre o mesmo ponto; o TEMPO só mede com luz do dia. Ele viaja como carga hospedada no satélite de comunicações Intelsat 40e.
- **Rotação pelo vento e média.** FONTE: alinha as plumas e atenua o ruído. CONTEXTO: girar as cenas para o vento apontar sempre ao mesmo lado faz a pluma somar no mesmo lugar, enquanto o ruído se dilui.
- **Fluxo transversal.** CONTEXTO: como medir a vazão de um rio, multiplicando o que há numa seção pela velocidade da corrente, que aqui é o vento.
- **CEMS.** FONTE: medição contínua usada na calibração. CONTEXTO: sensores na chaminé, exigidos de grandes usinas dos EUA.
- **SCR.** CONTEXTO: injeta-se amônia ou ureia nos gases, e um catalisador transforma NOx em nitrogênio e água; o princípio é usado também em caminhões a diesel (Arla 32, no Brasil).
- **BACT.** FONTE: exigência da licença. CONTEXTO: "melhor tecnologia de controle disponível", critério da lei americana, definido caso a caso.
- **Titulação do ozônio.** FONTE: atrasa a formação de NO2 perto da fonte. CONTEXTO: o NO emitido consome o ozônio disponível, e parte dele espera ar novo para virar NO2.
- **Efeitos do NOx.** MIT: contribui para smog, ozônio e chuva ácida e pode causar efeitos respiratórios e cardiovasculares. O estudo não mede nada disso.
- **GPU e gigawatt.** CONTEXTO: GPUs são os processadores que treinam os modelos de IA; 1 GW é a potência de uma grande usina.
- **"Atrás do medidor".** CONTEXTO: geração no lado do consumidor, sem passar pela rede pública.
- **SpaceXAI.** FONTE: nome usado no artigo para a operadora; as referências trazem xAI e X.AI Corp. Histórico societário: não confirmado aqui.

## 7. Analogias e aberturas

Analogias:
1. Foto de longa exposição: um quadro isolado é escuro e granulado; muitos, alinhados, revelam a pluma.
2. Vazão de um rio: corte transversal vezes velocidade da corrente.
3. Balança descalibrada: se marca sempre pouco mais da metade do peso conhecido, corrige-se a leitura (0,56; fator 1,78).

Aberturas:
1. A 36 mil km de altura, um instrumento que divide carona com um satélite de comunicações varre a América do Norte a cada hora de luz; em dezembro de 2025, uma mancha surge ao sul de Memphis.
2. Duas imagens do mesmo lugar, com um ano de diferença: o máximo de NO2 deixa a cidade e passa a ficar junto à usina.
3. Reboques com turbinas chegam a um terreno em Southaven, até somarem 69, para sustentar 770 mil processadores do outro lado da divisa estadual.

## 8. Inventário visual

O artigo tem três figuras; o suplemento, nenhuma. As da versão do arXiv são as mesmas. Tudo o que vem depois da terceira é imagem complementar.

- **Fig. 1 (A2)** — fig01. "Oversampled TEMPO NO2 columns within 20 km of the Colossus 2 power plant (−90.0398°E, 34.9809°N) for the periods (A) April–July 2025, before operations began, and (B) April–July 2026, after operations began. The cyan arrows are period-average, PBL-average wind vectors. Urban/built-up areas are shaded in gray."
- **Fig. 2 (A2)** — fig02. "Calibration of two-week-average TEMPO source-rate estimates against CEMS data from seven US power plants from December 2024 through June 2026, for two-week periods with mean CEMS rates <1,500 kg h−1. Gray shading represents uncertainty in the best-fit slope (SI Appendix)."
- **Fig. 3 (A3)** — fig03. "Two-week average NO2 plumes and NOx source rates from the Colossus 2 power plant from 15 August 2025 to 15 August 2026. (A) Wind-rotated NO2 enhancements above background, with plumes delineated in green, labeled by period start date. Red stars mark the power plant. (B) Two-week-average NOx source rates inferred from (A) plotted at period mid-point, alongside reported values for the turbines' total and SCR-equipped nameplate capacity (4)."
- **fig04** — ilustração da NASA do satélite que hospeda o TEMPO (via UT).
- **fig05** — ilustração do MIT News com elementos da Getty Images, CC BY-NC-ND: usar inteira, sem alterações.
- **fig06** — ilustração do Oxagon, na Arábia Saudita (NEOM, direitos reservados, via UT). Não é o centro de dados do estudo.
- **fig07 e fig08** — NO2 medido pelo TEMPO entre Nova York e Washington em 18/5/2026, às 7h05 e às 15h05 (NASA Earth Observatory). Dados provisórios, segundo a NASA; não mostram Memphis.

## 9. Imagens acrescentadas

Total de oito imagens: três figuras do artigo (fig01 a fig03), uma do comunicado do MIT, duas do post do Universe Today e duas de acervo da NASA.

- **fig04** — ilustração do satélite que hospeda o TEMPO. Origem: post do Universe Today. Crédito: NASA. Rende mais ao lado da apresentação do instrumento e da órbita geoestacionária.
- **fig05** — composição com servidores e moléculas. Origem: comunicado do MIT (MIT News; Getty Images), CC BY-NC-ND: usar inteira, sem alteração. Rende mais ao lado do trecho sobre a demanda de energia dos centros de dados ou da explicação do que é NOx.
- **fig06** — concepção do Oxagon, na Arábia Saudita. Origem: post do Universe Today. Crédito: NEOM, direitos reservados. Só junto do trecho sobre a expansão mundial dos centros de dados, dizendo que não é a instalação do estudo.
- **fig07 e fig08** — NO2 medido pelo TEMPO entre Nova York e Washington, às 7h05 e às 15h05 de 18/5/2026. Origem: NASA Earth Observatory/Michala Garrison, https://science.nasa.gov/earth/earth-observatory/air-pollutions-daily-pulse-over-the-northeast/, domínio público (conteúdo NASA). Usar em sequência, ao lado da explicação da medida de hora em hora e da química do NO2 sob a luz do sol. Não mostram Memphis.

Ficou de fora a segunda imagem do post, que repete a Figura 1 do artigo em tamanho menor (fig01 é a versão maior).
