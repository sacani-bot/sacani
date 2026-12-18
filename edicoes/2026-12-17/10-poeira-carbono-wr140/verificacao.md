# VERIFICAÇÃO — matéria 10 (sobrevivência da poeira de carbono de WR 140) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF da versão v1 do arXiv:2612.23269 ("Draft version December 16, 2026", 18 páginas), a página de resumo do arXiv, a cópia salva do post do Astrobiology.com de 17 de dezembro, o dossiê e a ficha de apuração da edição; "p. N" é a página do PDF da v1, e "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 370 afirmações (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito, 14 citações entre aspas e 3 expressões citadas), uma a uma, contra o texto, as tabelas 1 e 2 e as figuras do PDF.
- figuras.json: cerca de 80 itens (12 legendas, textos alternativos, créditos, páginas e rótulos), com cada imagem aberta e comparada à figura do PDF.
- editorial.json: cerca de 15 itens (título, linha fina, chamada, fontes, estimativa de palavras).
- fonte.json: cerca de 45 itens conferidos: autoria completa (28 nomes), afiliações, identificadores, datas, número de páginas (18, confirmado), licença e financiamento.
- Total aproximado: 510 afirmações.
- Saldo: 12 erros e imprecisões corrigidos (8 na matéria, 4 nas legendas), 9 suavizações (7 na matéria, 2 nas legendas), 3 acréscimos de completude, 1 trecho de contexto externo acrescentado e 1 correção de metadado. As 14 citações diretas são traduções fiéis de frases existentes na fonte, sem condição suprimida, e as 3 expressões entre aspas ("frequentemente negligenciada", "muito alta", "de baixo para cima") correspondem a "often overlooked", "very high" e "bottom-up" (p. 2, 11 e 12).
- Validadores, depois das correções: materia APROVADO (5.767 palavras, 45 parágrafos, 12 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (12 figuras); fonte APROVADO. Maior parágrafo: 159 palavras.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §17. Estava: "um grão em equilíbrio a 200 kelvins cairia para uns 83, enquanto o perfil medido indica perto de 140, numa conta da reportagem". Ficou: "... enquanto, com o expoente de −0,15, ficaria perto de 140, numa conta da reportagem". Motivo: 140 K é conta com o expoente, não leitura do perfil; o artigo diz que o perfil medido cai de mais de 200 K (a menos de 5.000 au) a cerca de 160 K (além de 40.000 au), p. 4.
2. §18. Estava: "todos bem mais rasos que −0,38, com média de −0,15", apresentado como resultado da tabela. Ficou: "todos bem mais rasos que −0,38. O artigo resume o conjunto em cerca de −0,15, embora a média simples dos 18 valores da tabela dê −0,12, pela conta da reportagem." Motivo: a média dos 18 índices da Tabela 1 (p. 5) é −0,12; o −0,15 é o resumo dado pelo texto (p. 6). Conta na seção 5.
3. §18. Estava: "Grãos em equilíbrio com a luz das estrelas não dariam esse padrão." (logo depois da frase sobre os picos de brilho, ambígua). Ficou: "Grãos apenas em equilíbrio com a luz das estrelas não dariam quedas tão suaves." Motivo: o artigo diz que os índices ficam entre o limite dos nanogrãos e o dos grãos em equilíbrio, indicando mistura (p. 6 e 10).
4. §8. Estava: "segundo medidas de 2021 de Thomas e colegas". Ficou: "segundo um trabalho de 2021 de Thomas e colegas". Motivo: 2021 é o ano da publicação citada (Thomas et al. 2021, MNRAS), não da medida (p. 3 e p. 18).
5. §13. Estava: "As medidas usam aberturas em fatia de anel...". Ficou: "Os espectros e as medidas em três filtros usados na modelagem saem de aberturas em fatia de anel...". Motivo: as aberturas servem para extrair os espectros do MRS e as SEDs de três bandas (p. 3); os perfis de temperatura usam cortes radiais (p. 4).
6. §34. Estava: "a linha crítica vai de pouco menos de 100 Å ... a pouco mais de 200 Å na região das conchas 1 e 2". Ficou: "... a cerca de 200 Å na concha 1 e perto de 250 Å na concha 2, leitura da reportagem". Motivo: leitura da Figura 8 (p. 12), eixo logarítmico.
7. §35. Estava: "o que completa a queda de massa". Ficou: "o que, segundo o artigo, resulta na queda geral de massa da concha 1 para a 2". Motivo: tradução mais fiel de "which results in the overall decrease in dust mass from Shell 1 to Shell 2" (p. 11).
8. §43. Estava: "Os grãos de WR 140 são de carbono amorfo rico em compostos aromáticos". Ficou: "Os grãos de WR 140 foram modelados como carbono amorfo rico em compostos aromáticos, com base em estudos anteriores". Motivo: é escolha de modelo (hidrocarbonetos amorfos de Jones et al. 2013), justificada por Lau et al. (2022) e Taniguchi et al. (2025), p. 8.
9. Legenda de fig05. Estava: "À esquerda, recorte do mapa de temperatura na direção C1". Ficou: "À esquerda, recorte da imagem na direção C1". Motivo: a legenda original (p. 7) não diz que o painel é um mapa de temperatura, e não há barra de cores; as aberturas das conchas estão sobre os arcos mais brilhantes, o que sugere imagem de brilho (nos mapas de temperatura, as conchas são as regiões mais frias).
10. Legenda de fig03. Estava: "As linhas verticais cinza marcam os picos de brilho das conchas." Ficou: "Nos painéis de C1, as linhas verticais cinza marcam os picos de brilho das conchas." Motivo: só a fileira de C1 tem essas linhas (legenda e figura, p. 5).
11. Legenda de fig08. Estava: "A faixa roxa indica o tamanho típico dos grãos maiores ... e a faixa laranja, o da nanopoeira". Ficou: "A linha tracejada roxa indica o tamanho típico dos grãos maiores ... e a laranja, o da nanopoeira ...; as faixas sombreadas em volta delas são as incertezas." Motivo: na Figura 8, os centros são as linhas tracejadas e as faixas são as incertezas (legenda original, p. 12).
12. Legenda de fig09. Estava: "feitas cerca de um ano depois". Ficou: "feitas pouco mais de um ano depois". Motivo: de 27 de julho de 2022 a 8 de setembro de 2023 são 408 dias (p. 3).

### Suavização

13. §5. Estava: "Parte do material também se forma no próprio meio interestelar". Ficou: "Parte dela também pode se formar no próprio meio interestelar". Motivo: "dust may also form in-situ in the interstellar medium" (p. 2).
14. §8. Estava: "a formação de poeira nesse choque depende de um resfriamento intenso". Ficou: "... é possibilitada por um resfriamento intenso". Motivo: "is enabled by significant radiative cooling" (p. 2).
15. §16. Estava: "arcos em tons de 100 a 250 kelvins que mudam pouco do centro para a periferia". Ficou: "... que esfriam devagar do centro para a periferia". Motivo: nos mapas da Figura 2 (p. 4) as cores mudam, de cerca de 200 K perto do par a cerca de 110 K na borda do mapa de 7,7/21; o resultado é a queda lenta, não a ausência de variação.
16. §20. Estava: "O valor medido, entre os dois limites, indica uma mistura das duas populações." Ficou: "... sugere uma mistura das duas populações." Motivo: "suggest that the dust around WR 140 contains populations of both" (p. 10).
17. §30. Estava: "Para os autores, a evidência mais convincente da queda está nesses dois pontos". Ficou: "Para os autores, talvez a evidência mais convincente da queda esteja nesses dois pontos". Motivo: "Perhaps the most convincing evidence" (p. 11).
18. §38. Estava: "São pontos que costumam ser corrigidos até a versão final." Ficou: "São pontos que podem mudar até a versão final." Motivo: generalização sem respaldo; não há confirmação de aceite nem de revisão.
19. §44. Estava: "O método tem limites declarados, como ...". Ficou: "O método tem suposições e limites que o próprio artigo registra, como ...". Motivo: o índice β e a falta de desprojeção em C1 e C0 aparecem no artigo como suposições justificadas, não como limitações declaradas (p. 3–4); a componente única e o tamanho dos grãos aparecem como ressalvas (p. 4 e 11).
20. Legenda de fig02. Estava: "Os tons mudam pouco do centro para a borda". Ficou: "As cores variam de forma gradual do centro para a borda". Motivo: o mesmo do item 15.
21. Legenda de fig05. Estava: "Os intervalos saem de 2% a 9% mais quentes que as conchas; os aglomerados ficam a cerca de 2% delas ou menos". Ficou: "Pela leitura aproximada do gráfico, os intervalos saem de 2% a 9% mais quentes ..., e os aglomerados ficam a cerca de 2% delas ou menos". Motivo: valores lidos no gráfico, não escritos no texto da fonte (p. 7).

### Completude

22. §12. Acrescentado: "Os dados estão disponíveis no MAST, o arquivo que guarda as observações do Webb, sob o identificador 10.17909/3mkq-ck18." Fonte: p. 3 e p. 13.
23. §27. Acrescentado: "Os dois centros da nanopoeira superam os 10 Å com que o resumo a define, descompasso que o artigo não comenta." Fonte: definição "a ≤ 0.001 µm" (p. 1 e 6) contra centros de 42 ± 23 Å e 31 ± 11 Å (p. 9).
24. §39. Acrescentado: os centros da nanopoeira das conchas 3 e 4 (106 e 80 Å, anotados na Figura 6, p. 9), a delimitação "Nas conchas 7 a 16" para a faixa dos grãos maiores (570 a 1.370 Å, Figura 12, p. 16) e a observação de que os gráficos de massa param em cerca de 46.600 au, "um pouco antes dos 50 mil au citados no resumo, numa leitura da reportagem" (Figura 7, p. 10; resumo, p. 1).

### Contexto externo acrescentado

25. §12. "o arquivo que guarda as observações do Webb", descrição do MAST (Arquivo Mikulski para Telescópios Espaciais, do STScI). Confiança alta.

### Metadados

26. editorial.json. Estava: "estimativa_palavras": 5627. Ficou: 5767, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pela redação; marcado quando houve busca):

- A imagem de WR 140 feita pelo Webb foi divulgada em outubro de 2022 (§1): NASA e JPL publicaram em 12 de outubro de 2022, com "pelo menos 17" anéis (busca na web, páginas da NASA, do JPL e da ESA); o artigo de Lau et al. (2022) está na Nature Astronomy, 6, 1308 (p. 17).
- WR 140 fica na constelação do Cisne (§1); IPAC é centro do Caltech, em Pasadena (§3, a fonte grafa "Pascadena"); o STScI opera o Webb (§3).
- O Webb é da NASA com a ESA e a CSA e foi lançado em 25 de dezembro de 2021; o MIRI foi feito por um consórcio europeu com o JPL e cobre cerca de 5 a 28 micrômetros (§11); "W" dos filtros indica banda larga (§12); o MAST guarda os dados do Webb (§12).
- Definições: estrela Wolf-Rayet, subclasses WC e WN, estrelas O e sequência principal, estrelas AGB, metalicidade, kelvin, unidade astronômica e o símbolo "au" da União Astronômica Internacional, parsec, segundo de arco, ångström, distribuição espectral de energia, PAHs e suas bandas em 6,2, 7,7 e 11,3 micrômetros (§4, §5, §6, §7, §13, §24, §25, §26, §41).
- Charles Wolf e Georges Rayet, 1867, Observatório de Paris (§6).
- Temperatura da superfície do Sol, 5.772 K, valor nominal da IAU (§7).
- Tuthill, Monnier e Danchi (1999), Keck, espiral de poeira de WR 104, a "nebulosa cata-vento" (§10); prenomes John (J. D.) Monnier e William (W. C.) Danchi (§10), Bruce Draine e Aigen Li (§19), Thiem Hoang, do KASI, citado nos agradecimentos como "T. Hoang" (§32), Joris Witstok (§41).
- A RATD foi proposta em 2019 por Hoang e colegas na Nature Astronomy (§32); a descrição física do torque radiativo e da ruptura por tensão centrífuga (§33).
- Witstok et al. (2023) usaram a feição de absorção ultravioleta em 2.175 Å (§41).
- A nitidez de um telescópio piora com o comprimento de onda, e dividir imagens de resolução diferente cria falsas variações nas bordas (§15): explicação da redação para o "resolution matching" do artigo.
- Densidade do açúcar de mesa, cerca de 1,59 g/cm³ (§26).
- Poeira interestelar acaba nas nuvens onde nascem estrelas e planetas, e a superfície dos grãos é sítio de formação de moléculas (§43): apresentado na matéria como contexto geral, fora do que o artigo discute.

Confiança média (conta ou comparação da redação, conferida por busca ou por valor de referência):

- "cerca de 20 vezes a de um aço de construção comum" (§34): aço estrutural ASTM A36 tem resistência à tração de 400 a 550 MPa (busca na web); 10 GPa dá de 18 a 25 vezes.
- Passagens pelo periastro no fim de 2016 e por volta do fim de 2024 (§12, §45): conta da redação a partir das fases da fonte; uma proposta de observação do satélite XRISM, vista só no resumo da busca, dá 22 de novembro de 2024 para a passagem mais recente.
- "Da Terra à Lua em menos de dois minutos e meio" (§9): distância média Terra-Lua de 384.400 km.
- Analogia da chama da vela (§8) e demais analogias (ferreiro, panela e gota, cristal de açúcar, rebolo de esmeril): imagens didáticas, sem afirmação numérica.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint v1 do arXiv, enviado em 14 de dezembro de 2026; o registro indica o DOI 10.3847/1538-4357/aeca4c, do The Astrophysical Journal, que em 18 de dezembro de 2026 ainda não estava ativo. Reconferir antes de publicar; se o DOI passar a funcionar, a matéria (§3) e a ficha da fonte precisam ser atualizadas.
2. Versão conferida: v1, PDF "Draft version December 16, 2026". Uma v2 ou a versão da revista pode corrigir números e figuras (ver item 5).
3. Licença e direitos: o arXiv usa licença não exclusiva de distribuição, que não é licença aberta. As 12 figuras entram inteiras com "reprodução para fins jornalísticos". O painel a da Figura 1 é adaptado de Lau et al. (2022), da Nature Astronomy, o que acrescenta direitos de terceiros a avaliar.
4. Valores lidos em gráficos, não escritos no texto da fonte (todos marcados como leitura na matéria): intervalos 9% e 2% mais quentes nas conchas 4 e 8 (Fig. 5, §23 e legenda de fig05); massa de cerca de 4,4 e 2,4 × 10⁻⁹ M☉ nas conchas 1 e 2, "metade" e "um terço" (Fig. 7, §30 e §31); fim dos gráficos de massa em cerca de 46.600 au (Fig. 7, §39); linha crítica perto de 100, 200 e 250 Å (Fig. 8, §34). Os tamanhos de grão das conchas 3 a 16 e os expoentes do Ciclo 1 são anotações impressas nas Figuras 6, 10 e 12, não no texto.
5. Inconsistências da fonte, registradas e não resolvidas: (a) luminosidade da Wolf-Rayet de 1 × 10⁶ L☉ no texto e 9,3 × 10⁵ L☉ na Tabela 2 (p. 8); (b) expoente de equilíbrio −0,4 no resumo e −0,38 no corpo (p. 1, 5, 6, 10); (c) média dos expoentes dada como −0,15 (p. 6), quando a média simples da Tabela 1 dá −0,12; (d) Figura 11, dita do Ciclo 1, idêntica à Figura 4 do Ciclo 2, com legenda que fala em Ciclo 2 (p. 15); (e) legenda da Figura 8 com "Shell 1 and Shell 1" e as duas linhas desenhadas como tracejadas (p. 12); (f) eixo da Figura 1c rotulado em ångströms com valores em micrômetros (p. 2); (g) nanopoeira definida como a ≤ 0,001 µm (10 Å), com centros ajustados de 13 a 106 Å (p. 1, 6, 9, 16); (h) "70% desagregada a menos de 7.090 au" (p. 12) contra "queda de quase 50%" entre as conchas 1 e 2 (p. 11), e fim do processamento "nos primeiros 10.000 au" (resumo) contra "nos primeiros 13 anos" (p. 12); (i) SEDs de "10 conchas em C1 e C0" (p. 8), mas ajustes de C1 até a concha 16 (Fig. 12) e massas só até cerca de 46.600 au (Fig. 7), enquanto o resumo fala em sobrevivência "até pelo menos 50.000 au"; (j) o texto remete ao "painel direito" da Figura 7 para as massas, que estão no painel esquerdo (p. 10); (k) o texto diz que a Figura 8 mostra que os grãos deixam de ser suscetíveis à RATD depois da concha 2 (p. 11), mas no gráfico a linha crítica na concha 2 (cerca de 250 Å) continua abaixo do centro de 700 Å dos grãos maiores; (l) "ϕ ≈ 4.45" para a observação de 2020 (p. 13), fase impossível (provável 0,45); (m) conclusões dizem que profundidades ópticas foram calculadas, sem resultado mostrado (p. 12); (n) "Rose et al. 2026" e "Galliano et al. 2008" citados sem entrada na lista de referências (p. 2); (o) grafias "Pascadena", "United Kingdon", "Compiégne"; o arXiv e o post grafam "Tuthil" (a matéria usa Tuthill, como o PDF).
6. Inferências da redação, todas marcadas na matéria: idade de mais de um século das conchas externas e cerca de 125 anos da concha 16; datas dos periastros; 19 vezes; 4.350 au por órbita; número de átomos dos grãos (supõe carbono puro e "a" como raio); 4% da massa da Lua; "o artigo não esclarece se [as massas] representam a concha inteira, o que impede convertê-las em produção por órbita" (§29); provável troca de arquivo na Figura 11 (§38); faixas retas no mapa de 7,7/15 de 2022 lembrando raios de difração (§36; a NASA descreve os oito raios da imagem de 2022 como artefatos do telescópio).
7. Convenção do tamanho: o artigo diz "grain size" e usa "a"; a matéria, seguindo a ficha, trata "a" como raio. Uso corrente na literatura, mas o artigo não diz.
8. Contexto confirmado só por resumo de busca: data de 12 de outubro de 2022 da divulgação da imagem; resistência à tração do aço A36; data de 22 de novembro de 2024 do periastro (não usada literalmente na matéria, que fala em "por volta do fim de 2024, pelas contas da reportagem").
9. Endereços que não abriram ou não foram abertos: o site do Astrobiology.com não foi consultado nesta etapa (sessão bloqueada pelo site; usada a cópia salva do post); o DOI do The Astrophysical Journal não resolvia em 18 de dezembro de 2026 (apuração da edição); o título de Lieb et al. (2025) não foi confirmado na apuração (o site da revista bloqueou acesso automatizado). Nenhum outro endereço foi recusado nesta checagem.

## 5. Contas refeitas

- Distância: 1,64 kpc × 3.261,6 anos-luz por kpc = 5.349 anos-luz, "cerca de 5.350" (§1). Confere.
- 50.000 au ÷ 63.241 au por ano-luz = 0,79 ano-luz (§4). Confere.
- 68.850 au ÷ 63.241 = 1,09, "aproximadamente 1,1 ano-luz" (§39). Confere.
- Periastro contra apastro: (1 − 0,8993) ÷ (1 + 0,8993) = 0,1007 ÷ 1,8993 = 0,0530; 1 ÷ 0,0530 = 18,9, "umas 19 vezes" (§8). Confere.
- 2.600 km/s × 3.600 s = 9.360.000 km/h, "uns 9,4 milhões" (§9). Confere.
- Terra-Lua: 384.400 km ÷ 2.600 km/s = 147,8 s = 2 min 28 s, "menos de dois minutos e meio" (§9). Confere, por pouco.
- Espaçamento por órbita: 2.600 km/s × 7,93 anos × 31.557.600 s/ano = 6,507 × 10¹¹ km; ÷ 149.597.871 km/au = 4.349 au, "aproximadamente 4.350 au" (§9), contra 4.380 au da fonte (p. 5). Confere.
- Velocidade em au por ano: 2.600 × 31.557.600 ÷ 149.597.871 = 548 au/ano.
- Escala angular: a 1.640 pc, 1″ corresponde a 1.640 au (definição do parsec); 2,67″ × 1.640 = 4.379 au, "4.380 au" (§18, fonte p. 5). Confere.
- Periastro anterior: 27/07/2022 = 2022,57; 0,71 × 7,93 = 5,63 anos; 2022,57 − 5,63 = 2016,94. Com 08/09/2023 = 2023,69 e 0,85 × 7,93 = 6,74: 2016,95. "Fim de 2016" (§12). Confere. Seguinte: 2016,95 + 7,93 = 2024,88, "por volta do fim de 2024" (§45). Confere.
- Intervalo entre as visitas: 27/07/2022 a 08/09/2023 = 408 dias, 13,4 meses, "mais de um ano" (§37) e "pouco mais de um ano" (legenda de fig09). Confere.
- Temperaturas: 200 K − 273,15 = −73,15 °C, "73 graus Celsius negativos"; 160 K = −113,15 °C, "113 graus negativos" (§16); 490 K = 216,85 °C, "217 graus Celsius" (§40). Conferem.
- Expoente de equilíbrio: −2 ÷ (4 + 1,2) = −0,385, "perto de −0,38" (§17). Confere.
- Dez vezes mais longe: 200 K × 10^−0,38 = 200 × 0,417 = 83,4 K, "uns 83"; 200 K × 10^−0,15 = 200 × 0,708 = 141,6 K, "perto de 140" (§17). Conferem; corrigida a atribuição (item 1).
- Perfil citado pela fonte: de 200 K (a menos de 5.000 au) a 160 K (além de 40.000 au), fator 8 na distância: ln(0,8) ÷ ln(8) = −0,107; a 10 vezes a distância, isso daria cerca de 156 K, não 140.
- Média da Tabela 1: conchas 0,092 + 0,152 + 0,119 + 0,137 + 0,092 + 0,144 + 0,131 + 0,082 + 0,139 = 1,088 (média 0,121); intervalos 0,134 + 0,121 + 0,089 + 0,092 + 0,108 + 0,105 + 0,168 + 0,062 + 0,197 = 1,076 (média 0,120); total 2,164 ÷ 18 = 0,120, ou −0,12 (§18). Faixa: de −0,062 (E, 7,7/21, intervalo) a −0,197 (E, 15/21, intervalo). Confere.
- Grão de 1 nm de raio: volume 4/3 × π × (10⁻⁷ cm)³ = 4,19 × 10⁻²¹ cm³; massa 1,6 × 4,19 × 10⁻²¹ = 6,70 × 10⁻²¹ g; átomo de carbono 12 × 1,6605 × 10⁻²⁴ g = 1,993 × 10⁻²³ g; 6,70 × 10⁻²¹ ÷ 1,993 × 10⁻²³ = 336, "uns 300" (§19). Grão de 3 nm: 336 × 27 = 9.072, "uns 9 mil" (§27). Conferem.
- 10⁻⁵ s = 1/100.000 s, "um centésimo de milésimo de segundo" (§19), = 10 microssegundos, "esfriando em microssegundos" (§45). Confere.
- Tamanhos: 0,001 µm = 1 nm = 10 Å; 9 × 10⁻⁴ µm = 9 Å; 42 Å = 4,2 nm; 31 Å = 3,1 nm; 698 Å = 69,8 nm (§4, §26, §27). Conferem.
- Massa: 1,52 × 10⁻⁹ M☉ × 1,989 × 10³⁰ kg = 3,02 × 10²¹ kg, "cerca de 3 × 10²¹"; Lua 7,342 × 10²² kg; 3,02 ÷ 73,42 = 4,1%, "perto de 4%" (§29). Confere.
- Resistência à tração: 1 erg/cm³ = 10⁻⁷ J ÷ 10⁻⁶ m³ = 0,1 Pa; 10¹¹ erg/cm³ = 10¹⁰ Pa = 10 GPa (§34). Aço A36: 10.000 MPa ÷ 550 MPa = 18 e ÷ 400 MPa = 25, "cerca de 20 vezes". 10¹¹ ÷ 10⁹ = 100, "cem vezes menos". Conferem.
- Movimento próprio: 600 mas = 0,6″; 0,6 × 1.640 au = 984 au, "perto de mil au" (§40). Confere.
- Idade da concha 16: 5,6 anos (concha 1, p. 11) + 15 × 7,93 = 124,6 anos, "perto de 125 anos" (§39); pela velocidade, 68.850 ÷ 548 = 125,6 anos. Confere. Concha 17: 5,6 + 16 × 7,93 = 132,5 anos, "mais de um século" (§1).
- Leitura da Figura 7 (eixo linear): concha 1 ≈ 4,4 × 10⁻⁹ M☉; concha 2 ≈ 2,4 × 10⁻⁹; 2,4 ÷ 4,4 = 0,55, "cerca de metade"; média das conchas 3 a 11 do imageador em C1 ≈ 1,47 × 10⁻⁹; 1,47 ÷ 4,4 = 0,33, "em torno de um terço", coerente com os 30% (§31). Incluída a concha 2 do imageador (≈ 2,0 × 10⁻⁹), a média vai a ≈ 1,52 × 10⁻⁹, o valor do texto (p. 10).
- Países das afiliações: Estados Unidos, Japão, Reino Unido, Alemanha, Canadá, França, México e Austrália, oito (§2). Confere.

## 6. Figuras

Cada imagem foi aberta e comparada com a figura e a legenda do PDF; todas são a figura inteira, sem separar painéis, com o crédito "Crédito: Lieb et al. (2026), arXiv:2612.23269 (preprint) · reprodução para fins jornalísticos". Nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Figure 1, p. 2): confere; a legenda informa a adaptação de Lau et al. (2022) e o rótulo trocado do eixo do painel c. Marcador depois do §13 (direções C1, C0 e E e aberturas), posição correta.
- fig02 (Figure 2, p. 4): confere (ordem dos painéis 7,7/21, 15/21, 7,7/15; escala de 100 a cerca de 250 K); suavizada a frase sobre a variação dos tons. Marcador entre o §15 (método dos mapas) e o §16 (o que os mapas mostram), correto.
- fig03 (Figure 3, p. 5): os 18 expoentes impressos conferem com a Tabela 1; corrigida a frase das linhas verticais, que só existem em C1. Marcador depois do §17 (inclinação das curvas), correto.
- fig04 (Figure 4, p. 6): confere (cores, fatores 100 e 3.000, expoentes de −1,91 a −3,39, eixos logarítmicos). Marcador depois do §21 (perfis de brilho), correto.
- fig05 (Figure 5, p. 7): corrigida a descrição do painel esquerdo e marcada como leitura a faixa de 2% a 9%. Marcador entre o §22 (aberturas nas conchas 4 a 8) e o §23 (resultado), correto.
- fig06 (Figure 6, p. 9): confere (conchas 1 a 6, distâncias e tamanhos anotados, cores das curvas). Marcador depois do §27 (ajuste do DustEM), correto.
- fig07 (Figure 7, p. 10): confere (símbolos, eixos, razões perto de 0,2 em C1 e E e de 0,05 em C0). Marcador entre o §29 (massas) e o §30 (queda da concha 1 para a 2), correto.
- fig08 (Figure 8, p. 12): corrigida a descrição de linhas e faixas; a legenda em português evita o "Shell 1 and Shell 1" do original. Marcador entre o §33 (mecanismo da RATD) e o §34 (tamanho crítico), correto.
- fig09 (Figure 9, p. 14): confere; ajustado "pouco mais de um ano". Marcador depois do §36 (apêndice de 2022), correto.
- fig10 (Figure 10, p. 14): os expoentes impressos (de −0,06 a −0,22) conferem com o §37. Marcador depois do §37, correto.
- fig11 (Figure 11, p. 15): visualmente idêntica a fig04 (mesmas curvas e expoentes; diferença de pixels só de renderização); a legenda em português avisa da provável troca. Marcador depois do §38, que trata disso, correto.
- fig12 (Figure 12, p. 16): confere (conchas 7 a 16, de 28.960 a 68.850 au; nanopoeira de 32 a 13 Å). Marcador depois do §39, correto.
