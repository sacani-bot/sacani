# VERIFICAÇÃO — matéria 02 (relógios atômicos em satélites e ondas gravitacionais) · edição Universe Today de 29 de dezembro de 2026

Checagem feita em 29 de dezembro de 2026 contra o artigo de Ganapathy e colegas na versão do arXiv (2606.01516v2, 21 páginas), o comunicado da UC Berkeley de 9 de dezembro de 2026, o post do Universe Today e as páginas de contexto citadas abaixo. "p. N" é a página do PDF do arXiv; "UCB" é o comunicado. Os parágrafos são contados sem os marcadores de figura.

## 1. Quanto foi conferido

- `materia.md`: cerca de 210 afirmações (números, nomes, datas, atribuições, citações, relações de causa).
- `figuras.json`: 27 legendas e créditos, cerca de 95 afirmações. `editorial.json` e `fonte.json`: cerca de 30.
- Saldo: 3 imprecisões de conteúdo corrigidas na matéria e 1 na legenda de uma figura; 3 suavizações ou atribuições; 5 acréscimos de dados; 1 metadado completado e 2 ajustes menores de legenda. Nenhuma citação entre aspas precisou de correção.
- Validadores: matéria (5.196 palavras, 46 parágrafos, 27 figuras), editorial e figuras APROVADOS, sem erros nem avisos.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo da comparação de sensibilidade com a LISA. Estava: "com o melhor desempenho em torno de 2 × 10⁻²⁰ por raiz de hertz". Ficou: entre cerca de 2 × 10⁻²⁰, com medições de até 160 segundos, e 2,4 × 10⁻²⁰, com os 100 segundos usados no resto do estudo. Motivo: o valor citado era só o da curva mais favorável, que não é a adotada nas simulações (p. 9 e 10; leitura do gráfico).
2. Parágrafo do erro que cresce com o tempo. Estava: o desvio "alcança o erro estatístico em cerca de 19 horas", sem distinção. Ficou: o número corresponde à fase; na amplitude, pela leitura do gráfico, o cruzamento ocorre perto de 40 horas. Motivo: o artigo dá um único número (p. 11), mas o gráfico da mesma página mostra dois cruzamentos distintos.
3. Parágrafo do segundo teste de localização. Estava: deslocamento "que os pesquisadores atribuem, como causa provável, ao viés". Ficou: "para o qual, segundo os pesquisadores, o viés da mudança de frequência provavelmente contribui". Motivo: a fonte diz "likely contributes", ou seja, uma parte, e não a causa (p. 15).
4. Legenda da fig11. Estava: o erro sistemático "acaba por superar o erro estatístico". Ficou: "primeiro na fase e bem mais tarde na amplitude". Motivo: o mesmo do item 2 (p. 11).

### Suavização

5. Parágrafo histórico. Estava: "propuseram a versão com relógios em satélites em 2016". Ficou: "propuseram uma versão". Motivo: o artigo cita também uma proposta de 2015, de Vutha, na mesma linha (p. 1, ref. 24).
6. Parágrafo dos usos futuros. Estava: "cita como plataforma extremamente promissora os relógios nucleares". Ficou: "diz que podem se revelar uma plataforma extremamente promissora". Motivo: "could prove to be" (p. 16).
7. Parágrafo do número de átomos. Estava: "O laboratório de Kolkowitz captura hoje". Ficou: "Segundo a universidade, o laboratório de Kolkowitz captura hoje". Motivo: o dado é do comunicado, não do artigo (UCB).

### Completude

8. Mesmo parágrafo: acrescentado que as variações do desvio por colisões podem ser contidas com luz bem estabilizada (p. 6).
9. Parágrafo da potência recebida: acrescentada a vantagem do sentido único, que dispensa a conta do tremor no caminho de volta e pode afrouxar parte das exigências (p. 7, "potentially relaxing").
10. Parágrafo do campo magnético: acrescentado o campo de fundo de 1 gauss, condição do limite de 10 picoteslas (p. 8).
11. Parágrafo do número de relógios: acrescentada a queda da incerteza na amplitude, de cerca de 1,8% com quatro relógios para 1% com dez (p. 11, leitura do gráfico).
12. Parágrafo dos resultados de 27 horas: acrescentados a inclinação e o ângulo de polarização da fonte simulada, 60 graus cada um (p. 11, Tabela II).

### Contexto externo acrescentado

Nenhum.

### Metadados

13. `fonte.json`: volume 114, número 12, artigo 122002, segundo o registro do DOI no Crossref; antes o campo estava vazio. A citação completa recebeu os mesmos dados.
14. `editorial.json`: estimativa de palavras de 5.064 para 5.196.
15. Legenda da fig12: "em cada satélite" passou a "em cada detector", termo da fonte (p. 11 e 13). Legenda da fig27: "empresa parceira" deu lugar ao nome da empresa, que consta da legenda da NASA.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, com página consultada:
- LISA: adoção em 25 de janeiro de 2024, lançamento por volta de 2035, três naves a 2,5 milhões de quilômetros umas das outras, em órbita do Sol, a 50 milhões de quilômetros da Terra (ficha da ESA; a NASA confirma o triângulo e a órbita solar). O comunicado fala em órbita da Terra, o que está errado e não foi usado.
- LISA Pathfinder: do fim de 2015 a meados de 2017 (ficha da ESA).
- GW190521: remanescente de 142 (+28/−16) massas solares; GW231123: total de 190 a 265 massas solares (resumos em arXiv:2009.01075 e arXiv:2507.08219).
- Proposta de 2016 com relógios em satélites (resumo em arXiv:1606.01859 e referência 22 do artigo).
- Relógio de estrôncio do JILA: descrição, data e domínio público (página do arquivo no Wikimedia Commons).

Confiança alta, por conhecimento consolidado, sem consulta nesta etapa:
- primeira detecção em setembro de 2015 e braços de quatro quilômetros do LIGO; fusão de estrelas de nêutrons de agosto de 2017, com participação do Virgo;
- luz de 698 nanômetros do relógio de estrôncio (429 trilhões de oscilações por segundo) e 813 nanômetros no infravermelho;
- posição do cinturão principal de asteroides (cerca de 2 a 3,3 unidades astronômicas) e de Júpiter (5,2);
- frequência de fusão mais baixa para pares mais pesados; massas intermediárias como possível degrau dos supermassivos, apresentada como hipótese.

Confiança média: nenhum item.

## 4. Pendências para o editor humano

1. O texto final da Physical Review D não foi lido. Os números são da versão 2 do arXiv; o artigo foi recebido em 1º de junho, aceito em 16 de outubro e publicado em 9 de dezembro de 2026, segundo o registro do DOI.
2. Valores lidos em gráficos, aproximados: cruzamento com a LISA entre 0,03 e 0,05 hertz; melhor sensibilidade de 2 a 2,4 × 10⁻²⁰; cruzamento da amplitude perto de 40 horas; incerteza na amplitude de 1,8% para 1%; subida até 10,3 mili-hertz em trinta horas.
3. Inconsistência da fonte: o texto (p. 12) dá incerteza de fase de cerca de 18 milésimos de radiano em 14 horas; os gráficos (p. 11) indicam cerca de 13 com cinco relógios. A matéria só usa a razão declarada pelos autores ("um quarto"). Com 13, seria perto de um terço.
4. Inconsistência da fonte: a banda do ruído do laser é de 70 quilo-hertz na fig07 e na tabela, e de 84 quilo-hertz na fig20. As legendas mantêm o valor de cada figura.
5. "Custo modesto" é a avaliação dos autores; a perda de 40% a 76% é conta da reportagem a partir da tabela (p. 13).
6. O comunicado diz que nenhum buraco negro de até mil a duas mil massas solares foi observado. A frase foi mantida com atribuição, ao lado dos dois eventos de massa menor.
7. Inferências da redação: dimensões do par na abertura, utilidade do alerta sobretudo para estrelas de nêutrons (com base no comunicado) e o sequenciamento de muitos pulsos como ponta solta nas frequências altas.
8. Direitos: as figuras do artigo têm licença CC BY-NC-SA 4.0 (uso não comercial, mesma licença para derivados). As quatro imagens da UC Berkeley são de direitos reservados e pedem decisão do editor.
9. Endereços não conferidos: o DOI redireciona para o site da APS, que não abre neste ambiente de trabalho.

## 5. Contas refeitas

- Massas iguais: 1.000 × 2^(1/5) = 1.149 massas solares cada, total de 2.297.
- Diâmetro de cada buraco negro sem rotação: 4GM/c² = 6.790 km; dividido por 12.742 km, 0,53 do diâmetro da Terra.
- Órbita: onda a 0,01 Hz, órbita a 0,005 Hz, volta de 200 s. Separação = (GM/ω²)^(1/3) = 676 mil km; dividida por 384,4 mil km, 1,76 vez a distância Terra-Lua.
- Tempo até a fusão: 16,1 dias a 10 mHz; 0,83 hora a 100 mHz. O artigo dá 16 dias e 0,8 hora; 0,8 × 60 = 48 minutos.
- Massa de chirp de 10 mil sóis a 10 mHz: 0,35 dia, ou 8,3 horas ("poucas horas").
- 43 Mpc × 3,26 = 140 milhões de anos-luz.
- 10 milhões de km ÷ 384,4 mil = 26 distâncias Terra-Lua; ÷ 300 mil km/s = 33 s.
- c/L: 0,03 Hz (10 milhões de km), 0,1 Hz (3 milhões), 0,3 Hz (1 milhão).
- 13,8 bilhões de anos = 4,4 × 10¹⁷ s; × 10⁻¹⁹ = 0,04 s.
- 10⁻²⁰ é uma parte em cem quintilhões; 10⁻²¹, uma em um sextilhão.
- 9,8 ÷ 2 × 10⁻¹⁵ = 4,9 × 10¹⁵ (quatrilhões; comparação só de ordem de grandeza, porque o ruído é por raiz de hertz).
- 1/√10⁷ = 0,032%. Dez milhões contra dezenas de milhares: cem a mil vezes.
- 200 nW ÷ 100 pW = 2 mil.
- 77 K − 273,15 = −196 °C. Variação de 0,09 mK para 10⁻²², compatível com 0,1 mK.
- Campo da Terra, 25 a 65 microteslas ÷ 0,1 picotesla = 250 a 650 milhões.
- Hidrogênio, 106 pm ÷ 0,5 pm = 212.
- 1,3 × 10⁻²⁰ × 10¹⁰ m = 1,3 × 10⁻¹⁰ m, escala de um átomo.
- 4 milésimos de radiano = 0,23 grau; 4 ÷ 18 = 0,22 ("perto de um quarto").
- Frequência após 30 horas: 10,31 mHz.
- Tabela da busca: tempos refeitos de 5,4, 3,8 e 3,0 horas a 10 mHz e de 1,5, 1,1 e 0,8 hora a 20 mHz, próximos dos publicados (5,0, 3,5 e 2,8; 1,4, 1,0 e 0,8), que foram mantidos.
- Perda na busca: 1 − 0,60 = 40%; 1 − 0,24 = 76%.
- Órbita a 4 UA: 4^(3/2) = 8 anos; em 27 horas, 0,14 grau.
- Distâncias para desvios de 0,1 e 0,01: cerca de 460 e 43 Mpc, razão de 10,7.

## 6. Figuras

- As 27 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Eixos, cores, unidades e valores conferem. Houve correção em fig11, fig12 e fig27; as demais não mudaram.
- Nenhuma legenda cita figura pelo número do artigo. Todas trazem crédito com autoria, ano e licença ou condição de uso.
- Marcadores: todos estão junto do parágrafo que trata do assunto; nenhum foi movido. fig21 fica após a apresentação do estudo e antes da proposta; fig26, na LISA; fig01, no princípio do detector; fig25, no relógio de rede; fig22, na fala de Kolkowitz; fig08, na massa em queda livre; fig02, nas sequências de pulsos; fig10, nos relógios escalonados; fig03, na geometria; fig04 e fig05, na resposta direcional; fig06, na distância entre satélites; fig07, fig19 e fig20, no ruído do laser; fig27, na potência do laser; fig09, na sensibilidade; fig11 e fig12, na incerteza; fig13 e fig14, na mudança de frequência; fig15, na rede; fig16, fig17 e fig18, na localização; fig23, na configuração de estudo; fig24, nas dificuldades do laboratório.
- fig15 e fig23 mostram o mesmo esquema; a segunda é identificada como versão colorida. fig26 e fig27 são de equipamentos da LISA, e as legendas dizem isso.


## 7. Rodadas finais

- Os números de parágrafo e as contagens citados nas seções anteriores são os da versão conferida na checagem de fatos (5.196 palavras, 46 parágrafos).
- Revisão de texto: desfez repetições ("cerca de", "os autores"), dividiu dois parágrafos longos, explicou siglas e unidades (LIGO, BBO, mili-hertz, nanowatt, nanômetro, picômetro, enlace, matéria escura) e encurtou a citação de Kolkowitz sobre os dois satélites, em parte passada para discurso indireto. Todos os trechos alterados com número, unidade, nome, data, citação, causa ou grau de certeza foram comparados com o artigo e o comunicado. Nenhum mudou de sentido; a matéria não precisou de correção.
- Leituras dos gráficos de sensibilidade e de incerteza refeitas: cruzamento com a LISA entre 0,03 e 0,05 hertz, melhor desempenho de 2 a 2,4 × 10⁻²⁰, cruzamento da fase perto de 19 horas e da amplitude perto de 40. Conferem.
- Postagem: uma correção. "O programa recuperou as características da fonte" prometia mais do que o artigo sustenta e passou a "os valores verdadeiros da fonte caíram dentro das faixas estimadas". Demais números, nomes, datas e citações conferem.
- Kit: título SEO, alternativos, linha fina, meta-descrição, slug, meta-texto e briefing conferem com a fonte; só a contagem de palavras mudou. As 30 tags são idênticas nos dois arquivos.
- Figuras: na fig21, frase da legenda reescrita por clareza; na fig26, "onde e o que procurar" virou "a frequência a procurar", que é o que o artigo prevê receber da LISA. A fig15 foi extraída de novo do PDF e a fig25 trocada pela versão maior da mesma foto no Wikimedia Commons; ambas passaram de 1.400 pixels de largura.
- `fonte.json`: a licença passou a mencionar as fotos da NASA em domínio público.
- Origem: nenhum parágrafo da matéria ou da postagem é tradução corrida do post do Universe Today. As falas foram dadas ao comunicado da UC Berkeley, e não ao site, e o texto diz isso.
- Alterado por último e sem nova conferência independente: a frase da postagem, as duas legendas e a menção de licença acima.

- **Revisão final da edição:** quatro lentes de conferência independentes, sem erro confirmado nesta matéria.

Estado final: reportagem com 5.329 palavras, 48 parágrafos e 27 figuras; corpo da postagem com 827 palavras e 18 parágrafos; 848 palavras contando tudo. Os seis validadores (fonte, figuras, matéria, editorial, kit e postagem) terminaram APROVADOS, sem erros nem avisos; o HTML do blog, com 4 imagens, também foi aprovado.
