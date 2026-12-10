# VERIFICAÇÃO — matéria 06 (CO₂ de Europa mapeado pelo JWST) · edição de 9 de dezembro de 2026

Checagem feita em 10 de dezembro de 2026 contra o texto integral do artigo (arXiv:2612.07876v1, PDF de 21 páginas, com tabelas e figuras abertas no próprio PDF), o registro do arXiv e a nota do Astrobiology.com de 9 de dezembro; "p. N" é a página do PDF da versão 1 do arXiv, que coincide com a numeração impressa no artigo, e "P N" é o número do parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações conferidas uma a uma (242 ocorrências de números, 11 citações diretas, cerca de 60 nomes de pessoas, instituições, missões, instrumentos e regiões de Europa, e cerca de 40 relações de causa e efeito ou interpretações).
- figuras.json: 13 legendas (cerca de 80 afirmações, 63 delas numéricas), 13 créditos, rótulos originais e páginas, cada legenda comparada com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, tags, fontes, autoria, afiliações, estágio de publicação, identificadores e licença).
- Total aproximado: 445 afirmações.
- Saldo: 17 erros e imprecisões corrigidos (14 no texto e 3 em legendas), 13 suavizações, 15 acréscimos de completude, 1 acréscimo de contexto explicativo e 1 correção de metadado. Nenhum marcador de figura precisou ser movido.
- O texto passou de 44 para 47 parágrafos (três parágrafos divididos para acomodar acréscimos) e de 5.533 para 5.912 palavras.
- Validadores: `validar.py materia` APROVADO (5.912 palavras, 47 parágrafos, 13 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (13 figuras); `validar.py fonte` APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. P6. Estava: "não deixava saber onde e como o gás estava guardado". Ficou: "não deixava saber com segurança onde e como o composto estava guardado". Motivo: o CO₂ está preso em material sólido, não em forma de gás (p. 1).
2. P14. Estava: "três gaussianas simétricas reduziram pela metade o erro quadrático médio; uma quarta quase não ajudou". Ficou: "reduziram pela metade a raiz do erro quadrático médio dos resíduos; componentes extras quase não ajudaram". Motivo: a fonte fala em "residual root-mean-square error" e em aumentar o número de gaussianas "beyond three" (p. 3).
3. P14. Estava: "com os demais parâmetros limitados a três desvios-padrão em torno da mediana". Ficou: "com as demais posições e larguras limitadas a três desvios-padrão em torno da mediana e as profundidades entre 0 e 0,3, ou até 30% de absorção". Motivo: a legenda da figura de histogramas informa limites de 0 a 0,3 para as profundidades (p. 14).
4. P16. Estava: "nem de artefatos do NIRSpec, que crescem perto das bordas do disco". Ficou: "nem de artefatos de subamostragem do NIRSpec, problemas que crescem perto das bordas do disco". Motivo: a fonte fala em "undersampling artifacts" e diz que ruído, efeitos de geometria e artefatos crescem todos perto das bordas (p. 4).
5. P21. Estava: "Tara absorve cerca de 2,25 vezes mais que o terreno comum". Ficou: "Tara absorve pouco mais que o dobro do terreno comum". Motivo: precisão falsa; a razão de medianas arredondadas (0,009/0,004) tem incerteza grande, porque o terreno sem caos tem ± 0,002 µm (p. 19; conta na seção 5).
6. P26. Estava: "com posições medianas de 4,268 µm". Ficou: "com posições típicas de 4,268 µm". Motivo: o cabeçalho da tabela 2 diz "Average" para esse componente e a legenda diz "median" (p. 7); o termo neutro evita afirmar o que a fonte não define.
7. P31. Estava: "Onde há mais gelo, pesa mais o vale longo." Ficou: "Onde há mais gelo, pesa mais o vale de 4,27 µm." Motivo: ambiguidade; "longo" se refere ao comprimento de onda (p. 8).
8. P32. Estava: "somaram todos os *spaxels* de cada geometria". Ficou: "tiraram a média de todos os *spaxels* de cada geometria". Motivo: a fonte diz "we average all spaxels" (p. 8).
9. P33. Estava: "medidas de Calisto, de 0,034 ± 0,005 e 0,025 ± 0,003". Ficou: "de 0,034 ± 0,005 no hemisfério anterior e 0,025 ± 0,003 no posterior". Motivo: os dois valores são de hemisférios diferentes de Calisto (p. 9).
10. P36. Estava: "junto de uma falha entre detectores do NIRSpec". Ficou: "junto de uma lacuna entre os detectores do NIRSpec". Motivo: "detector gap" é a faixa não coberta entre os dois detectores, não uma falha de funcionamento (p. 10).
11. P38. Estava: "na distância de Europa o plasma se move a cerca de 118 km/s e a lua, a cerca de 14 km/s". Ficou: "se acompanhasse à risca a rotação do planeta, o plasma passaria pela órbita de Europa a cerca de 118 km/s, contra cerca de 14 km/s da lua". Motivo: 118 km/s é a velocidade de corrotação ideal calculada pela reportagem, não uma medida do plasma; a frase passou a hipotética (conta na seção 5).
12. P42 (antes no fim de P41). Estava: "Um filme de sal marinho com CO₂, irradiado a 70 kelvin e aquecido a 100 kelvin, gera dois mínimos, mas fora das posições de Europa." Ficou: "Um filme de sal marinho com CO₂ irradiado a 70 kelvin, medido por Villanueva e colegas, gera dois mínimos, mas fora das posições de Europa, e a versão mais irradiada e aquecida a 100 kelvin tampouco acerta, na leitura da reportagem." Motivo: a figura de comparação mostra duas curvas distintas (70 K e, depois de mais irradiação, 100 K), da referência Villanueva et al. 2023; os dois mínimos aparecem na curva de 70 K (p. 11).
13. P44. Estava: "Em Ganimedes, a banda principal é única, perto de 4,26 µm". Ficou: "perto de 4,26 µm nas baixas latitudes, e nos polos se desloca para o vermelho até lembrar a do CO₂ em gelo amorfo". Motivo: a posição de 4,26 µm vale só para as baixas latitudes (p. 12).
14. P45. Estava: "embora o caos de Europa seja bem mais gelado que o lado de Jápeto sujo de poeira de Febe". Ficou: "embora o caos de Europa seja bem mais gelado, no espectro, que o lado posterior de Jápeto, contaminado pela poeira escura vinda de Febe". Motivo: a frase antiga podia ser lida como o lado escuro (anterior) de Jápeto; a fonte compara com o lado posterior ("spectrally icy", p. 12).
15. Legenda de fig12 (Figure A6 do artigo). Estava: "Nos três primeiros, as bandas crescem juntas (r de 0,74 a 0,97)". Ficou: "No anterior, no subjoviano e no antijoviano, as bandas crescem juntas (r de 0,74 a 0,97)". Motivo: a frase vinha logo depois da lista anterior, posterior, subjoviano e antijoviano, e "três primeiros" apontava o hemisfério errado (p. 18).
16. Legenda de fig06 (Figure 6 do artigo). Estava: "filme de sal marinho com CO₂ irradiado a 70 K e depois aquecido a 100 K". Ficou: "filme de sal marinho com CO₂ irradiado a 70 K (linha contínua) e, depois de mais irradiação, aquecido a 100 K (tracejado)". Motivo: são duas curvas, como mostra a figura (p. 11).
17. Legenda de fig05 (Figure 5 do artigo). Estava: "médias por hemisfério". Ficou: "médias de cada geometria de observação (os quatro hemisférios e a vista anterior/subjoviana)". Motivo: o painel tem cinco curvas e cinco pontos, não quatro (p. 10).

### Suavização

1. P1. Estava: "Em todos aparece um pequeno vale". Ficou: "Em todos os cantos da lua aparece um pequeno vale". Motivo: a fonte fala em sinais claros "across the entirety of Europa's surface", sem afirmar detecção em cada pixel (p. 4).
2. P26. Estava: o ombro de 4,240 µm "some nas altas latitudes e no lado posterior". Ficou: "deixa de ser distinguível [...], talvez por um deslocamento do componente de 4,25 µm que o encobre". Motivo: "not distinctly visible, possibly resulting from a blue-shift of the ν3,2 minimum" (p. 6).
3. P27. Estava: "migra bruscamente para o azul". Ficou: "migra de forma acentuada para o azul". Motivo: "dramatic blue-shift" indica intensidade, não abruptez (p. 15).
4. P28. Estava: "e é isso que, nos espectros, faz o vale de 4,27 µm parecer se fundir". Ficou: "o que pode explicar por que, nos espectros, o vale de 4,27 µm parece se fundir". Motivo: "This could explain" (p. 17).
5. P30. Estava: "nas altas [latitudes] [...] a relação se inverte". Ficou: "em boa parte das altas [...] a relação se inverte". Motivo: "across much of the colder, icier upper latitudes" (p. 7).
6. P35. Estava: "Íons energéticos produzem desde realces [...] e os elétrons incidem em duas lentes". Ficou: "Para íons energéticos, os modelos preveem desde realces [...] e os elétrons devem incidir em duas lentes". Motivo: "is expected to", "are predicted to" (p. 9).
7. P36. Estava: "Nesse caso, os precursores deveriam estar à vista." Ficou: "Nesse caso, seria de esperar que parte dos precursores continuasse à vista." Motivo: "we might expect" (p. 10).
8. P37. Estava: experimentos de Chandra e colegas "ainda não reproduzem os espectros do Webb". Ficou: "ainda não reproduzem com clareza". Motivo: "do not so far provide clear matches" (p. 10).
9. P38. Estava: "e a geografia da radiação a oferece". Ficou: "e a geografia da radiação sugere uma". Motivo: a explicação pela radiação é hipótese dos autores ("we suggest", p. 1 e p. 10–11).
10. P39. Estava: "e íons de enxofre alcançam o equador e os polos". Ficou: "e os íons de enxofre devem alcançar, conforme a energia, o equador e os polos". Motivo: "are predicted to bombard [...] depending on energy" (p. 11).
11. P47. Estava: o carbono "se apaga do lado" posterior. Ficou: "rareia do lado". Motivo: o CO₂ continua presente no hemisfério posterior, com bandas mais fracas (∼0,008%, p. 5).
12. Legenda de fig11 (Figure A5 do artigo). Estava: "o que ajuda a explicar". Ficou: "o que pode ajudar a explicar". Motivo: "This could explain" (p. 17).
13. P12. Estava: "fatia um campo de 3 por 3 segundos de arco". Ficou: "fatia um campo de cerca de 3 por 3 segundos de arco". Motivo: contexto externo; o campo do IFU do NIRSpec é de cerca de 3,1 por 3,2 segundos de arco.

### Completude

1. P6. Acrescentado: "Em 2008, G. B. Hansen e McCord sugeriram, de forma tentativa, uma ligação com material escuro da superfície". Fonte: p. 1.
2. P8 (novo parágrafo, dividido de P7). Acrescentado: as análises de 2023 não encontraram correspondência com CO₂ em gelo de água amorfo, em clatrato ou em filossilicatos. Fonte: p. 2.
3. P13. Acrescentado: escala dos *spaxels* "de 320 a 347 quilômetros, conforme a visita". Fonte: legenda da tabela 1, p. 3.
4. P16. Acrescentado: dados reduzidos com a versão 1.18.1 do *pipeline* de calibração do JWST. Fonte: p. 2.
5. P19. Acrescentado: as estimativas de concentração "não consideram a porosidade nem os materiais que não são gelo". Fonte: p. 5.
6. P20. Acrescentado: absorções "com intensidade parecida" no caos mosqueado e no de baixa luminosidade. Fonte: p. 5.
7. P21. Acrescentado: as margens da tabela são o desvio-padrão das medidas; Annwn oriental tem 36 *spaxels* e Dyfed, 9. Fonte: tabela A1, p. 19.
8. P32. Acrescentado: não há sinal do componente largo e deslocado para o vermelho do ¹³CO₂ visto em misturas de CO₂ e água de laboratório (He et al. 2018). Fonte: p. 8.
9. P33. Acrescentado: a comparação com Calisto é ambígua "porque o mesmo trabalho relata valores maiores, talvez afetados por um artefato". Fonte: p. 9.
10. P35. Acrescentado: a migração do CO₂ pela superfície é possibilidade que o grupo não descarta. Fonte: "we cannot rule out", p. 9–10.
11. P36. Acrescentado: bandas de carbonato perto de 3,4 e 3,9 µm e a ressalva de que carbonatos hidratados têm bandas discretas e são mais difíceis de detectar. Fonte: p. 10.
12. P37. Acrescentado: ano (2026) do trabalho de Chandra e colegas. Fonte: referências, p. 19.
13. P42 (novo parágrafo, dividido de P41). Acrescentado: Schiltz e colegas decompuseram a banda de misturas de CO₂ e água em dois componentes (moléculas embutidas no gelo e presas em poros e fissuras), sem casar com Europa, e não mediram a banda de combinação. Fonte: p. 11–12.
14. P44 (dividido do antigo parágrafo das outras luas). Acrescentado: deslocamento para o vermelho do CO₂ nos polos de Ganimedes e associação do CO₂ de Calisto a crateras de impacto em dados de maior resolução da *Galileo*. Fonte: p. 12.
15. P45. Acrescentado: Hipérion e Jápeto têm bandas de combinação igualmente estreitas e quase na mesma posição; o mecanismo comum proposto vale "às três luas". Fonte: p. 12.

### Contexto externo acrescentado

1. P8. Explicações curtas dos termos que passaram a aparecer antes da seção de laboratório: gelo amorfo "sem estrutura cristalina", clatratos como "gaiolas formadas por moléculas de água" e filossilicatos como "minerais da família das argilas". Conhecimento consolidado de química e mineralogia.

### Metadados

1. editorial.json. Estava: "estimativa_palavras": 5533. Ficou: 5912, número do validador após as correções. fonte.json, título, linha fina, chamada, tags e fontes foram conferidos e não precisaram de mudança.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos com conhecimento enciclopédico; os dois últimos itens também por busca na web):

1. Europa descoberta por Galileu Galilei em janeiro de 1610; diâmetro de cerca de 3.122 km contra 3.474 km da Lua; órbita de 3,55 dias a cerca de 671 mil km de Júpiter; ressonância com Io e Ganimedes e aquecimento de maré (P5).
2. Oceano global de água salgada sob a crosta, com a evidência do campo magnético induzido medido pelo magnetômetro da *Galileo*, publicada por Kivelson e colegas em 2000 (P5).
3. Sonda *Galileo*, da NASA, em órbita de Júpiter de 1995 a 2003 (P6).
4. Michael E. Brown conhecido pela descoberta do planeta anão Éris (P2).
5. JWST como parceria NASA, ESA e CSA, lançado em 25 de dezembro de 2021 num Ariane 5, perto do ponto L2, a cerca de 1,5 milhão de km, com espelho de 6,5 m em 18 segmentos; NIRSpec fornecido pela ESA; modo IFU e cubo de dados (P12).
6. Faixa da luz visível (0,4 a 0,7 µm), definição de micrômetro, princípio da espectroscopia de absorção (P9).
7. Geometria da molécula de CO₂, modos ν₁ e ν₃, composição dos núcleos de carbono-12 e carbono-13 (P10).
8. Conamara Chaos, fotografada pela *Galileo*, como exemplo de terreno caótico (P17).
9. Centros dos hemisférios anterior (90° W) e posterior (270° W) e rotação sincronizada (P18).
10. Coeficiente de correlação de Pearson, definição (P24); *sputtering*, radiólise, *impact gardening* e MeV, definições (P25, P36, P39).
11. Júpiter com o campo magnético mais intenso entre os planetas, rotação de 9 h 55 min, íons de enxofre e oxigênio lançados pelos vulcões de Io (P38).
12. Carbonatos registrados pela sonda *Dawn*, da NASA, em Ceres (P36); Febe, Jápeto e Hipérion como luas de Saturno (P35, P40, P44–P45).
13. *Europa Clipper*, da NASA, lançada em outubro de 2024, com chegada a Júpiter prevista para 2030 (11 de abril, segundo o JPL), 49 sobrevoos de Europa e o espectrômetro de infravermelho MISE (P46). Confirmado por busca na web (páginas do JPL e da NASA).
14. *JUICE*, da ESA, lançada em 14 de abril de 2023, com dois sobrevoos de Europa previstos para julho de 2032 (P46). Confirmado por busca na web (páginas da ESA).

Confiança média (corretos na ordem de grandeza, mas dependem de convenção ou de estimativas que variam):

1. Temperatura da superfície "da ordem de uma centena de kelvin" (P6); estimativas publicadas vão de cerca de 80 a 130 K, conforme latitude e hora local.
2. Espessura da crosta "entre poucos e algumas dezenas de quilômetros" (P5); as estimativas variam conforme o modelo.
3. "O carbono é a espinha dorsal da química da vida tal como a conhecemos" (P4): formulação corrente de divulgação, não tirada do artigo.
4. MISE "capaz de mapear a superfície com detalhe muito maior que os 336 quilômetros" do Webb (P46): correto em termos gerais; a resolução exata depende da distância de cada sobrevoo e não foi conferida em número.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: as datas e números da *Europa Clipper* (chegada em abril de 2030, 49 sobrevoos) e da *JUICE* (dois sobrevoos em julho de 2032) foram confirmados pelos resumos das páginas do JPL, da NASA e da ESA, sem leitura integral dessas páginas.
2. Valores lidos em gráficos: P11 ("perto de 17%" na banda de combinação e "cerca de um quarto" na banda principal, lidos no espectro do pixel de 5° N, 70° W); P41 e P42 (comportamento das amostras de laboratório na figura de comparação, inclusive a posição dos dois mínimos do filme de sal marinho); legenda de fig05 ("perto de 0,04" para o hemisfério posterior e "entre 0,02 e 0,03" para os demais). O texto sinaliza essas leituras como da reportagem.
3. Inconsistência da fonte: na figura dos seis espectros (Figure 3, p. 7), as coordenadas dos espectros "Sub-Jovian" (1° N, 174° W) e "Anti-Jovian" (5° N, 353° W) parecem trocadas entre si; a matéria e a legenda não citam essas coordenadas.
4. Inconsistência da fonte: a concentração máxima de ∼0,064% é atribuída aos hemisférios "leading and sub-Jovian [...] near Tara and Powys Regiones" (p. 5), mas Powys Regio fica no lado antijoviano; a matéria diz só "perto de Tara Regio e Powys Regio".
5. Inconsistência da fonte: o apêndice D diz "r ≥ 0.84" para a correlação entre a área total da banda principal e a banda de combinação nos hemisférios anterior, subjoviano e antijoviano (p. 16), mas o gráfico imprime 0,81 para o subjoviano (p. 18); a matéria usa os valores impressos no gráfico.
6. Inconsistência da fonte: na tabela 2 (p. 7), o cabeçalho diz "Median ν3,2" e "Average ν3,3", e a legenda fala em "median band position" para os dois; a matéria passou a dizer "posições típicas" para o componente de 4,27 µm.
7. Inconsistência da fonte: a incerteza de 4,383 ± 0,0004 µm do ¹³CO₂ aparece só no resumo; o corpo do texto dá 4,383 µm sem incerteza (p. 1 e p. 8). No gráfico das razões, o ponto do hemisfério posterior parece perto de 0,041 a 0,042 (texto: 0,043 ± 0,005), e há um quinto ponto (vista anterior/subjoviana) que o texto não lista.
8. Inconsistência da fonte: o artigo diz que o lado posterior de Jápeto é "contaminated by the implantation of dark dust from Phoebe" (p. 12), embora o lado escuro de Jápeto seja o anterior; a matéria reproduz a fonte sem explicar. O editor pode preferir simplificar a frase de P45.
9. Inconsistência da fonte: a referência "C. R. Harris et al. 2020", citada como apoio sobre o estado do gelo e dos sais (p. 7), é o artigo do NumPy nas referências; a matéria não a usa.
10. Estágio de publicação que pode mudar: aceito na *The Planetary Science Journal* segundo o campo "Comments" do arXiv, sem volume, páginas nem DOI da revista; DOI do arXiv (10.48550/arXiv.2612.07876) ainda "pending registration" na página do registro. O cabeçalho do PDF diz "Draft version December 7, 2026", data posterior ao envio (4 de dezembro de 2026). Quando sair a versão da revista, convém conferir números e figuras de novo.
11. Licença e direitos das figuras: CC BY 4.0 vale para a versão do arXiv (confirmada no registro); as 13 figuras (6 numeradas e 7 de apêndice, A1 a A7) são reproduzidas com o crédito da ficha. Conferir se a versão final da revista mantém a mesma licença.
12. Inferências da redação: P38 (analogia do ciclista e da ventania e o cálculo de corrotação ideal; a velocidade real do plasma junto a Europa costuma ficar abaixo da corrotação perfeita); P47 ("como se a lua o exalasse pelas fraturas", figura de linguagem marcada por "como se"); P4 (ligação entre carbono e química da vida).
13. Prenomes que não estão no artigo (a fonte traz só iniciais): Thomas B. McCord, Geronimo Villanueva, Kevin Hand e Richard Cartwright, além de Margaret Kivelson (contexto). São de alta confiança, mas não foram conferidos em fonte primária nesta etapa.
14. Divergência com a ficha da edição: a ficha fala em 6 figuras e 5 tabelas; o PDF tem 6 figuras numeradas, 7 de apêndice e 3 tabelas (tabela 1, tabela 2 e tabela A1).
15. Endereços: nenhum endereço foi recusado nesta etapa. A página do arXiv e a nota do Astrobiology.com foram conferidas nas cópias baixadas pela apuração da edição.
16. Versão conferida: arXiv:2612.07876v1, enviada em 4 de dezembro de 2026.
17. Contas e inferências da redação na postagem curta (acrescentado na auditoria final): "pouco mais que o dobro" (Tara Regio contra o terreno sem caos, razão das medianas 0,009/0,004 da tabela A1, com a incerteza discutida no item 6 da seção 5) e "cerca de um terço da mediana da lua" (0,008/0,023 = 0,35, comparando o menor valor estimado, no hemisfério posterior, com a mediana global) aparecem na postagem sem a marca "pelas contas da reportagem" que a reportagem usa; "Cada pixel mistura terrenos diversos", no parágrafo de ressalvas, é inferência da redação a partir do tamanho dos *spaxels* (336 km) e do critério de mais de 50% da área dentro do caos (p. 19).

## 5. Contas refeitas

1. Pixel e distância São Paulo–Rio (P1): distância em linha reta entre os centros das duas cidades, pela fórmula do grande círculo, de cerca de 361 km; 336 / 361 = 0,93, isto é, cerca de 7% menos. "Pouco menos" confere.
2. Europa em pixels (P1): 3.121,6 km / 336 km = 9,3. "Uns nove quadrados de diâmetro" confere.
3. Temperaturas (P6, P41): 100 K − 273,15 = −173,15 °C; 75 K − 273,15 = −198,15 °C; 90 K − 273,15 = −183,15 °C. Conferem com "173", "198" e "183 graus Celsius abaixo de zero".
4. Poder de resolução (P13): 4,25 µm / 2.700 = 0,00157 µm, cerca de 0,0016 µm; a separação de 0,02 µm entre os dois vales equivale a cerca de 12 vezes esse valor. Confere.
5. Concentração (P19): 0,023% = 0,00023 = 2,3 moléculas de CO₂ por 10.000 de água. "Pouco mais de duas para cada 10 mil" confere. O intervalo de 0,008% a 0,064% corresponde a um fator de 8.
6. Tara contra terreno sem caos (P21): 0,009 / 0,004 = 2,25 com as medianas; com as margens do terreno sem caos (0,004 ± 0,002), a razão pode ir de 0,009 / 0,006 = 1,5 a 0,009 / 0,002 = 4,5. Daí a troca por "pouco mais que o dobro".
7. Massa das moléculas (P10, P34): ¹³CO₂ = 45 u, ¹²CO₂ = 44 u; 45 / 44 = 1,023, cerca de 2% mais pesada. Confere com "meros 2%" da fonte.
8. Corrotação (P38): 2π × 671.034 km / (9,925 h × 3.600 s) = 4.216.250 km / 35.730 s = 118,0 km/s. Órbita de Europa: 2π × 671.034 km / (3,5512 d × 86.400 s) = 4.216.250 km / 306.824 s = 13,7 km/s, cerca de 14 km/s. Conferem como valores ideais.
9. Leituras do espectro (P11): banda de combinação com mínimo em cerca de 0,827 de refletância relativa ao contínuo, 1 − 0,827 = 0,173, perto de 17%; banda principal com mínimo em cerca de 0,735, 1 − 0,735 = 0,265, "cerca de um quarto". Conferem como leitura aproximada.
10. "Quase três décadas" (P47): detecção publicada em 1998; 2026 − 1998 = 28 anos. Confere.
11. Diâmetros (P5): 3.122 / 3.474 = 0,90, Europa cerca de 10% menor que a Lua. "Pouco menos" confere.
12. Correlações (P24): componentes isolados nos hemisférios anterior, subjoviano e antijoviano entre 0,74 e 0,97; área total 0,95, 0,92 e 0,81; hemisfério posterior entre 0,19 e 0,33 (p. 18). Conferem.
13. Energia (P39): 20 MeV = 20 milhões de elétron-volts. Confere.

## 6. Figuras

Cada imagem de `imagens/` foi aberta e comparada com a legenda original do artigo e com a legenda em português; os créditos seguem o formato da ficha ("Crédito: Goldberg et al. (2026), The Planetary Science Journal (aceito), arXiv:2612.07876 · CC BY 4.0") e nenhuma legenda cita outra figura pelo número do artigo.

1. fig01 (Figure 1, p. 4): espectro do pixel de 5° N, 70° W, com os dois quadros ampliados e o ajuste de três gaussianas. Legenda correta. Marcador depois de P10 (modos de vibração), antes de P11, que descreve esse espectro. Posição correta.
2. fig02 (Figure 2, p. 6): quatro discos da banda de combinação em cima, cinco da banda principal embaixo, escala viridis (amarelo forte, roxo fraco). Legenda correta. Marcador depois de P3 (resumo do resultado) e antes de P4, que descreve as cores dos discos. Posição correta.
3. fig03 (Figure 3, p. 7): seis espectros deslocados na vertical; os polos (cinza e azul-claro) com o vale de 4,27 µm mais pesado. Legenda correta; as coordenadas trocadas da fonte não foram citadas. Marcador depois de P25 e antes de P26 ("Em seis pontos escolhidos"). Posição correta.
4. fig04 (Figure 4, p. 9): razão 2,2/2,0 µm em cima (escala de roxo a amarelo) e razão dos dois vales embaixo. Legenda correta, com os coeficientes de 0,85, 0,82 e 0,57. Marcador depois de P30 (indicador de gelo) e antes de P31 (correlação). Posição correta.
5. fig05 (Figure 5, p. 10): cinco curvas por geometria, banda do ¹³CO₂ ampliada sete vezes, cinco pontos de razão. Legenda corrigida (item 17 das correções). Marcador depois de P33 (valores das razões) e antes de P34 (excesso no hemisfério posterior). Posição correta.
6. fig06 (Figure 6, p. 11): dois espectros de Europa e cinco curvas de laboratório. Legenda corrigida (item 16). Marcador depois de P40 e antes de P41 e P42, que tratam das amostras de laboratório. Posição correta.
7. fig07 (Figure A1, p. 14): nove histogramas em três fileiras e três colunas. Legenda correta. Marcador depois de P14 (escolha dos limites do ajuste). Posição correta.
8. fig08 (Figure A2, p. 15): dois espectros de caos quase idênticos e seus modelos. Legenda correta. Marcador depois de P15 (degenerescência). Posição correta.
9. fig09 (Figure A3, p. 16): profundidade dos três componentes em três fileiras de cinco discos. Legenda correta. Marcador depois de P29, que descreve esses mapas. Posição correta.
10. fig10 (Figure A4, p. 17): posição dos componentes de 4,25 e 4,27 µm. Legenda correta. Marcador depois de P27 (deslocamentos para o azul e o vermelho). Posição correta.
11. fig11 (Figure A5, p. 17): largura do componente de 4,27 µm. Legenda suavizada (item 12 da suavização). Marcador depois de P28 (largura e fusão dos vales). Posição correta.
12. fig12 (Figure A6, p. 18): quatro diagramas de dispersão com os coeficientes de Pearson impressos. Legenda corrigida (item 15). Marcador depois de P23 e antes de P24 (Pearson). Posição correta.
13. fig13 (Figure A7, p. 19): espectros médios do ¹³CO₂ antes e depois da remoção do sinal sistemático. Legenda correta. Marcador depois de P32 e antes de P33, que descrevem a remoção. Posição correta.

## 7. Rodadas finais

Auditoria de fechamento feita em 10 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, com o texto integral do artigo (arXiv:2612.07876v1) ao lado.

- Referência das seções anteriores: os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.912 palavras, 47 parágrafos, 13 figuras). A revisão de texto dividiu dois parágrafos, e a numeração da versão final muda assim: os parágrafos 1 a 18 mantêm o número; o antigo 19 virou os parágrafos 19 (método da estimativa de concentração) e 20 (valores); do antigo 20 ao antigo 34, some 1 (21 a 35); o antigo 35 virou os parágrafos 36 (padrões de entrega e de radiação) e 37 (migração do CO₂ e preferência pela origem endógena); do antigo 36 ao antigo 47, some 2 (38 a 49). Os marcadores de figura continuam junto dos mesmos trechos (por exemplo, fig06 depois do novo parágrafo 42, antigo 40).

### Revisão de texto

- O que mudou: a comparação parágrafo a parágrafo entre a versão conferida e a final mostra ajustes de redação em 48 dos 49 parágrafos (só o fecho ficou intacto), 390 palavras a mais (de 5.912 para 6.302) e as duas divisões citadas acima. As mudanças são de ordem das frases, de verbos de atribuição ("relata a equipe", "ressalva o artigo", "escrevem os pesquisadores", "reconhece o artigo", "escrevem Goldberg e colegas") e de explicações para o leigo: ressonância orbital como "compasso regular entre os períodos das três luas" (5), campo magnético induzido pela variação do campo de Júpiter (5), ponto L2 (12), segundo de arco (12), redes de difração (13), refletância (14), artefatos de subamostragem (16), força de banda e caminho óptico (19), área do vale expressa em micrômetros (22), isótopos (10), cloreto de sódio como sal de cozinha (30), CO₂ cristalino segregado (33), fracionamento (35), plasma (40), MeV (41), gelos apolares (45) e os nomes por extenso do MISE e da *JUICE* (48). Nenhum número da fonte foi alterado; mudou só a forma das aproximações ("cerca de" virou "uns", "algo como", "em torno de", "da ordem de"; "cerca de 14 km/s" virou "pouco menos de 14 km/s", e 13,7 km/s confere com o item 8 da seção 5).
- Conferência contra a fonte dos trechos alterados que têm número, nome, data, citação, causa ou grau de certeza: as duas metades do resultado e "a equipe sugere que esse castigo destrua o composto ou atrapalhe sua captura" (3; p. 1 e legenda da figura de mapas, p. 6); CO₂ instável na superfície e preso a hospedeiro não identificado, ligação "em caráter preliminar" com material escuro (6; p. 1, "tentative"); detecção da banda de 2,7 µm e dos dois vales em 2023 (7; p. 2); metanol nunca detectado (8; p. 2); poder de resolução "da ordem de 2.700" e 12 visitas (13; p. 2–3 e tabela 1); "um componente mais profundo pode fazer o papel de outro mais largo" (15; p. 3, "degeneracies between the depth of each Gaussian and the width of their neighboring components"); "Os três problemas crescem perto das bordas" (16; p. 4); método de Hand e Brown, 7,4 × 10⁻¹⁷ cm por molécula a 100 K, 3 × 10²² moléculas por cm³, 50 µm, 0,023%, 0,008% e 0,064% (19 e 20; p. 4–5); distribuição como "traço real da superfície" (21; p. 5); área do vale por integração do espectro sem contínuo e valores da tabela A1 (22; p. 3 e 19); falta de correlação "que o artigo classifica como intrigante" (25; p. 16, "puzzling"); "ainda não se sabe" a causa dos deslocamentos (29; p. 16, "it is unclear"); o componente de 4,27 µm "enfraquece mais que os outros no hemisfério posterior" (30; p. 16, "noticeably weaker than the other components", formulação mais fiel que a anterior); correção do sinal sistemático "sem alterar muito a grandeza medida" (34; p. 8 e 19); "Goldberg e colegas acham essa explicação improvável" (35; p. 9); migração não descartada e preferência pela origem endógena porque a ligação com o caos "se explica com mais naturalidade por trocas de material entre o subsolo e a superfície através da crosta" (37; p. 9–10, "more naturally explained by processes related to subsurface exchange through the ice shell", "we thus favor an endogenic interpretation"); orgânicos "entre 3,3 e 3,4 µm" e Ceres como planeta anão (38; p. 10); conclusão e as duas citações (39; p. 10); "Todas essas vias aparecem no artigo como hipóteses" (41; p. 11); vibração simétrica que "sozinha não absorve no infravermelho" (42; p. 11, "infrared inactive"); Schiltz e colegas, 2024 (44; p. 11–12); "por isso o grupo sugere um mecanismo de captura comum às três luas", com o caos "do hemisfério anterior" (47; p. 12, "Europa's chaos terrains across the leading hemisphere are still much more spectrally icy [...] Therefore, we suggest", formulação mais fiel que a anterior).
- Uma frase ajustada nesta rodada: no parágrafo 7, a revisão tinha trocado "Detectaram ainda uma segunda banda" por "Os dois trabalhos detectaram ainda uma segunda banda", o que atribui cada detecção a cada um dos dois artigos; a fonte credita as duas descobertas às "initial JWST observations" em conjunto, citando os dois trabalhos juntos (p. 2). Ficou: "Essas primeiras observações detectaram ainda uma segunda banda", como na fonte, sem mudar a contagem de palavras.
- As correções, suavizações e acréscimos da checagem sobreviveram à revisão: os itens 1 a 14 de "Erros e imprecisões", os itens de "Suavização" e os de "Completude" da seção 2 continuam no texto com o sentido conferido (nos números novos de parágrafo).
- Metadados reescritos depois da checagem: em editorial.json, o título passou a "Mapa global do Webb liga o CO₂ de Europa ao terreno caótico e o mostra escasso no lado bombardeado por Júpiter", a linha fina a "Distribuição apoia a origem interna do carbono, mas nenhuma mistura testada em laboratório reproduz por inteiro o espectro do composto" e a chamada ganhou "Telescópio Espacial James Webb" e "radiação do planeta"; conferidos contra a fonte (p. 1, 5, 10–12), sem correção. Em figuras.json, a legenda da fig04 diz "o vale de 4,27 µm pesa mais" em vez de "o vale mais longo pesa mais", a mesma troca do item 7 da seção 2, que não registrava a legenda; confere com a p. 9.

### Postagem curta e kit

Conferidos contra a reportagem e a fonte: 12 observações de 2022 a 2025 (tabela 1, p. 3); 1610 e 3.122 km (contexto, seção 3); detecção da *Galileo* em 1998 (p. 1); os dois artigos de 2023 na *Science* (referências, p. 21); 336 km e a distância São Paulo–Rio (p. 2–3; seção 5, item 1); "pouco mais que o dobro" (tabela A1, p. 19; seção 5, item 6); 0,023%, 0,064% e 0,008% (p. 5); "cerca de um terço da mediana" (0,008/0,023 = 0,35); 9 horas e 55 minutos e 3,55 dias (contexto); plasma de Io e bombardeio do hemisfério posterior (p. 10–11); vales de 4,25 e 4,27 µm (p. 1); *Europa Clipper* em 2030 (seção 3, item 13); as duas citações, traduções fiéis de "our data are consistent with the interpretation that the observed CO2 reflects CO2 once dissolved in Europa's internal ocean" (p. 10) e de "no laboratory mixtures comprised of species detected on Europa's surface have produced a robust spectral match to its CO2" (p. 11–12), atribuídas como "escreveram os autores no artigo" duas vezes; título SEO, alternativos, linha fina, meta-descrição, slug, chamada, manchete e parágrafos do meta-texto, hashtags e briefing (imagem 1 antes do parágrafo 1, imagem 2 antes do 9, imagem 3 antes do 13, iguais aos marcadores). Palavra-chave "lua Europa" no lide e as quatro secundárias no texto; termos técnicos explicados na primeira menção (terreno caótico, hemisférios, NIRSpec, infravermelho, magnetosfera, plasma, endógena e exógena, carbonatos, micrômetro); aspas curvas no corpo (o título SEO usa aspas simples retas em 'cicatrizes', como o formato aceita para o blog); linha da revista conforme o estágio (aceito na *The Planetary Science Journal*, disponível no arXiv); "Saiba mais" igual ao DOI do arXiv de fonte.json. Correções:

1. post-blog.md, parágrafo 9. Estava: "onde confirma em Powys Regio o que estudos anteriores só sugeriam". Ficou: "e reforça em Powys Regio a ligação que estudos anteriores só sugeriam". Motivo: a fonte diz que a vista antijoviana "solidifies the tentative association" com Powys Regio (p. 5); "confirma" prometia mais que isso.
2. post-blog.md, parágrafo 11. Estava: "a concentração estimada cai para uns 0,008%". Ficou: "desce a até uns 0,008%". Motivo: 0,008% é o limite inferior das estimativas, atingido no hemisfério posterior ("range from ∼0.008% on the trailing hemisphere", p. 5), não um valor típico daquele lado.
3. post-blog.md, parágrafo 14. Estava: "A ligação com o caos favorece a origem endógena". Ficou: "Para o grupo, a ligação com o caos favorece a origem endógena". Motivo: a preferência pela origem endógena é interpretação dos autores ("we thus favor an endogenic interpretation", p. 10); sem atribuição, soava como fato estabelecido.
4. post-blog.md, parágrafo 18. Estava: "materiais capazes de prender o gás". Ficou: "materiais capazes de prender o CO₂". Motivo: em Europa o CO₂ está preso em material sólido, não em forma de gás (mesmo motivo do item 1 da seção 2).
5. kit.json, meta_texto.manchete. Estava: "O CARBONO APARECE ONDE O GELO SE PARTIU". Ficou: "O CARBONO SE CONCENTRA ONDE O GELO SE PARTIU". Motivo: o CO₂ aparece em toda a superfície; o que acompanha o caos é a força das bandas (p. 4–5).
6. kit.json, primeiro parágrafo do meta-texto. Estava: "como o Webb reuniu 12 observações feitas entre 2022 e 2025 [...] e montou com o espectrógrafo NIRSpec o mapa". Ficou: "como a equipe reuniu 12 observações do Webb feitas entre 2022 e 2025 [...] e montou com os dados do espectrógrafo NIRSpec o mapa". Motivo: quem reuniu as visitas de três programas e montou o mapa foi o grupo (p. 2).
7. kit.json, seo.contagem_palavras: de 812 para 817, número do validador depois das correções 1 a 4; seo.contagem_paragrafos continua 18.
8. fonte.json, veiculo: aspas retas trocadas por curvas em “Accepted to the Planetary Science Journal”.

Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras (6302) e seo.contagem_palavras e contagem_paragrafos (817 e 18) iguais aos números do validador; veiculo_curto ("The Planetary Science Journal (aceito) · arXiv") e licenca_curta ("CC BY 4.0 (versão do arXiv)") presentes e publicáveis; os 13 créditos seguem o formato da ficha, com autores, ano, veículo e estágio e licença; nenhuma legenda em português cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos publicáveis da matéria (dossie.md traz, como prevê o formato, alertas de apuração para a redação). A pendência 17 da seção 4 foi acrescentada nesta rodada.

### Alterações finais

Nada ficou sem conferência: a troca do parágrafo 7 da reportagem e as oito correções acima foram relidas contra a fonte depois de feitas, e os seis validadores e a conferência da edição rodaram de novo depois da última alteração de texto. Esta seção e a pendência 17 foram os últimos acréscimos.

Estado final: reportagem com 6.302 palavras, 49 parágrafos e 13 figuras; postagem com 817 palavras em 18 parágrafos no corpo e 842 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS (0 erro, 0 aviso).
