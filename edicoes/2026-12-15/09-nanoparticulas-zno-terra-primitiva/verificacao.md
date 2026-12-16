# VERIFICAÇÃO — matéria 09 (nanopartículas de óxido de zinco sob condições da Terra primitiva) · edição de 15 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026, frase a frase. A base foi o PDF de Mukherjee et al., "Formation of ZnO Nanoparticles Under Plausible Early-Earth Environments", em *Communications Chemistry* (DOI 10.1038/s42004-026-02280-4), na versão Article in Press de 23 páginas. Também foram conferidas a página do artigo na revista (datas e licença), a nota do Astrobiology.com e as 18 imagens da fonte. "p. N" é a página N desse PDF.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações. Entram números, unidades, nomes de pessoas, instituições e instrumentos, datas, atribuições e as 27 citações entre aspas.
- figuras.json: cerca de 110 afirmações, nas 18 legendas, nos 18 textos alternativos e nos créditos. Cada legenda foi comparada com a imagem e com a legenda original.
- editorial.json e fonte.json: cerca de 40 afirmações. Entram título, linha fina, datas de recebimento, aceite e publicação, estágio, licença, autores, afiliações e financiamento.
- Total: cerca de 480 afirmações.
- Saldo:
  - 13 erros e imprecisões corrigidos: 11 só no texto, 1 no texto e numa legenda, 2 só em legendas;
  - 5 suavizações;
  - 4 acréscimos de completude (um deles soma 5 instrumentos);
  - 1 contexto externo acrescentado;
  - 2 ajustes de metadados.
  - Nenhuma afirmação ficou sem apoio: o que não está no artigo é contexto externo e aparece na seção 3.
- Validadores: os três passaram antes e depois das correções.
  - materia.md: APROVADO, com 5.913 palavras (eram 5.721), 45 parágrafos e 18 figuras no texto, sem erro nem aviso.
  - figuras.json: APROVADO, com 18 figuras.
  - editorial.json: APROVADO, com estimativa_palavras regravada em 5.913.

## 2. Correções (como estava → como ficou)

Os parágrafos estão numerados sem contar os marcadores de figura.

### Erros e imprecisões

1. §25, Arqueano tardio.
   - Estava: "O terceiro grupo trocou a mistura por nitrogênio puro, com pouco gás carbônico, “semelhante ao de hoje”, como diz o artigo, e manteve a espirulina."
   - Ficou: "O terceiro grupo se inspirou num Arqueano tardio de atmosfera rica em nitrogênio e com pouco gás carbônico, “semelhante à de hoje”, como diz o artigo; no laboratório, trocou a mistura por nitrogênio puro e manteve a espirulina."
   - Motivo: a atmosfera "rica em N₂ e com pouco CO₂ (semelhante à de hoje)" descreve o ambiente que inspirou o ensaio. O gás do plasma foi N₂ puro (p. 11).
2. §6, reanálise de 2008.
   - Estava: "uma reanálise de frascos guardados, publicada em 2008, achou mais de 20 deles."
   - Ficou: "uma reanálise de frascos guardados por Miller, publicada em 2008, achou 22 deles numa variante do aparelho que imitava a nuvem de vapor de uma erupção vulcânica."
   - Motivo: a versão anterior atribuía o número ao experimento clássico. Os 22 aminoácidos vieram do aparelho vulcânico; no clássico, a reanálise achou 14. O dado não está no artigo e foi conferido em fonte externa (Johnson et al., *Science*, 2008).
3. §3, cenário K.
   - Estava: "e a temperatura entre 24 e 70 graus Celsius"
   - Ficou: "e testa duas temperaturas, 24 e 70 graus Celsius"
   - Motivo: são só duas temperaturas, não uma faixa (pp. 1, 4 e 13).
4. §14, energia do raio.
   - Estava: "de 100 mil a 1 milhão de vezes mais"
   - Ficou: "de 5 a 6 ordens de grandeza acima, segundo o artigo (de 260 mil a 330 mil vezes mais, pela conta da reportagem)"
   - Motivo: o artigo dá a ordem de grandeza (p. 4). A razão entre 10⁶ kJ e 3,05 a 3,90 kJ é de 256 mil a 328 mil; a conta está na seção 5.
5. §15, citação.
   - Estava: "“Sabendo que a espirulina moderna evoluiu muito depois…”"
   - Ficou: "“Mesmo sabendo que a espirulina moderna evoluiu muito depois…”"
   - Motivo: o original diz "Despite knowing" (p. 2). A tradução anterior perdia a concessão.
6. §8, pH dos oceanos.
   - Estava: "os oceanos primitivos teriam ido de levemente ácidos, perto de 6,6, a levemente básicos, perto de 8,2"
   - Ficou: "o pH dos oceanos teria subido aos poucos de levemente ácido, perto de 6,6, a levemente básico, perto de 8,2"
   - Motivo: o artigo fala de uma mudança gradual do pH oceânico ("gradually ranged", p. 2, ref. 22). É uma imprecisão leve.
7. §29, correlação de Pearson.
   - Estava: "negativa moderada com o tamanho dos agregados (−0,646), o que sugere grãos menores com mais energia"
   - Ficou: "negativa moderada com o tamanho medido no espalhamento de luz (−0,646), o que sugere agregados menores com mais energia"
   - Motivo: a variável é o tamanho hidrodinâmico do DLS, que mede agregados, não grãos cristalinos (p. 13).
8. §34, atribuição.
   - Estava: "O nome do cenário pede cautela, admitem os autores, pois só o produto final foi medido, e “os resultados descrevem…”"
   - Ficou: "O nome do cenário pede cautela, porque só o produto final foi medido, e os próprios autores avisam que “os resultados descrevem…”"
   - Motivo: a ressalva sobre o nome "cinético" é da reportagem. Dos autores é só a frase citada (p. 16).
9. §28, ácido trifluoroacético (TFAA).
   - Estava: "Sinais de ligações entre carbono e flúor, perto de 1.100 e 1.000, completaram…"
   - Ficou: "…perto de 1.100 e 1.000 segundo o texto (no gráfico, as marcas ficam perto de 1.200 e 1.150), completaram…"
   - Motivo: o texto do artigo (p. 13) e as marcas da Fig. 10 não coincidem. As duas posições foram registradas.
10. §38, tamanhos lidos em gráfico.
    - Estava: "Nos gráficos de espalhamento de luz, os agregados da batelada têm raio perto de 1.230 nanômetros…, com potencial zeta positivo e maior no fluxo, de +7,46 contra +4,38 milivolts, pelas anotações das figuras."
    - Ficou: "Pela leitura do gráfico de espalhamento de luz feita pela reportagem, os agregados da batelada têm raio perto de 1.230 nanômetros…; o potencial zeta, anotado na figura, é positivo e maior no fluxo, de +7,46 contra +4,38 milivolts."
    - Motivo: 1.230 e 615 nm não aparecem como números no artigo; foram lidos no gráfico. Os valores do zeta estão escritos na Fig. 14d (p. 17).
11. §40 e legenda da fig16, máximo no ultravioleta.
    - Estava: "com máximo perto de 356 nanômetros"
    - Ficou: "com máximo anotado em 356,5 nanômetros, contra 357 na batelada"
    - Motivo: são os valores anotados na Fig. 16b (p. 19).
12. Legenda da fig06, espectro de raios X.
    - Estava: "o espectro de raios X com zinco e oxigênio dominantes, além de cobre e carbono da grade"
    - Ficou: "o espectro de raios X com picos fortes de zinco e oxigênio, além de cobre e carbono (o pico mais alto do gráfico), atribuídos à grade de suporte"
    - Motivo: na Fig. 6b, o pico mais alto é o do carbono, não o do zinco nem o do oxigênio (p. 10).
13. Legenda da fig07, ultravioleta.
    - Estava: "em b, a absorção ultravioleta muda pouco com o plasma;"
    - Ficou: "em b, o plasma reduziu a absorção e deslocou a feição ultravioleta de 374 para 369,5 nanômetros;"
    - Motivo: a Fig. 7b mostra a queda da absorção e o deslocamento, com os dois valores anotados (p. 11).

### Suavização

14. §17, material amorfo.
    - Estava: "Material amorfo, sem ordem cristalina, nem aparece nesse tipo de medida."
    - Ficou: "Material amorfo, sem ordem cristalina, não forma picos e fica fora dessa conta."
    - Motivo: o amorfo contribui para o fundo do difratograma; o que ele não faz é formar picos. A conta de área de picos é semiquantitativa (p. 4).
15. §18, deslocamentos no ultravioleta.
    - Estava: "esses deslocamentos dependem também de agregação, espalhamento de luz e defeitos, além do tamanho das partículas."
    - Ficou: "esses deslocamentos não podem ser atribuídos só ao tamanho das partículas, porque podem refletir também agregação, espalhamento de luz, defeitos e restos de outras fases."
    - Motivo: o artigo fala em possibilidade ("may"), não em dependência comprovada, e cita as fases residuais (pp. 7 e 8).
16. §27, estabilidade térmica.
    - Estava: "Todas ficaram estáveis até 100 graus."
    - Ficou: "Segundo o artigo, todas se mantiveram bastante estáveis até 100 graus."
    - Motivo: o original diz "considerable stability up to 100 °C" (p. 13).
17. §39, área superficial.
    - Estava: "Daí os autores concluem que as estruturas do fluxo superam as da batelada em complexidade nano-supramolecular e área superficial específica."
    - Ficou: "Daí os autores concluem, sem ter medido diretamente a área das partículas, que as estruturas do fluxo superam…"
    - Motivo: não há medida de área específica (BET ou outra) no artigo. A conclusão vem da microscopia e do XPS (p. 20).
18. Legenda da fig02.
    - Estava: "com a condição de laboratório escolhida para cada período."
    - Ficou: "com a condição de laboratório que a figura associa a cada período (os ensaios com plasma acabaram feitos todos em pH 10, a partir de cerca de 20 graus Celsius)."
    - Motivo: os números da Fig. 2 não coincidem com os da Tabela 1 nem com os métodos (pp. 4 e 6).

### Completude

19. §18, efeito do plasma conforme a atmosfera.
    - Acrescentado: "Sob nitrogênio puro, o plasma elevou a fração de óxido; sob a mistura, a mudança foi desprezível."
    - Motivo: é o resultado central do grupo do Hadeano ("negligible change under N₂/CO₂", p. 6).
20. §30, procedimento do cenário K.
    - Estava: "…minutos depois um precipitado preto-esverdeado era retirado."
    - Ficou: "…era retirado; o líquido restante seguia para a mesma precipitação com soda. Os métodos dessa etapa citam um espectrofotômetro Jasco V-730, um difratômetro Bruker D8 Discover e um microscópio Hitachi S-4800."
    - Motivo: faltava o destino do sobrenadante e os instrumentos (p. 4).
21. §31, papel da biomassa a 24 graus.
    - Acrescentado: "A biomassa alterou os difratogramas, sobretudo em pH baixo, mas não favoreceu o óxido de forma consistente em toda a faixa."
    - Motivo: p. 14.
22. Instrumentos do cenário L, todos da p. 4 e da p. 5.
    - §19: "medido num Zetasizer da Malvern Panalytical".
    - §20: "um Hitachi SU7000".
    - §21: "num aparelho JEOL JEM-2100F".
    - §22: "um Thermo Fisher K-Alpha".
    - §27: "feita num analisador Netzsch STA 449F5".

### Contexto externo acrescentado

23. §7, autoria do estudo de 2024.
    - Estava: "tem como primeira autora, ao que parece, Haihui Joy Jiang, da Universidade de Sydney"
    - Ficou: "tem como primeira autora Haihui Joy Jiang, que integrou o grupo de Whitesides e hoje está na Universidade de Sydney"
    - Motivo: a ref. 5 é "Jiang, H. J. et al., PNAS 2024" (p. 22). O vínculo com o grupo de Whitesides foi confirmado em fonte externa, e a ressalva "ao que parece" saiu (veja a seção 3).

### Metadados

24. editorial.json: estimativa_palavras passou de 5721 para 5913, a contagem do validador depois das correções.
25. dossie.md: ganhou ao fim a seção "Adendo e errata da checagem", com os 7 pontos que mudaram ou ficaram mais precisos:
    - os aminoácidos de 2008;
    - a autoria de Jiang;
    - a atmosfera do Arqueano tardio;
    - o plasma sob N₂;
    - as posições no TFAA;
    - a área superficial sem medida;
    - o pico de carbono na Fig. 6b.
    - fonte.json foi conferido e ficou como estava.

## 3. Contexto externo mantido (não está na fonte)

### Confiança alta

Conhecimento consolidado de livro-texto e de referência, conferido pela coerência com as referências do próprio artigo:

- Stanley Miller na Universidade de Chicago, orientado por Harold Urey, e as hipóteses de Oparin e Haldane nos anos 1920.
- Descargas em atmosfera neutra rendem menos orgânicos que em atmosfera redutora.
- George Whitesides em Harvard; a *PNAS* é a revista da Academia Nacional de Ciências dos Estados Unidos.
- Os nomes completos de Armen Mulkidjanian e Michael Galperin (ref. 12).
- Reações de condensação são desfavorecidas em água.
- Nanopartícula vai de 1 a 100 nanômetros, pela definição ISO.
- O óxido de zinco é usado em protetor solar e em pomada contra assadura.
- O Grande Evento de Oxidação ocorreu por volta de 2,4 bilhões de anos atrás, e o Hadeano começa há cerca de 4,5 bilhões de anos.
- A pressão de 1 bar é próxima da do nível do mar; o ar seco se rompe com cerca de 30 kV/cm.
- *Arthrospira* (espirulina) vive em lagos alcalinos e salgados.
- A regra prática de ±30 mV para a estabilidade pelo potencial zeta.
- A coordenação tetraédrica na wurtzita e a borda de absorção do ZnO no ultravioleta próximo.
- O XPS sonda só os primeiros nanômetros da superfície.
- Um fio de cabelo tem de 50 a 100 micrômetros.

### Confiança média

Confirmado só pelos resumos de uma busca na web, sem leitura do texto integral:

- A reanálise de 2008 dos frascos de Miller: Johnson et al., *Science* 322, com 22 aminoácidos no aparelho vulcânico e 14 no clássico.
- Haihui Joy Jiang foi do grupo de Whitesides em Harvard e hoje está na Universidade de Sydney.

## 4. Pendências para o editor humano

1. Licença CC BY-NC-ND 4.0 (p. 23).
   - Ela proíbe uso comercial e obras derivadas.
   - As 18 figuras entram inteiras, sem recorte nem alteração, com o crédito "Mukherjee et al. (2026), Communications Chemistry · CC BY-NC-ND 4.0".
   - Cabe ao editor decidir se o site e a newsletter se enquadram como uso não comercial.
2. Estágio Article in Press. É a versão aceita, ainda sem edição final; números, figuras, legendas e até a numeração das páginas podem mudar. No PDF, o campo "Published online" está em branco. A data de 10 de dezembro de 2026 vem da página do artigo na revista.
3. Valores lidos pela reportagem em gráficos, sem número escrito no artigo:
   - massa final na TGA perto de 85% e acima de 95% (Fig. 9), e de 96,5% e 93% (Fig. 18);
   - cerca de 5% a 6% de óxido com espirulina entre pH 9 e 11 (Fig. 11c);
   - pH inicial perto de 5, patamar perto de 12 e cerca de 3,3 hidroxilas por zinco (Fig. 12d);
   - raios de DLS de 1.230 e 615 nm (Fig. 14d) e de 425 e 525 nm (Fig. 16d);
   - na Fig. 3d, a barra de L-ZnOnp-n-ns fica perto de 710 nm, mas o texto diz "~750".
4. Inconsistências da própria fonte. A matéria segue o texto do artigo ou evita o ponto; vale conferir na versão final.
   - Períodos e condições:
     - o grupo do meio é chamado de Arqueano "médio" no texto e de Arqueano "inicial" na Fig. 2;
     - as condições da Fig. 2 não coincidem com a Tabela 1;
     - a TGA rotula a amostra L-ZnOnp-n-s como "Mid-Archean";
     - 15 mL de solução são divididos em dois frascos de 8 mL.
   - Legendas e rótulos das figuras:
     - a legenda original da Fig. 13 troca "with" e "without" (a imagem mostra o certo, e a legenda da reportagem segue a imagem);
     - a Fig. 12f traz o rótulo "-9-ns" num painel com espirulina;
     - a legenda da Fig. 16 chama de "EDS" o painel d, que é de DLS;
     - o eixo da TGA traz o rótulo "Mass loss", mas mostra massa restante;
     - os números da Fig. 2 não têm referência no texto.
   - Referências:
     - as refs. 52, 61 e 64 são citadas, mas faltam na lista;
     - as refs. 17, 24 e 25 não correspondem ao que sustentam;
     - o ano da ref. 29 parece errado;
     - "Zhong" é citado como autor, mas a ref. 30 tem W. J. Li como primeiro autor.
   - Espectros e medidas:
     - no FTIR, o O–H aparece "perto de 1.500 cm⁻¹", e há picos atribuídos à espirulina em amostras sem espirulina (Fig. 14);
     - as posições C–F e C=O do TFAA no texto não batem com o gráfico;
     - o DLS do Hadeano aparece como "500–800" num trecho e "700–800" em outro;
     - no XPS do Hadeano, o O²⁻ é "quase desprezível" num trecho e "maior" em outro;
     - a L-ZnOp-n-ns tem picos fora das faixas de ZnO e mesmo assim 77,7% de óxido;
     - a área superficial específica é afirmada sem medida.
   - Métodos:
     - há dois difratômetros citados (Rigaku Miniflex e Bruker D8);
     - a amostra F-ZnO70-11-s não aparece na Tabela 1;
     - a concentração da "solução de espirulina" não é informada.
5. Inferências da redação a revisar:
   - §27, a espirulina como "variável de efeito mais nítido";
   - §28, a leitura química do teste com TFAA;
   - §44, a lacuna sobre catálise e adsorção como próximo passo.
   Nenhuma das três é atribuída aos autores, mas todas são interpretação.
6. Contexto de confiança média (seção 3): confirmar, se possível, no texto integral de Johnson et al. (2008) e numa página institucional de H. J. Jiang.
7. O material suplementar do artigo não foi baixado nem consultado.
8. A checagem não teve endereço recusado pela rede nem usou endereço novo.
9. Contexto externo acrescentado na revisão de texto, depois da checagem (§17 da versão final): os índices de Miller homenageiam o mineralogista britânico William Hallowes Miller, do século 19, e não o Stanley Miller de 1952. Não está no artigo; a auditoria final o conferiu por conhecimento de referência (Miller publicou a notação em 1839), com confiança alta, sem consulta a fonte externa.

## 5. Contas refeitas

- Carga do raio de laboratório: 0,61 C ÷ 1,602×10⁻¹⁹ C = 3,81×10¹⁸ elétrons; 0,78 C dá 4,87×10¹⁸; 15 C, a carga de um raio típico, dá 9,36×10¹⁹.
- Fração de um raio:
  - 0,61/15 = 4,1% e 0,78/15 = 5,2%; o artigo diz "4 a 5%" (p. 3), e a matéria segue isso;
  - são necessárias de 15/0,78 = 19,2 a 15/0,61 = 24,6 sessões para somar um raio.
- Carga por pulso:
  - 300 s × 5.000 Hz = 1,5×10⁶ pulsos;
  - 0,61 C ÷ 1,5×10⁶ ≈ 407 nC, coerente com 406,66 a 517,28 nC da Tabela 2.
- Energia:
  - 5 kV × 0,61 C = 3,05 kJ e 5 kV × 0,78 C = 3,9 kJ (p. 4);
  - um micro-ondas de 1.000 W gasta isso em 3,05 a 3,9 s.
- Raio natural de 10⁶ kJ:
  - 10⁹ J ÷ 3,6×10⁶ J/kWh = 277,8 kWh;
  - a 1 kW, isso dá 277,8 h, ou 11,6 dias;
  - a razão para o raio de laboratório é 10⁶/3,90 = 256 mil e 10⁶/3,05 = 328 mil.
- pH 12 contra pH 9: 10³, ou mil vezes mais OH⁻.
- Massa teórica de ZnO por frasco: 0,008 L × 0,15 mol/L = 1,2 mmol; 1,2 mmol × 81,38 g/mol = 97,66 mg. Coincide com os 97,656 mg do artigo (p. 13).
- Rendimento relativo: 99,00/29,81 = 3,32 vezes.
- Parâmetro de Auger:
  - 2010,106 − 2009,329 = 0,777 eV;
  - com incerteza combinada de cerca de 0,047 eV, a diferença fica perto de 16 desvios-padrão;
  - contra a incerteza de uma só medida, 0,777/0,034 = 22,9 e 0,777/0,033 = 23,5.
- Fio de cabelo de 50 a 100 µm ÷ 50 nm = 1.000 a 2.000 vezes.
- Fluxo de 0,5 mL/min × 60 min = 30 mL por hora.
- Razão OH:Zn na alimentação do fluxo: 1 mol/L ÷ 0,15 mol/L ≈ 6,7.
- Datas:
  - de 1952 a 2026 são 74 anos;
  - Hadeano mais Arqueano, de 4,5 a 2,5 bilhões de anos atrás, somam cerca de 2 bilhões de anos.
- Campo do plasma: 10 kV/cm (p. 3), cerca de um terço do rompimento do ar seco à pressão ambiente (cerca de 30 kV/cm).
- Escala: 1 nm = 10⁻⁶ mm.

## 6. Figuras

- Estão presentes as 18 figuras da fonte, inteiras e na ordem do artigo, como pede a licença NC-ND. As legendas originais ficam nas páginas 5 a 21 (Fig. 1 na p. 5, Fig. 18 na p. 21).
- Cada uma das 18 imagens foi aberta e comparada com a legenda da reportagem, com o texto alternativo e com a legenda original.
- Quatro legendas mudaram:
  - fig02, item 18;
  - fig06, item 12;
  - fig07, item 13;
  - fig16, item 11.
- As outras 14 estão corretas.
- A fig13 descreve a imagem como ela é: sem espirulina em cima, com espirulina embaixo. A legenda original troca os dois.
- Crédito: o mesmo nas 18, "Crédito: Mukherjee et al. (2026), Communications Chemistry · CC BY-NC-ND 4.0", conforme a ficha.
- Posição dos marcadores:
  - cada [[FIGURA:id]] fica logo depois do parágrafo que discute a figura, na ordem de fig01 a fig18;
  - nenhum abre ou fecha o texto;
  - a fig01, resumo gráfico do estudo, fica depois do §1. Uma tentativa de movê-la para mais adiante foi desfeita, porque quebraria a ordem das figuras.
- Imagens: os arquivos fig01.png a fig18.png foram mantidos sem alteração.

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, com o PDF ao lado.

### Numeração e contagens

- Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem: 5.913 palavras e 45 parágrafos.
- A revisão de texto veio depois e dividiu dois parágrafos, e a versão final tem 47:
  - o §18 da checagem virou os §18 e §19 (o ultravioleta ganhou parágrafo próprio);
  - o §30 da checagem virou os §31 e §32 (a pergunta do cenário K e o procedimento).
- Para achar na versão final um parágrafo citado nas seções 2 a 4: do §19 ao §29 da checagem, some 1; do §31 em diante, some 2.

### O que a revisão de texto mudou

- O diff por parágrafo entre a cópia anterior à revisão e a versão final mostra retoques nos 45 parágrafos. A reportagem passou de 5.913 para 6.379 palavras.
- As mudanças foram de estilo e de explicação para o leigo:
  - frases longas partidas em duas ou três;
  - atribuições variadas (“afirmam os autores”, “ressalvam os pesquisadores”, “conclui o artigo”, “justificam Mukherjee e colegas”, “registra o estudo”);
  - glosas novas para pH, mol por litro, pressão parcial, cátodo, ordem de grandeza, fase, difratograma, tetraedro, região de impressão digital, número de onda, coloide, EDS, refluxo, rede cristalina, área superficial específica, amida, carbonila, precursor, controle hidrodinâmico e fluorescência;
  - um contexto externo novo, a origem do nome dos índices de Miller (pendência 9).
- Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra o PDF. Números, unidades, nomes, datas e as 27 citações seguiram fiéis.
- Quatro trechos tinham mudado de sentido e foram corrigidos (números de parágrafo da versão final):
  1. §13, atribuição de uma conta.
     - Estava: “Somar a carga de um só raio exigiria, nessa mesma conta, de 19 a 25 sessões completas.”
     - Ficou: “Pela conta da reportagem, somar a carga de um só raio exigiria de 19 a 25 sessões completas.”
     - Motivo: logo depois de uma citação dos autores, a frase revisada fazia a conta parecer deles. Ela é da reportagem (seção 5).
  2. §20, agregados no espalhamento de luz.
     - Estava: “Como uma nanopartícula tem no máximo 100 nanômetros, o que se mediu foram agregados, grãos grudados como flocos de neve que viram bola.”
     - Ficou: “Bem acima dos 100 nanômetros que delimitam uma nanopartícula, esses valores indicam, segundo o artigo, agregados, e não partículas isoladas, com grãos grudados como flocos de neve que viram bola.”
     - Motivo: a revisão transformou em dedução da reportagem uma conclusão do artigo (“aggregates rather than isolated primary ZnO nanoparticles”, p. 8). O tamanho acima de 100 nm, sozinho, não prova agregação.
  3. §9, Arqueano tardio.
     - Estava: “águas de 20 a 50 graus”.
     - Ficou: “temperaturas de 20 a 50 graus”.
     - Motivo: a figura-síntese (p. 6) anota só “20-50 C”, sem dizer que é a temperatura da água.
  4. §16, ambiente de inspiração do Hadeano.
     - Estava: “pH abaixo de 10 e água de 20 a 30 graus”.
     - Ficou: “pH abaixo de 10 e temperaturas de 20 a 30 graus”.
     - Motivo: o artigo fala de ambientes locais “at moderate temperatures (20–30 °C)” (p. 5), sem especificar a água.
- Mudanças da revisão conferidas e mantidas, entre as que mexiam em sentido:
  - “calculam os pesquisadores” para os 4% a 5% da carga de um raio: a conta é do artigo (p. 3);
  - “O cátodo, o eletrodo negativo, é de tungstênio” (p. 3);
  - “No balanço do grupo do Hadeano”: o parágrafo-síntese do artigo fecha a seção do Hadeano (p. 10);
  - “a conversão foi bem mais longe” no lugar de “andou bem mais depressa”: melhora, porque o cenário K não mediu velocidade;
  - “praticamente 100%” em pH 12 (“~100%”, p. 14);
  - os valores da curva de pH atribuídos por inteiro à leitura do gráfico, coerente com a pendência 3;
  - “depende tanto de escolher a forma quanto de maximizar a conversão” (“not only about maximizing conversion, but also about selectivity to morphology”, p. 19);
  - a receita verde “que ainda exige soda”, em que a espirulina “influencia a formação das sementes de cristal” (p. 18);
  - a atmosfera “neutra (nem rica em hidrogênio, nem em oxigênio)”, glosa correta do termo.
- Depois da checagem, as legendas de fig02, fig04, fig08 e fig10 receberam retoques só de estilo (frase partida, “picos fortes de zinco e oxigênio”, “depois da reação”). O sentido não mudou, e os 18 créditos seguem iguais.

### Auditoria da postagem e do kit

- post-blog.md: números, nomes, datas e citações conferidos contra a matéria e o PDF. Entre eles, os 4% a 5% da carga, os 3,05 a 3,90 kJ, as frações de 77,7%, 63,8%, 28,4% e 31,5%, a série de 0% a 75,65%, os 12,77%, 29,81% e 99%, as 3,3 vezes, os 120 a 200 graus, os 12 autores, o 10 de dezembro e as duas citações. Duas correções:
  1. Terceiro parágrafo.
     - Estava: “O mineral mais lembrado é o sulfeto de zinco”.
     - Ficou: “Um dos candidatos é o sulfeto de zinco”.
     - Motivo: o artigo apresenta o ZnS como um candidato entre vários (“Among several other metals, ZnS nanocatalysts are hypothesized…”, p. 2). “Mais lembrado” não tem base.
  2. Décimo sexto parágrafo.
     - Estava: “Sem espirulina, os agregados saíram com cerca de metade do tamanho dos feitos no frasco.”
     - Ficou: “Sem espirulina, os agregados saíram menores que os feitos no frasco.”
     - Motivo: a “metade” vem dos raios de 1.230 e 615 nm lidos no gráfico pela reportagem (pendência 3). O artigo diz só que o fluxo deu raio hidrodinâmico menor (p. 19).
- Na postagem, ficaram conferidos e sem mudança: aspas curvas; “escreveram os autores no artigo” duas vezes; a linha da revista e o “Saiba mais” iguais aos da ficha e ao DOI de fonte.json; a palavra-chave e as quatro secundárias presentes; termos técnicos explicados na primeira menção; estágio de publicação certo (versão aceita, ainda sem a edição final).
- kit.json: uma correção, no segundo parágrafo do meta-texto.
  - Estava: “o raio de bancada pesou pouco”.
  - Ficou: “o raio de bancada não foi o protagonista”.
  - Motivo: sob nitrogênio puro, o plasma elevou a fração de óxido de 63,8% para 77,7%. O artigo diz que o plasma “não aumentou universalmente” o ZnO, não que pesou pouco.
- Título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, hashtags e briefing foram conferidos sem outra mudança. As aspas simples retas do título SEO são a convenção do blog e ficaram. Os parágrafos indicados no briefing (1, 7 e 16) coincidem com a posição dos marcadores de imagem.
- Metadados:
  - tags_blog e tags_maiusculas idênticas, com 30 itens em maiúsculas e sem repetição;
  - estimativa_palavras regravada de 6379 para 6387, e seo.contagem_palavras de 825 para 820 (contagem_paragrafos, 18, confere);
  - veiculo_curto e licenca_curta presentes e publicáveis em fonte.json;
  - os 18 créditos no formato da ficha, com autor, ano, revista e licença;
  - nenhuma legenda cita figura pelo número do artigo;
  - nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta.

### Alterado por último sem nova conferência

- Nada. As sete correções desta auditoria foram conferidas contra o PDF ao serem feitas, e as contagens foram refeitas pelo validador depois delas.

Estado final: reportagem com 6.387 palavras, 47 parágrafos e 18 figuras; corpo da postagem com 820 palavras em 18 parágrafos, 836 contando tudo (corpo, intertítulo, linha da revista e “Saiba mais”); validar.py tudo com os seis validadores (fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md) APROVADOS, sem erro nem aviso.

Revisão final da edição: 15 achados confirmados, reconferidos contra o PDF. Quatro apontavam a mesma grafia da tag e da cartola, dois apontavam o mesmo lide, e o achado geral das frases longas nas legendas se sobrepunha aos da fig02, fig04 e fig05; cada problema entrou uma vez só. Mudanças:

1. editorial.json (cartola e 5º item de tags_blog) e kit.json (5º item de tags_maiusculas). Estava: “QUÍMICA PRÉ-BIÓTICA”. Ficou: “QUÍMICA PREBIÓTICA” (cartola “ASTROBIOLOGIA · QUÍMICA PREBIÓTICA”). Motivo: grafia da casa, a mesma da 01 desta edição e da hashtag #QuímicaPrebiótica do próprio kit. As duas listas seguem idênticas, com as 30 tags na mesma ordem.
2. post-blog.md, parágrafo 1 (lide). Estava: “e a água alcalina, o calor e a espirulina pesaram mais que um raio em miniatura”. Ficou: “e água alcalina, calor e espirulina pesaram mais que um raio em miniatura”. Motivo: o lide é uma frase só e tinha 51 palavras, acima do teto de 50 por frase. Fica com 48, sem mudar o sentido.
3. post-blog.md, parágrafo 5. Estava: “ainda sem a edição final [...] e colegas de Sydney, Brisbane e Taiwan”. Ficou: “ainda sem edição final [...] e colegas de Adelaide, Sydney, Brisbane e Taiwan”. Motivo: 6 dos 12 autores são da Adelaide University (afiliações 1 e 2, p. 1), e a frase dava a entender que só os dois citados eram de lá. O parágrafo segue com 44 palavras.
4. post-blog.md, parágrafo 10. Estava: “No Hadeano, o gás pesou mais que o raio. Na difração de raios X, que identifica cristais pelo modo como desviam esses raios”. Ficou: “No grupo do Hadeano, o gás pesou mais que o raio. [...] que identifica cristais pelo desvio desses raios”. Motivo: é resultado dos ensaios inspirados no Hadeano (p. 5; Tabela 1, p. 3, com pH 10 e cerca de 20 °C), não afirmação sobre o próprio éon. O parágrafo segue com 46 palavras.
5. post-blog.md, parágrafo 15. Estava: “3,3 vezes os 29,81% obtidos sem ela”. Ficou: “contra 29,81% sem ela”. Motivo: a razão era conta da redação, sem atribuição, ao lado de números do artigo, que dá só 29,81% e 99,00% (p. 14). Com “pelas contas da reportagem”, o parágrafo passaria de 50 palavras; ficou com 44.
6. post-blog.md, parágrafo 16. Estava: “Os autores propõem que o zinco passe por uma forma dissolvida, o zincato, antes de virar cristais mais organizados [...]. Esse intermediário não foi medido, e só o produto final foi analisado.” Ficou: “Os resultados, dizem os autores, são compatíveis com a passagem do zinco por uma forma dissolvida, o zincato, antes de virar óxido [...]. Esse intermediário não foi medido, só o produto final.” Motivo: o artigo não propõe a via do zincato; diz que os dados são compatíveis com uma via já descrita na literatura, “but does not prove” (pp. 14, 15 e 18; refs. 12, 23 e 30). “Cristais mais organizados” não tem base, porque o hidróxido de partida já é cristalino (p. 14). O parágrafo segue com 44 palavras.
7. kit.json, seo.linha_fina. Estava: “Experimento com raio de bancada, água alcalina e espirulina mostra que”. Ficou: “Testes com e sem raio de bancada, em água alcalina e com ou sem espirulina, indicam que”. Motivo: os ensaios com plasma foram todos em pH 10 e a cerca de 20 °C (Tabela 1, p. 3), pH e temperatura variaram na série sem plasma (p. 13), e a ligação entre as séries é da conclusão do artigo (p. 21).
8. kit.json, seo.contagem_palavras de 820 para 814, pelo validador (seo.contagem_paragrafos segue 18).
9. figuras.json, legenda_pt da fig02. Estava: “As setas indicam as três frentes de trabalho [...] e passagem da batelada ao fluxo contínuo. Embaixo, as condições ambientais [...] a cada período (os ensaios com plasma acabaram feitos todos em pH 10, a partir de cerca de 20 graus Celsius).” Ficou: “Setas indicam três frentes [...] e fluxo contínuo. Embaixo, as condições [...] a cada período. Os ensaios com plasma foram todos feitos em pH 10, a partir de cerca de 20 graus Celsius.” Motivo: a legenda tinha 111 palavras, acima da convenção de 40 a 100, e uma frase de 51. Fica com 100 palavras e frases de até 33, com o conteúdo da correção 18 mantido (Fig. 2, p. 6; Tabela 1, p. 3). Das duas correções propostas, entrou o texto mais curto, com o fim em frase própria, como pedia a outra.
10. figuras.json, legenda_pt da fig04. Estava: “e um pouco de enxofre do sulfato; em c,”. Ficou: “e um pouco de enxofre, provavelmente do sulfato. Em c,”. Motivo: o artigo diz que o enxofre “probably originated from the precursor ZnSO4” (p. 9), como já dizia a reportagem; a frase tinha 56 palavras.
11. figuras.json, legenda_pt da fig05. Estava: “em c, o infravermelho, com bandas de matéria orgânica; em d,”. Ficou: “em c, o infravermelho, com bandas que podem vir de hidroxilas, de hidróxido residual e de matéria orgânica da espirulina. Em d,”. Motivo: o artigo dá três origens possíveis para as bandas extras (“may originate from surface hydroxyl groups, residual Zn(OH)2, and spirulina-derived organic components”, p. 10); a frase tinha 62 palavras.
12. figuras.json, legenda_pt das fig03, fig04, fig05, fig06, fig07, fig12, fig13, fig14 e fig16. Estava: “; em ” (e “; de e a h,” na fig03). Ficou: “. Em ” (e “. De e a h,”). Motivo: a descrição dos painéis formava frases de 52 a 81 palavras, acima do teto de 50. A troca é só de pontuação; o “(embaixo); setas amarelas” da fig13 ficou como estava. Pela licença CC BY-NC-ND 4.0, as imagens e os 18 créditos não mudaram.

Achados confirmados não aplicados: a outra correção do lide (“se formaram em frascos que imitam uma Terra primitiva simplificada”), porque o mesmo problema já se resolveu com a troca menor do item 2, que mantém “imitam de modo simplificado a Terra primitiva”. Também não entraram as instruções dos achados de regravar a linha de estado final anterior e de remontar as páginas com build_site.py: a linha nova vem abaixo, e a coordenação remonta o site (até lá, index.html, kit.html, a capa e edicao-completa.html mostram o texto antigo). Nenhuma frase da postagem nem das 18 legendas passa de 50 palavras.

Estado final: reportagem com 6.387 palavras, 47 parágrafos e 18 figuras; corpo da postagem com 814 palavras em 18 parágrafos, 830 contando tudo (corpo, intertítulo, linha da revista e “Saiba mais”); validar.py tudo com os seis validadores (fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md) APROVADOS, sem erro nem aviso; confere_edicao.py sem erro.
