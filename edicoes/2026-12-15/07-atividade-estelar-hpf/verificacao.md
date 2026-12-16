# VERIFICAÇÃO — matéria 07 (precisão dos indicadores de atividade estelar no espectrógrafo HPF) · edição de 15 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra a versão 1 do preprint no arXiv (arXiv:2612.17626v1, PDF de 28 páginas, cabeçalho "Draft version December 14, 2026"), com tabelas, equações e as 19 figuras conferidas diretamente nas páginas do PDF e nas imagens extraídas; "p. N" é a página do PDF, e "§N" é o parágrafo de texto da versão final da matéria, contado sem os marcadores de figura.

## 1. Quanto foi conferido

Foram conferidas cerca de 480 afirmações: cerca de 330 em materia.md (números, unidades, incertezas, datas, nomes, instrumentos, instituições, relações de causa, 15 trechos entre aspas e as comparações do cotidiano), cerca de 110 nas 19 legendas de figuras.json (comparadas com a legenda original e com a imagem), cerca de 12 em editorial.json e cerca de 30 em fonte.json (autores, afiliações, identificadores, licença, número de páginas e de figuras). Saldo: 13 erros e imprecisões corrigidos (8 no texto e 5 nas legendas), 5 suavizações, 11 acréscimos de completude, nenhum fato externo novo e 1 correção de metadado. Os 15 trechos entre aspas são traduções fiéis de frases existentes na fonte, sem condição suprimida. O texto passou de 5.853 para 6.070 palavras e de 46 para 47 parágrafos (um parágrafo dividido). Validadores, ao final: materia APROVADO (0 erro, 0 aviso), editorial APROVADO, figuras APROVADO (19 figuras), fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §31 (estrela de Teegarden). Estava: "Sem a correção, a rotação da estrela de Teegarden não aparecia nos dados do HPF, e com ela surge no valor esperado." Ficou: "Sem a correção, a rotação da estrela de Teegarden não aparecia na soma das linhas analisadas, e com ela surge no valor esperado." Motivo: a própria matéria (§30) e o artigo (p. 14) lembram que um estudo anterior com dados do HPF, pela linha do potássio, já tinha medido 99,6 ± 1,4 dias; o que não mostrava a rotação era o periodograma das larguras equivalentes somadas deste estudo (p. 14, Figura 10).
2. §34 (ciclo de Ross 128). Estava: "o sinal de 1.956 dias, cerca de 5,2 anos". Ficou: "o sinal de 1.956 dias, cerca de 5,4 anos". Motivo: 1.956 ÷ 365,25 = 5,36 anos; o "∼5.2 yr" está no artigo (p. 16), mas a conta não fecha (ver pendência 7).
3. §11 (redução dos dados). Estava: "O pacote hpfspec remove o blaze, por padrão com uma média da lâmpada Alpha Bright de setembro de 2018, subtrai o céu…". Ficou: "O pacote hpfspec remove o blaze, subtrai o céu, normaliza cada ordem e desconta o movimento da Terra. Nos espectros da extração ótima, o padrão foi dividir por uma média da lâmpada Alpha Bright de setembro de 2018; na fase seguinte, um espectro da lâmpada FCU de 2022 serviu de flat já na extração." Motivo: a média Alpha Bright de 2018 vale para os espectros de extração ótima; os de extração relativa ao flat usaram um espectro FCU de 2022 (p. 3).
4. §14 (linha do potássio). Estava: "A do potássio, com variação telúrica de alguns por cento, ficou porque já acompanhou bem a rotação estelar num estudo anterior do grupo com o HPF." Ficou: "A do potássio tem variação telúrica de alguns por cento, mas, lembram os autores, já acompanhou bem a rotação estelar num estudo anterior do grupo com o HPF." Motivo: o artigo apresenta o fato como exemplo da contaminação residual, não como motivo da escolha (p. 5); a relação de causa era da redação.
5. §43 (Lalande 21185). Estava: "a estrela da cena de abertura e a mais observada da amostra". Ficou: "a estrela da cena de abertura e a que somou mais exposições na amostra". Motivo: GJ 411 tem mais exposições (2.687), mas a estrela de Barnard tem mais noites (153 contra 95) (Tabela 1, p. 3).
6. §32 (Ross 128 b). Estava: "um planeta de massa próxima à da Terra". Ficou: "um planeta com massa mínima pouco acima da terrestre". Motivo: contexto externo; pela velocidade radial só se conhece a massa mínima, de cerca de 1,35 massa terrestre (Bonfils et al. 2018, citado pela fonte).
7. §40 (gráficos de canto). Estava: "a margem do período encolhe cerca de sete vezes, de uns 15 dias para 2". Ficou: "encolhe mais de sete vezes". Motivo: 15 ÷ 2 = 7,5 (Tabela 4, p. 19).
8. §36 (GJ 1093). Estava: "o eco anual dele, na faixa de 10%". Ficou: "o eco anual dele, perto do nível de 10% de falso alarme". Motivo: precisão; o texto diz "at just above the 10% FAP level" (p. 16), e na Figura 12 o pico fica logo abaixo da linha de 10%.
9. Legenda fig06 (Figure 6). Estava: "as quatro estrelas mais observadas: GJ 411, GJ 699, AD Leo e GJ 725 A". Ficou: "as quatro estrelas com muitas noites de pelo menos dez exposições". Motivo: GJ 1093 (87 noites), Ross 128 (64) e Teegarden (63) foram observadas em mais noites que AD Leo (51) e GJ 725 A (27); o critério do artigo é o das noites com pelo menos dez exposições (p. 8). Acrescentado também que o valor é a mediana dessas noites (legenda original, p. 12).
10. Legenda fig18 (Figure B2). Estava: "a estrela mais observada da amostra" e "tendências ainda mais longas, de milhares de dias". Ficou: "a estrela com mais exposições na amostra" e "picos perto de 310 dias e, nos dados corrigidos, de cerca de 1.500 dias". Motivo: mesmo caso do item 5; os sinais citados no texto são de ∼310 e 1.525 dias (p. 16).
11. Legenda fig05 (Figure 5). Estava: "deriva ao longo de cerca de uma hora". Ficou: "deriva ao longo de séries de 45 minutos a quase uma hora". Motivo: a série de 2020 dura cerca de 46 minutos e a de 2019, cerca de 57, pelas barras de cor (p. 11).
12. Legenda fig15 (Figure A1). Estava: "tempo de vida das regiões ativas" e "Para Teegarden, a correção transforma distribuições espalhadas em picos estreitos". Ficou: "escala de tempo ligada à vida das regiões ativas" e "…em picos estreitos, exceto a da escala de tempo, que segue mal definida". Motivo: o parâmetro η2 é uma escala de correlação que acompanha a vida das regiões ativas (p. 9), e o artigo registra que ele continua sem restrição em Teegarden (p. 14), o que a imagem confirma.
13. Legenda fig13 (Figure 13). Estava: "GJ 411, GJ 699 e a própria lâmpada de calibração repetem o mesmo padrão". Ficou: "…e a lâmpada de calibração FCU…". Motivo: a calibração padrão é a da lâmpada Alpha Bright; a razão comparada é a das lâmpadas FCU (p. 18 e legenda, p. 20).

### Suavização

14. §2. Estava: "e é com elas que os astrônomos separam o sinal de um planeta". Ficou: "e estão entre as ferramentas com que os astrônomos separam o sinal de um planeta". Motivo: o artigo cita larguras equivalentes ao lado de índices de atividade, forma da função de correlação cruzada e outros parâmetros (p. 1–2).
15. §15. Estava: "o contínuo some". Ficou: "o contínuo quase desaparece de vista". Motivo: a fonte diz que a densidade de linhas "obscures the continuum" (p. 2).
16. §40. Estava: "a correção transforma nuvens espalhadas em picos definidos". Ficou: "transforma várias distribuições espalhadas em picos definidos, embora o tempo de correlação continue mal determinado". Motivo: η2 segue sem restrição (p. 14; Figura A1, p. 25).
17. §44 (AD Leonis). Estava: "Nesse caso, as regiões ativas quase não entram e saem de vista, e a modulação das linhas fica fraca." Ficou: "Nesse caso, as regiões ativas pouco entram e saem de vista, o que, segundo os autores, pode enfraquecer a modulação das linhas." Motivo: o artigo usa "this may mean" (p. 16–18).
18. §46. Estava: "O próximo passo apontado pelos autores é ampliar o alcance". Ficou: "Os autores lembram que há espaço para ampliar o alcance". Motivo: a fonte só observa que uma correção telúrica confiável daria acesso a muito mais linhas (p. 4); não anuncia próximo passo.

### Completude

19. §9: a lâmpada Alpha Bright fica na bancada de calibração do HPF e chega por fibra (p. 2).
20. §11: só seguiram as noites com pelo menos duas exposições (p. 3).
21. §13: número de linhas usadas por estrela (GJ 699 e GJ 1093, 13; Ross 128, 12; GJ 411, 10), conferido na Tabela 2 (p. 7).
22. §14: na maioria das linhas nenhuma telúrica passa de 1% de profundidade; saíram também as linhas com contaminação visível ou sinal de um ano (p. 5).
23. §18: a retirada dos espectros com erupções fortes não teve efeito apreciável na precisão (p. 7–8).
24. §26: o critério de comparação com a reta vira um fator de Bayes, significativo quando o logaritmo passa de 5 (p. 9).
25. §31: valores de Teegarden na métrica do artigo, 6,3 contra o modelo sem correção e 0,8 com correção (p. 14; Tabela 4).
26. §34 (parágrafo novo, desmembrado do antigo parágrafo sobre Ross 128, que passaria de 160 palavras): o sinal de 1.655 dias é nítido na série corrigida; o estudo de 2019 o interpretou como possível ciclo de atividade; os dois valores diferem em quase um ano, e a duração dos ciclos magnéticos muda na escala de anos (p. 16).
27. §36: valores de GJ 1093 na métrica do artigo, 8,2 contra o modelo sem correção e 4,6 a favor do corrigido (p. 16; Tabela 4).
28. §44: picos ligados à Lua nos dados brutos de AD Leonis (p. 18).
29. Legenda fig06: o valor do eixo é a mediana das noites com dez exposições ou mais (legenda original, p. 12).

### Contexto externo acrescentado

Nenhum fato externo novo. A única mudança de contexto externo é a precisão sobre a massa mínima de Ross 128 b (item 6).

### Metadados

30. editorial.json: estimativa_palavras de 5853 para 6070, número do validador depois das correções. fonte.json não precisou de mudança (autores, afiliações, identificadores, 28 páginas e 19 figuras conferem com o PDF).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos pela redação; os marcados com "busca" foram confirmados nesta checagem por busca na web):

- Lalande 21185 a pouco mais de 8 anos-luz (cerca de 8,3), na Ursa Maior, com ao menos um planeta (os estudos de planetas, Díaz et al. 2019 e Hurt et al. 2022, constam da lista de referências da fonte).
- Mayor e Queloz anunciaram 51 Pegasi b em 1995, primeiro planeta em torno de uma estrela parecida com o Sol, e dividiram o Nobel de Física de 2019 (a outra metade foi para James Peebles).
- Efeito Doppler (azul na aproximação, vermelho no afastamento; a sirene).
- A Terra induz no Sol um vaivém de cerca de 9 cm/s.
- Anãs M: frações da massa solar; cerca de três em cada quatro estrelas da vizinhança solar; maior parte da luz no infravermelho próximo (pico de corpo negro perto de 0,9 micrômetro a 3.200 kelvin).
- CARMENES, no Observatório de Calar Alto, Espanha; SPIRou, espectropolarímetro do Telescópio Canadá-França-Havaí.
- Fáculas e manchas giram com a estrela; o ciclo solar dura cerca de 11 anos; o Sol gira em cerca de 25 dias no equador; a superfície solar tem cerca de 5.800 kelvin.
- HPF estabilizado termicamente (a referência citada pela fonte, Stefansson et al. 2016, trata da estabilização térmica); o Hobby-Eberly fica no Observatório McDonald, no oeste do Texas, com espelho principal em elevação fixa e rastreador móvel no topo, o que explica a pupila variável citada pela fonte.
- O olho humano não enxerga além de cerca de 700 a 750 nanômetros.
- Persistência nos detectores HxRG: carga presa em defeitos e liberada aos poucos.
- O tripleto do cálcio no infravermelho próximo é do cálcio ionizado (Ca II).
- Estrela de Barnard: cerca de 6 anos-luz, a estrela isolada mais próxima do Sol; Ribas et al. (2018, Nature) anunciaram uma superterra de 233 dias; Lubin et al. (2021, Astronomical Journal), com dados do HPF, atribuíram o sinal à atividade num eco anual da rotação de 145 dias (busca); González Hernández et al. (2024) anunciaram um planeta de massa mínima de 0,37 massa terrestre e órbita de 3,1533 dias (busca); Basant et al. (2025, aceito na ApJL), com o MAROON-X e o ESPRESSO, confirmaram esse planeta e mais três, de massas mínimas de 0,19 a 0,34 massa terrestre (resumo de arXiv:2503.08095, conferido na revisão final da edição).
- Estrela de Teegarden: cerca de 12,5 anos-luz; em 2019, o CARMENES achou dois planetas de massa mínima parecida com a da Terra, b logo fora da borda quente da zona habitável conservadora (mas dentro da otimista) e c dentro dela, os dois "close to or within the conservative HZ" na conclusão (Zechmeister et al. 2019, p. 9 e 10); Dreizler et al. (2024), referência 15 da Tabela 1 da fonte, descreve o sistema com "two planets in the habitable zone" e anuncia um terceiro planeta, d, de 26,13 dias (resumo de arXiv:2402.00923). Conferido na revisão final da edição.
- Ross 128: cerca de 11 anos-luz, em Virgem; Ross 128 b, de cerca de 9,9 dias, anunciado em 2017 por equipe liderada por Xavier Bonfils com o HARPS, do ESO, no Chile.
- GJ 725 A: par com outra anã vermelha, no Dragão, a cerca de 11,5 anos-luz. AD Leonis: famosa pelas erupções, a cerca de 16 anos-luz, em Leão.
- Bustos et al. (2019): possível ciclo de cerca de 5 anos em Ross 128, com dados de 2004 a 2018 (busca, resumo no arXiv).

Confiança média:

- "Mais ou menos a velocidade de uma tartaruga" para 9 cm/s: comparação aproximada (uma tartaruga terrestre anda a uns 0,2 a 0,5 km/h, isto é, de 6 a 14 cm/s).
- Zona habitável das anãs M "com órbitas de dias a poucas semanas" e planeta de massa terrestre ali "da ordem de um metro por segundo": vale para as anãs M intermediárias e tardias, alvo do HPF; numa M2 como Lalande 21185 a órbita na zona habitável chega a cerca de 7 semanas e o sinal cai para cerca de 0,3 m/s.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, não escritos no texto da fonte, e já apresentados como leitura da reportagem: largura equivalente da linha do potássio de 0,163 a 0,171 Å, cerca de 5% de aumento, e de 0,166 a 0,168 Å depois da correção (§1 e §19, Figura 5); "quase uma hora" da série de 2019 (cerca de 57 minutos na barra de cor); dispersão residual de 60% a 75% (§22, Figura 7); soma de cerca de 2,8 Å e degrau de cerca de 0,15 Å na primeira temporada da estrela de Barnard (§23, Figura 8); "cerca de seis anos" de dados (Figura 1b, cerca de 2.230 dias, de meados de 2018 a meados de 2024). Nas legendas: ondulação de até 0,7% (fig04), até 1,5% (fig05), "abaixo de 1,4" (fig06), 98,6 dias (fig15) e 98,5 dias (fig16).
2. Inconsistência da fonte sobre o nível da soma de larguras de GJ 699: na Figura 8 a série corrigida fica perto de 2,8 Å, mas na Figura 9, na Figura A1 e na Tabela 4 o nível médio dos dados corrigidos é 2,672 Å (provavelmente outro espectro de referência). A matéria usa a Figura 8.
3. Inconsistências da fonte já registradas no dossiê e não usadas na matéria: estudo anterior com a linha do potássio citado como Terrien et al. 2021 (p. 14) e Terrien et al. 2022 (p. 3 e 5); sinal oposto de log η4 de Teegarden entre a Tabela 4 (−0,4) e a Figura A1 (0,39); busca de períodos de 2 a 500 dias (p. 9) contra resultados e gráficos até cerca de 2.000 dias; rótulos da Figura 7 com notação trocada; cores da legenda da Figura 8 (verde e roxo) diferentes das da imagem (rosado e amarelo-esverdeado); "∼45 minutes" na legenda da Figura 5 contra 57 minutos na série de 2019; início da era de extração relativa ao flat em junho de 2022 (p. 3) contra "2023 e depois" (p. 18); referências de Ross 128 diferentes no texto e na Tabela 1; o resumo fala em ruído de fótons e o corpo usa a incerteza do programa de redução (a matéria explica isso em §21); os valores chamados de "BF" no artigo são, pela definição da p. 9, o logaritmo do fator de Bayes (a matéria fala em "métrica do artigo").
4. Conversão de 1.956 dias em "∼5.2 yr" no artigo (p. 16): a conta dá 5,36 anos; a matéria usa 5,4. Se o editor preferir não divergir do texto da fonte, pode trocar por "pouco mais de cinco anos".
5. GJ 1093: a frase de síntese do artigo prefere o candidato de 101,9 ± 5,0 dias de Kaminski et al. 2025, enquanto as medidas do próprio artigo são 98 e 99 dias; a matéria registra as duas coisas (§36).
6. Estágio de publicação: preprint enviado a revistas da Sociedade Astronômica Americana, sem revisão por pares; números e figuras podem mudar na versão aceita. A página do arXiv dá o DOI como de registro pendente, e o cabeçalho do PDF ("Draft version December 14, 2026") é posterior à data de envio da versão 1 (10 de dezembro de 2026).
7. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv, sem Creative Commons; as 19 figuras entram como reprodução para fins jornalísticos, com crédito, conforme a ficha da edição. Decisão de uso é do editor.
8. Inferências da redação: "observations" da Tabela 1 tratadas como noites (coerente com a Figura 1b, que marca dias); a soma de 540 é contada estrela a estrela e repete noites em que mais de uma estrela foi observada (cerca de 460 dias distintos na Figura 1b, pela leitura da revisão final), por isso a postagem diz "contadas estrela a estrela"; "tempo garantido à equipe do instrumento" para o programa GTO; "como se o instrumento precisasse de alguns minutos para se acomodar" (§20) é comparação da reportagem; analogias da maré, das duas fotos, da roda de carroça, do balde de chuva e da régua de 2 cm são da redação.
9. Contexto confirmado só por resumo de busca: detalhes de Lubin et al. 2021, valores de González Hernández et al. 2024, a confirmação dos quatro planetas da estrela de Barnard por Basant et al. 2025, o sistema de Teegarden em Dreizler et al. 2024 e o ciclo de cerca de 5 anos de Bustos et al. 2019 (só o resumo no arXiv; o texto completo não foi consultado). Zechmeister et al. 2019 foi lido na íntegra na revisão final.
10. Endereços: nenhum endereço foi recusado nesta checagem; o artigo de Bustos et al. 2019 não foi lido na íntegra.
11. Versão conferida: arXiv:2612.17626v1. Se sair uma versão 2 antes da publicação, os números de §3, §19, §21 a §23 e §28 a §44 devem ser reconferidos.
12. (Rodadas finais) Linha da revista na postagem: ficou "O estudo foi enviado a uma revista da Sociedade Astronômica Americana e está disponível no arXiv, ainda sem revisão por pares." A ficha da edição propõe "O trabalho foi enviado…"; a postagem usa "O estudo", forma do modelo da postagem e exigida pelo validador. O conteúdo é o mesmo; se o editor preferir a redação da ficha, a troca é de uma palavra.
13. (Rodadas finais) Contexto externo acrescentado pela revisão de texto, depois da checagem, e conferido na auditoria só pela redação, sem busca: a sigla GJ remete ao catálogo de estrelas próximas de Wilhelm Gliese e Hartmut Jahreiß (matéria e postagem); superterra como "planeta mais massivo que o nosso e bem menor que Netuno" (estrela de Barnard). Comparação da postagem que é da redação: "ritmo de caminhada lenta" para 1 m/s (3,6 km/h).

## 5. Contas refeitas

- Noites: 95 + 153 + 27 + 87 + 64 + 51 + 63 = 540. Exposições: 2.687 + 1.456 + 328 + 177 + 229 + 451 + 130 = 5.458 (Tabela 1).
- Coautores: 12 autores − 2 citados nominalmente = 10.
- Precisão Doppler: 1 m/s ÷ 299.792.458 m/s = 3,3 × 10⁻⁹, "algumas partes por bilhão".
- Resolução: 10.000 Å ÷ 55.000 = 0,18 Å perto de 1 micrômetro.
- Abertura: (0,1709 − 0,1632) ÷ 0,1632 = 4,7%, "cerca de 5%".
- Analogia da régua: 0,008 ÷ 0,167 = 4,8%; 4,8% de 20 mm = 0,96 mm, "quase um milímetro"; 0,002 ÷ 0,167 = 1,2%; 1,2% de 20 mm = 0,24 mm, "uns dois décimos de milímetro".
- Ruído de fótons: √10.000 = 100; 100 ÷ 10.000 = 1%.
- Figura 7: 1 − 0,75 = 25% e 1 − 0,60 = 40% de redução da dispersão.
- Ecos anuais de 145 dias: 1 ÷ (1/145 + 1/365) = 103,8 dias; 1 ÷ (1/145 − 1/365) = 240,6 dias.
- Rotação de Barnard e do Sol: 145 ÷ 25 = 5,8 (5,9 com 24,5 dias), "quase seis vezes".
- Eco anual de 112,83 dias: 1 ÷ (1/112,83 − 1/365) = 163,3 dias.
- Eco anual de 101,9 dias (GJ 1093): 1 ÷ (1/101,9 + 1/365) = 79,7 dias, posição da linha lilás da Figura 12.
- Ciclos de Ross 128: 1.655 ÷ 365,25 = 4,53 anos; 1.956 ÷ 365,25 = 5,36 anos; 1.956 − 1.655 = 301 dias, "quase um ano".
- Fator de Bayes, ln(BF) ≈ ΔBIC ÷ 2: Teegarden 12,6 ÷ 2 = 6,3 e 1,6 ÷ 2 = 0,8; GJ 1093 16,4 ÷ 2 = 8,2 e −9,3 ÷ 2 = −4,65.
- Margem do período de Teegarden: cerca de 15 (+16/−14) ÷ 2 = 7,5, "mais de sete vezes".
- Ruído extra: Ross 128, 0,0060 ÷ 0,0016 = 3,75, "quase quatro vezes"; Teegarden, 0,008 ÷ 0,004 = 2, "à metade".
- GJ 1093: 101,9 ± 5,0 cobre de 96,9 a 106,9 dias, intervalo que contém 98 e 99.
- Rotações medidas de 98 a 152 dias ÷ 30,4 = 3,2 a 5,0 meses, "de três a cinco meses".
- Tartaruga: 0,3 km/h = 300 m ÷ 3.600 s = 8,3 cm/s, comparável a 9 cm/s.
- Figura 1b: de JD 2459500 − 1.270 a JD 2459500 + 960, cerca de 2.230 dias, 6,1 anos.
- Figura 4: razão alisada entre 0,9933 e 1,0068, até 0,7% para cada lado. Figura 5: 0,9855 a 1,0085 (2019) e 0,991 a 1,011 (2020), até cerca de 1,5%.

## 6. Figuras

As 19 imagens foram abertas e comparadas com a legenda original e com o texto. Créditos conferem com a ficha: "Crédito: Arendtsz et al. (2026), arXiv:2612.17626 (preprint) · reprodução para fins jornalísticos". Nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Figure 1, p. 4): legenda correta (barras de noites e espectros; dias de observação por estrela). Marcador depois de §10, sobre o conjunto de dados. Mantido.
- fig02 (Figure 2, p. 5): correta (17 painéis, 18 linhas, janela de 1 Å, as duas linhas de 8.677 Å no mesmo quadro). Marcador depois de §13, sobre as linhas. Mantido.
- fig03 (Figure 3, p. 6): correta (critério de dez vezes, faixa rejeitada). Marcador depois de §14, sobre as telúricas. Mantido.
- fig04 (Figure 4, p. 8): correta (ondulação de até 0,7%, conferida no eixo). Marcador depois de §17, que anuncia o exemplo. Mantido.
- fig05 (Figure 5, p. 11): corrigida a duração das séries (item 11). Marcador depois de §19, sobre a linha do potássio. Mantido.
- fig06 (Figure 6, p. 12): corrigida a descrição das quatro estrelas e acrescentada a mediana (itens 9 e 29). Valores conferidos no gráfico (máximo de cerca de 3,15 antes e cerca de 1,38 depois). Marcador depois de §21. Mantido.
- fig07 (Figure 7, p. 12): correta. Marcador depois de §22, que descreve os eixos. Mantido.
- fig08 (Figure 8, p. 13): correta; descreve as cores reais da imagem, não as da legenda original. Marcador depois de §24, que fecha o trecho sobre Barnard e Ross 128 no longo prazo. Mantido.
- fig09 (Figure 9, p. 15): correta (pico de 145 dias passa de cerca de 0,26 para 0,47 de potência). Marcador depois de §29. Mantido.
- fig10 (Figure 10, p. 15): correta (pico de 98 dias entre os níveis de 1% e 0,1%). Marcador depois de §31. Mantido.
- fig11 (Figure 11, p. 17): correta. Marcador depois de §34, que fecha a discussão de Ross 128 (o parágrafo antigo foi dividido antes do marcador). Mantido.
- fig12 (Figure 12, p. 17): correta. Marcador depois de §36. Mantido.
- fig13 (Figure 13, p. 20): esclarecida a lâmpada FCU (item 13). Marcador depois de §38. Mantido.
- fig14 (Figure 14, p. 21): correta (GJ 411 em 7 de novembro de 2022; Barnard em 28 de agosto de 2020). Marcador depois de §39, que termina nos mapas de uma hora. Mantido.
- fig15 (Figure A1, p. 25): corrigida a descrição de η2 (item 12). Marcador depois de §40. Mantido.
- fig16 (Figure A2, p. 26): correta (GJ 1093 de 95,27 para 98,54 dias; Ross 128 de 128,73 para 129,69). Marcador depois de §41. Mantido.
- fig17 (Figure B1, p. 27): correta. Marcador depois de §42, sobre GJ 725 A. Mantido.
- fig18 (Figure B2, p. 27): corrigidas a descrição da estrela e a dos sinais longos (item 10). Marcador depois de §43. Mantido.
- fig19 (Figure B3, p. 28): correta. Marcador depois de §44, sobre AD Leonis. Mantido.

## 7. Rodadas finais

Auditoria de fechamento feita em 16 de dezembro de 2026, com a mesma versão do preprint ao lado (arXiv:2612.17626v1).

**Numeração.** Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.070 palavras, 47 parágrafos). A revisão de texto dividiu em dois o antigo §11, sobre a redução dos dados. Na versão final, os §1 a §10 mantêm o número, o antigo §11 virou §11 e §12, e do antigo §12 em diante cada parágrafo tem número uma unidade maior: o §31 da checagem (Teegarden) é hoje o §32, o §34 (ciclo de Ross 128) é o §35, o §43 (Lalande 21185) é o §44. Nesta seção, os números são os da versão final.

**O que a revisão de texto mudou.** A revisão de estilo, posterior à checagem, mexeu em quase todos os parágrafos: dividiu frases longas, variou as atribuições ("registra o artigo", "lembra o artigo", "resumem os pesquisadores"), acrescentou meias frases de explicação (ruído de fótons, largura equivalente, redução dos dados, razão sinal-ruído, desvio-padrão, senoide, cromosfera, superterra, massa mínima, espectropolarímetro, período sideral da Lua, gráficos de canto, pupila do telescópio, kelvin, *echelle*) e passou a frase sobre a correção telúrica para o fim do §47. O texto foi de 6.070 para 6.359 palavras e de 47 para 48 parágrafos.

**Conferência dessas frases contra a fonte.** Comparei, parágrafo por parágrafo, a cópia anterior à revisão com a versão final e conferi no PDF cada trecho alterado que tem número, unidade, nome, data, citação, relação de causa ou grau de certeza. Números, datas, nomes e os 15 trechos entre aspas seguem iguais aos conferidos. As conversões novas fecham: 12.435,67 Å = 1,24 milésimo de milímetro; Barnard a quase 6 anos-luz e AD Leonis a pouco mais de 16; vaivém do Sol causado pela Terra de quase 9 cm/s (8,9 cm/s). "Pouco abaixo do limiar de 5", para o 4,6 de GJ 1093 (§37), é exato (a fonte diz "at about the significant level", p. 16); "não há pico algum na altura de 119 dias" traduz "No power is observed near the 119 d signal" (p. 16); "mesmo com a razão sinal-ruído rebaixada a algo como 100" e "em torno de 25" conferem com o teste de ruído injetado (p. 13). Contexto externo novo da revisão, conferido pela redação sem busca: a sigla GJ (catálogo de Gliese e Jahreiß), a NASA como agência espacial americana, superterra, mês sideral de 27,3 dias, cromosfera e *échelle* como "escada" em francês (ver pendência 13). Duas frases tinham mudado de sentido e foram corrigidas:

1. §31 (Teegarden). Estava: "um pico forte e isolado em 98 dias, com menos de 1% de chance de ser mero produto do ruído". Ficou: "um pico forte e isolado em 98 dias, com chance de falso alarme abaixo de 1%". Motivo: a probabilidade de falso alarme é a chance de o ruído sozinho produzir um pico assim, não a chance de o pico ser ruído; a fonte diz "signal with less than 1% FAP at 98 d" (p. 14), e a matéria já define o termo no §26.
2. §21 (relaxação). Estava: "O efeito é bem documentado nos detectores infravermelhos da família HxRG." Ficou: "O efeito é conhecido por afetar os detectores infravermelhos da família HxRG." Motivo: grau de certeza; a fonte diz "known to afflict HxRG arrays", com uma única referência (p. 10).

Ajuste de forma, sem mudança de palavra: as aspas duplas retas da matéria viraram curvas, e as simples de ‘contínuo’, dentro da citação do §46, viraram curvas.

**Auditoria da postagem curta e do kit.** Conferi cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, briefing) contra a matéria e o PDF. As duas citações da postagem são traduções fiéis do resumo, com aspas curvas e atribuídas como "escreveram os autores no artigo"; o "Saiba mais" leva ao DOI de fonte.json; a palavra-chave "anãs vermelhas" e as quatro secundárias aparecem no texto; o briefing aponta as posições reais de [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] (antes dos parágrafos 1, 8 e 12); o estágio de publicação está certo em todos os campos. Correções:

3. Postagem, parágrafo da estrela de Teegarden. Estava: "surge um pico em 98 dias, com menos de 1% de chance de ser obra do ruído". Ficou: "surge em 98 dias um pico que o ruído sozinho produziria em menos de 1% dos casos". Motivo: o mesmo do item 1.
4. Postagem, parágrafo da velocidade radial. Estava: "balanços de cerca de um metro por segundo". Ficou: "balanços da ordem de um metro por segundo". Motivo: é ordem de grandeza (seção 3, confiança média; vale para as anãs M intermediárias e tardias).
5. kit.json, seo.linha_fina. Estava: "Preprint ainda sem revisão por pares atribui…". Ficou: "Estudo ainda sem revisão por pares atribui…". Motivo: termo técnico sem explicação.
6. kit.json, seo.meta_descricao. Estava: "Anãs vermelhas: preprint corrige derivas de 1% a 2% na força das linhas do espectrógrafo HPF e mede o giro lento de quatro estrelas vizinhas." Ficou: "Anãs vermelhas: estudo ainda sem revisão por pares corrige derivas de 1% a 2% do espectrógrafo HPF e mede o giro de quatro estrelas vizinhas." (141 caracteres). Motivo: termo sem explicação; o estágio fica explícito.
7. kit.json, seo.alternativos[0]. Estava: "Espectrógrafo HPF oscilava de 1% a 2% na força das linhas de anãs vermelhas". Ficou: "Espectrógrafo HPF oscila 1% a 2% nas linhas de anãs vermelhas, diz estudo". Motivo: atribuição; a fonte encontra "indícios" da variação e "argumenta" que ela é instrumental (p. 1).
8. kit.json, meta_texto.paragrafos[1]. Estava: "3,2 vezes o ruído de fótons". Ficou: "3,2 vezes o ruído inevitável da luz". Motivo: termo sem explicação.
9. kit.json, meta_texto.paragrafos[2]. Estava: "a primeira medida espectroscópica de Ross 128". Ficou: "a primeira medida do giro de Ross 128 tirada do espectro, não do brilho". Motivo: termo sem explicação.

Mantidos depois da conferência: o lide da postagem ("por conta própria… segundo um novo estudo", com os "indícios" no oitavo parágrafo), o fecho com "pode", a linha da revista com "O estudo" (pendência 12) e os demais campos do kit e de editorial.json.

**Metadados.** 10. editorial.json, estimativa_palavras: de 6359 para 6356, número do validador depois dos itens 1 e 2. As contagens do kit (812 palavras, 17 parágrafos) não mudaram, porque as correções 3 e 4 mantêm o número de palavras. tags_blog e tags_maiusculas são idênticas, com 30 itens em maiúsculas; fonte.json traz veiculo_curto e licenca_curta publicáveis; as 19 figuras têm o crédito da ficha (autor, ano, arXiv, preprint, reprodução para fins jornalísticos); nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina nem anotação de trabalho.

**Alterado por último sem nova conferência:** nada. As correções desta rodada foram feitas com o PDF ao lado; depois delas só rodaram os validadores e a conferência de fechamento da edição.

Estado final: reportagem com 6.356 palavras, 48 parágrafos e 19 figuras; corpo da postagem com 812 palavras em 17 parágrafos, 840 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, matéria, editorial, kit e postagem APROVADOS, sem erros nem avisos.

Revisão final da edição (conferência entre as matérias): (1) post-blog.md, parágrafo 5: "Eles reuniram uns seis anos de dados de sete anãs vermelhas, 5.458 exposições em 540 noites, quase um ano e meio de noites seguidas" → "Pelas contas da reportagem, as sete anãs vermelhas do estudo somam, em uns seis anos, 5.458 exposições e 540 noites, contadas estrela a estrela" (24 palavras nos dois casos). Motivo: os 540 são a soma, feita pela redação, das noites de cada estrela na Tabela 1 (p. 3), e a Figura 1b (p. 4) mostra estrelas observadas nas mesmas temporadas; extraídos os pontos do gráfico, são cerca de 460 dias distintos num intervalo de 6,0 anos, de modo que a soma repete noites e a conversão em noites seguidas saiu; a conta e a leitura do gráfico passaram à terceira pessoa, como no §9 da reportagem. (2) post-blog.md, parágrafo 11 (o do potássio): "parecia crescer uns 5% em menos de uma hora, como errar em quase um milímetro a medida de um objeto de dois centímetros. Corrigida, passou a oscilar uns dois décimos de milímetro nessa régua" → "parecia crescer uns 5% em menos de uma hora, pela leitura da reportagem no gráfico do artigo. Seria errar quase um milímetro numa régua de dois centímetros e, corrigida, uns dois décimos de milímetro" (46 palavras no parágrafo, como antes). Motivo: os 5% e a faixa corrigida são leitura da Figura 5 (p. 11), que o texto do artigo não traz (só "above the 1% level", p. 10), e a regra manda pôr leitura de gráfico em terceira pessoa, como já faz a reportagem; dois achados de lentes diferentes apontavam o mesmo trecho, e ficou a redação que diz de que gráfico se trata. (3) materia.md, §32 (estrela de Teegarden): "achou em torno dela planetas de massa parecida com a da Terra, um deles na zona habitável" → "achou em torno dela dois planetas de massa parecida com a da Terra, ambos na zona habitável ou perto dela" (140 → 143 palavras); post-blog.md, parágrafo da estrela de Teegarden: "um deles na zona habitável" → "dois deles na zona habitável ou perto dela" (49 → 52 palavras). Motivo: coerência com a matéria 03 de 11/12, que põe b e c na zona habitável; Zechmeister et al. 2019 (p. 9 e 10) põe b logo fora da borda quente da zona conservadora, mas dentro da otimista, e c dentro dela, e conclui que os dois estão "close to or within the conservative HZ"; Dreizler et al. 2024 (referência 15 da Tabela 1 da fonte) fala em "two planets in the habitable zone" e anuncia o terceiro planeta, d, de 26,13 dias, daí "dois deles" no presente da postagem; das duas redações propostas, ficou a que segue a conclusão de 2019, verdadeira nas duas definições da zona, e a mesma nos dois textos. (4) materia.md, §31 (estrela de Barnard): a história dos planetas parava em 2024; entrou "Em 2025, a equipe de Ritvik Basant confirmou esse planeta e mais três, todos com menos massa que a Terra", conferido no resumo de Basant et al. 2025 (arXiv:2503.08095, aceito na ApJL: o MAROON-X confirma b, de 3,154 dias, e os candidatos c e d, e com o ESPRESSO confirma e; massas mínimas de 0,19 a 0,34 massa terrestre), em acordo com a matéria 04 de 7/12 (quatro planetas). Para não repetir a expressão em frases seguidas e não passar das 165 palavras do aviso do validador, a frase de 2024 ficou "anunciaram ali um planeta com órbita de pouco mais de três dias" (saiu "com menos massa que a Terra e"); o parágrafo foi de 151 para 165 palavras. (5) figuras.json, fig04: "de até 0,7%" → "de até cerca de 0,7%", porque o valor é leitura do eixo da Figura 4 (p. 8; razão alisada de cerca de 0,993 a 1,007), como já fazem fig05 e fig13. (6) figuras.json, fig07: "Roxo indica os dados processados até meados de 2022 e azul, os processados com o método adotado depois" → "Roxo indica os espectros obtidos até meados de 2022 e azul, os obtidos depois, extraídos por outro método", porque o corte é a data do espectro ("All spectra taken prior to ∼June 2022 utilize optimal extraction", p. 3; "optimal (purple) and flat-relative optimal (blue) eras", legenda da Figure 7, p. 12). (7) figuras.json, fig14 e fig18: frases de 60 e 53 palavras divididas, sem mudança de conteúdo ("em 28 de agosto de 2020: ordens do espectro na vertical" → "em 28 de agosto de 2020. Ordens do espectro ficam na vertical"; "ciclo magnético, além de picos perto de 310 dias" → "ciclo magnético. Há ainda picos perto de 310 dias"); o arquivo ganhou a quebra de linha no fim. (8) kit.json, meta_texto.paragrafos[2]: "O vídeo também mostra os giros [...], medidos com os dados corrigidos, incluindo" → "O vídeo mostra os giros [...], incluindo" (46 → 40 palavras, na convenção de 20 a 40 de formatos.md); a ligação com a correção segue no segundo parágrafo e na chamada. (9) Seção 3 (estrelas de Barnard e de Teegarden), pendências 8, 9 e 13 e as linhas das duas estrelas no dossie.md atualizadas com esses dados. Contagens: editorial.json, estimativa_palavras de 6356 para 6373; kit.json, seo.contagem_palavras de 812 para 815 (contagem_paragrafos segue 17); postagem de 840 para 843 palavras contando tudo. Achados confirmados não aplicados: nenhum.

Estado final: reportagem com 6.373 palavras, 48 parágrafos e 19 figuras; corpo da postagem com 815 palavras em 17 parágrafos, 843 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, matéria, editorial, kit e postagem APROVADOS, sem erros nem avisos.

Revisão final da edição (coordenação): kit.json, cena 2 do briefing, a frase única de 54 palavras virou duas (14 e 40 palavras), sem mudar o conteúdo, para respeitar o teto de 50 palavras por frase.

Estado final: reportagem com 6.373 palavras, 48 parágrafos e 19 figuras; corpo da postagem com 815 palavras em 17 parágrafos, 843 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, matéria, editorial, kit e postagem APROVADOS, sem erros nem avisos.
