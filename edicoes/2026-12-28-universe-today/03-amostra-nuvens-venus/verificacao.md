# VERIFICAÇÃO — matéria 03 (retorno de amostras das nuvens de Vênus) · edição Universe Today de 28 de dezembro de 2026

Checagem feita em 28 de dezembro de 2026 contra a página da NASA sobre o estudo [N], o anúncio dos 11 selecionados [S], o relatório final da Fase I (NTRS 20250005767) [R], o post do Universe Today [U] e páginas de apoio da NASA, do NTRS e do arXiv. "p. N" é a página do relatório [R]; [N] é página única.

## 1. Quanto foi conferido

- materia.md: cerca de 210 afirmações (números, datas, nomes, citações, relações de causa).
- figuras.json: cerca de 45 afirmações, com as 8 imagens abertas. editorial.json e fonte.json: cerca de 30.
- Saldo: 7 erros ou imprecisões corrigidos, 2 suavizações, 3 acréscimos de completude, 1 contexto externo acrescentado.
- Validadores: matéria (5.225 palavras, 45 parágrafos, 8 figuras), editorial e figuras APROVADOS, sem avisos.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 23. Estava: "20 antenas espalhadas pela Terra". Ficou: "20 observatórios de rádio espalhados pela Terra". Motivo: o registro NTRS 19860018820 fala em "20 radio observatories".
2. Parágrafo 29. Estava: perda de menos de um décimo de milímetro, "pequena diante de um fio de 0,7". Ficou: "na superfície de um fio que tem 0,7 de diâmetro". Motivo: a taxa (p. 31) é por superfície; o diâmetro perderia o dobro, até perto de um quarto do fio, e "pequena" não se sustentava.
3. Parágrafo 28. Estava: "O documento conclui que a versão passiva dá conta do mínimo necessário". Ficou: "considera a versão passiva eficiente o bastante para o desenho de referência e reserva a outra para testes na segunda fase". Motivo: o relatório não fala em mínimo; adota a passiva como opção de base (p. 6 e 9) e planeja testar a eletrostática na Fase II (p. 32 e 33).
4. Parágrafo 36. Estava: "o ponto de entrada do VAV será incerto". Ficou: "será incerto o ponto em que o VAV entrará em órbita". Motivo: [N] diz "uncertain insertion location"; "entrada" sugeria entrada na atmosfera.
5. Parágrafos 1 e 45. Estava: "protótipos de bancada" e "existem uma tela de metal, um relatório…". Ficou: "alguns protótipos" e "telas de metal, protótipos de balão, um relatório…". Motivo: [N] informa protótipos de balão e paraquedas já testados em voo; o texto se contradizia com o parágrafo 38.
6. Legenda da fig01. Estava: um foguete aguarda, "enquanto outro, já solto, dispara". Ficou: o foguete "aparece em dois instantes". Motivo: o plano tem um único VAV (p. 8 a 16).
7. Legenda da fig04. Estava: "separação e entrada em Vênus (3 a 5)". Ficou: "separação das naves, entrada na atmosfera e chegada do orbitador à órbita de Vênus (3 a 5)". Motivo: o passo 5 da figura é "Venus orbit insertion".

### Suavização

8. Parágrafo 39. Estava: "um atraso de minutos encerraria a missão". Ficou: "poderia encerrar". Motivo: inferência; o relatório fala em risco de descer a temperaturas perigosas (p. 45).
9. Parágrafo 7. A afirmação de que o absorvedor retém metade da energia solar incidente segue atribuída à página da NASA, agora com a ressalva do item 13.

### Completude

10. Parágrafo 15. Acrescentada a conclusão da Fase I: a missão fecha em massa e energia (p. 4), o que [N] chama de "basic feasibility".
11. Parágrafo 40. Acrescentado que o método parte de capacidades de pesquisa autônoma já demonstradas [N].
12. Parágrafo 44. Acrescentada a formação de estudantes [N].

### Contexto externo acrescentado

13. Parágrafo 7. Lee et al. (2019, arXiv:1907.09683): cerca de 75% do fluxo volta ao espaço, e o absorvedor responde por cerca de metade da radiação depositada no topo das nuvens. Motivo: com três quartos da luz refletidos, reter metade da energia incidente é incompatível, se tomado ao pé da letra.

### Metadados

14. editorial.json: estimativa_palavras de 5.124 para 5.225; Lee et al. (2019) incluído nas fontes. fonte.json sem alteração.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conferido em página ou resumo original:

- Superfície a 467 °C, 93 vezes a pressão terrestre, equivalente a 930 metros de mar; 30 a 70 °C a cerca de 50 km; sem campo magnético próprio (NASA, Venus: Facts).
- Candidatos a absorvedor sem consenso; nuvens que dão a volta em cerca de quatro dias e meio (NASA, PIA23791).
- Bases nucleicas e aminoácidos em ácido (arXiv:2306.17182 e 2401.01441); fosfina e reanálise (arXiv:2009.06593 e 2010.09761).
- Névoa inferior e poeira cósmica (Astrobiology.com, 17 de abril de 2026).
- Balões Vega: datas, 54 km, 46 horas, um terço da volta (NTRS 19860018820).
- Cancelamento do Mars Sample Return e US$ 110 milhões (NASA); Bennu em 24 de setembro de 2023 (NASA).
- VERITAS não antes de 2031; DAVINCI e VERITAS como primeiras naves da NASA a explorar Vênus desde os anos 1990 (NASA).
- Venus Life Finder: patrocínio, sonda de cerca de 1 kg, três minutos nas nuvens, maio de 2023 (arXiv:2112.05153).
- Bolsas de 2022 e frase sobre missões não oficiais (NASA, 25 de fevereiro de 2022).

Confiança alta, conhecimento consolidado: massa de Vênus (cerca de 80% da terrestre); escala TRL de 1 a 9; categoria máxima de furacão a partir de cerca de 252 km/h; coleta de água de nevoeiro com telas; efeito Doppler; encontro automático da Chang'e 5 em órbita lunar.

Confiança média: adiamento da sonda privada (só resumos de busca); definição corrente de "agêntico" (uso geral, não da fonte).

## 4. Pendências para o editor humano

1. Absorvedor de ultravioleta: a página da NASA diz "roughly half the incident solar energy"; a literatura citada usa como base a energia absorvida no topo das nuvens. O texto traz as duas versões, atribuídas.
2. Sonda privada com a Rocket Lab: segundo resumo de busca de reportagem do Space.com, espera o foguete Neutron, sem data. Não foi incluído no texto; vale confirmar antes de publicar.
3. Inflação "cerca de 40 vezes" a dos Vega: é o número do relatório (p. 6 e 41), mas os volumes e tempos ali citados dão cerca de 65 vezes. O texto atribui aos autores.
4. Diâmetro dos balões Vega: 3 metros no relatório (p. 41); outra fonte, vista só em busca, dá 3,54 metros.
5. Massa de hélio de 18,1 kg (p. 16): parece baixa demais para sustentar 3 toneladas. Não aparece na matéria e não deve ser usada no kit.
6. Outras divergências internas do relatório: 12 ou 15 meses em Vênus (p. 6 e 10); VAV de 1.800, 1.824 ou 1.840 kg (p. 6, 39 e 16); sistema de entrada de 6.598 ou 6.589 kg (p. 14 e 19); balão de 27 ou cerca de 30 m; líquido de "mais de 30 mL" (p. 6) ou até 25 + 16 mL (p. 30).
7. Os números do conceito são da Fase I e devem mudar. A quantia exata da bolsa deste projeto não foi divulgada; US$ 750 mil é o teto.
8. "SI-assisted": sigla não explicada na fonte; o texto avisa.
9. Figuras 4 a 7: o registro no NTRS indica distribuição pública e uso governamental permitido, sem licença aberta explícita; a fig06 inclui fotos de produtos da Thin Red Line. A fig08 não traz crédito individual na página.
10. Inferências da redação: comparação da bolsa com o custo do Mars Sample Return, perda por corrosão em oito dias e consequência de um atraso na inflação.
11. Não abriram: site da série Morning Star, página do departamento aeroespacial do MIT e página da EnVision na ESA. O nome atual da série vem só do Universe Today.
12. Versões conferidas: página da NASA atualizada em 18 de dezembro de 2026; relatório revisado em 14 de julho de 2025.

## 5. Contas refeitas

- Balão de 27,22 m contra quadra de basquete de 28 m: equivalentes. Altura de 16,33 m ÷ 3 m por andar = 5,4 andares.
- Ventos: 70 m/s × 3,6 = 252 km/h; 100 m/s × 3,6 = 360 km/h.
- Bolsa: US$ 7 bilhões ÷ US$ 750 mil = 9.333.
- Entrada: 10,6 km/s × 3.600 = 38.160 km/h.
- Paraquedas: 56,6 m ÷ 105 m de campo = 0,54.
- Pressão: 20 Pa ÷ (1.000 kg/m³ × 9,8 m/s²) = 2,0 mm de água.
- Cargas: 400.000 lb × 0,4536 = 181 t; 43.000 lb × 0,4536 = 19,5 t.
- Volume: 7.270 m³ ÷ 2.500 m³ = 2,9 piscinas olímpicas; 7.270 ÷ 15 = 485 vezes o Vega.
- Vazão: (7.270 ÷ 30) ÷ (15 ÷ 4) = 242 ÷ 3,75 = 65 vezes.
- Energia: 725 Wh ÷ 24 h = 30 W.
- Tela: 30 cm × 30 cm = 900 cm²; 30 mL ÷ 15 mL = 2 colheres de sopa; 6 polegadas × 2,54 = 15,2 cm.
- Corrosão: 3 mm × 8 ÷ 365 = 0,066 mm; 4 mm × 8 ÷ 365 = 0,088 mm por superfície; no diâmetro, até 0,18 mm.
- VAV: 10 kg ÷ 1.840 kg = 0,54%; 45 + 150 + 25 = 220 s, ou 3 min 40 s.
- Massa total: 6.598 + 5.783 = 12.381 kg.

## 6. Figuras

| Figura | Legenda contra a imagem | Posição do marcador |
|---|---|---|
| fig01 | corrigida (um só foguete em dois instantes); três coletores conferem | após a abertura, que descreve a cena: correta |
| fig02 | confere; data e sonda conferem | após o parágrafo que apresenta as nuvens: correta |
| fig03 | confere; cores falsas informadas | após o parágrafo do absorvedor: correta |
| fig04 | corrigida (passo 5 é a chegada à órbita); 13 passos conferem | após o parágrafo do roteiro da missão: correta |
| fig05 | confere; 6 polegadas = 15 cm; 10 e 3 a 4 mL/h | após o parágrafo dos protótipos: correta |
| fig06 | confere; posição dos cinco modelos confere | após o parágrafo da escolha do balão: correta |
| fig07 | confere; cores e partes conferem | após o parágrafo que descreve o VAV: correta |
| fig08 | confere; identificada como outra missão | após o parágrafo da DAVINCI: correta |

Nenhum marcador precisou ser movido. Créditos mantidos no formato da ficha.

## 7. Rodadas finais

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.225 palavras). A versão publicada é a da linha "Estado final".
- Revisão de texto: mudou a redação de 33 dos 45 parágrafos (variação de "cerca de", divisão de frases longas, troca de metáforas e explicação de termos como grãos nanométricos, SLS e desvio-padrão). As frases alteradas com número, nome, data, citação ou grau de certeza foram comparadas com a página da NASA, o relatório da Fase I e as páginas de apoio. Nenhuma citação nem número mudou. A distinção "um balão cada uma" para as Vega está correta.
- Correção no parágrafo 15. Estava: "as contas de massa e de energia da missão fecham". Ficou: "as contas de massa e de potência elétrica". Motivo: o relatório fala em viabilidade "in terms of mass and power" (p. 4). A imprecisão vinha do item 10 da seção 2 e valia também antes da revisão de texto.
- Os dados dos balões Vega (54 km, 46 horas, um terço da volta, 20 observatórios de rádio) foram relidos no registro NTRS 19860018820 e conferem.
- Postagem e kit: números, nomes, datas, citações, título SEO, alternativos, linha fina, meta-descrição, slug, meta-texto e briefing conferem com a matéria e a fonte. Uma correção: a palavra-chave secundária "balão em Vênus" não aparecia na postagem e entrou no parágrafo 9; contagem do kit de 829 para 831.
- Edição Universe Today: fonte.json traz endereço, título e autor do post; a imagem do post é a fig01; nenhum parágrafo é tradução corrida do post, e não há fala dada ao site.
- Dossiê: retiradas três anotações internas, sem mudança de conteúdo.
- Alterado por último: só as duas frases acima, já conferidas contra a fonte. Nada ficou sem conferência.
- Sem pendência nova; a seção 4 continua válida.
- HTML do blog remontado depois da última mudança e aprovado, com 4 figuras. Três delas têm menos de 1.400 px de largura (1.370, 1.244 e 1.193), que é o tamanho da imagem disponível.

Estado final: reportagem com 5.262 palavras, 45 parágrafos e 8 figuras; corpo da postagem com 831 palavras e 18 parágrafos; total de 841 palavras contando intertítulo e "Saiba mais" (não há linha da revista); os seis validadores aprovados, sem erros nem avisos.

Revisão final da edição: na postagem, "missão anterior" virou "missão precursora", porque a missão ainda é proposta; um título alternativo deixou de disputar a palavra-chave da matéria 04; postagem ilustrada montada de novo.

Estado final: reportagem com 5.262 palavras, 45 parágrafos e 8 figuras; corpo da postagem com 831 palavras e 18 parágrafos; total de 841 palavras contando intertítulo e "Saiba mais" (não há linha da revista); os seis validadores aprovados, sem erros nem avisos.
