# VERIFICAÇÃO — matéria 08 (metanol e formaldeído no disco circumbinário de HD 34700A) · edição de 14 de dezembro de 2026

Checagem adversarial feita em 16 de dezembro de 2026, afirmação por afirmação, contra o texto integral do artigo (arXiv:2612.17295v1, PDF de 10 páginas com os apêndices A a D, tabelas e figuras conferidas na página renderizada) e contra a ficha de apuração da coordenação; "p. N" é a página do PDF, que coincide com a numeração impressa "Article number, page N"; "§N" é o parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 310 afirmações checáveis (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito e as 13 citações entre aspas). As 13 citações são traduções fiéis de frases existentes no artigo, sem condição suprimida.
- figuras.json: cerca de 60 afirmações (8 legendas, 8 textos alternativos, 8 créditos, rótulos e páginas), com cada imagem aberta e comparada à legenda original.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes).
- fonte.json: cerca de 25 afirmações (14 autores, 10 instituições, datas, identificadores, licença).
- Total: cerca de 410 afirmações.
- Saldo: 12 erros e imprecisões corrigidos (3 deles erros de fato: o sentido de rotação dos vórtices anticiclônicos, a legenda da Figura 1 que chamava cada pico de "uma molécula" e a da Figura B.1 que falava em "seis moléculas"), 5 suavizações, 9 acréscimos de completude, 2 acréscimos de contexto externo e 1 correção de metadados.
- Validadores, depois das correções: materia APROVADO (5.731 palavras, 45 parágrafos, 8 figuras no texto, nenhum parágrafo acima de 160 palavras); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §4. Estava: "a 5,2 e 9,1 segundos de arco, unidade que vale 1/3.600 de grau, ou pelo menos 1.800 e 3.200 au em projeção." Ficou: "a 5,2 e 9,1 segundos de arco, unidade que vale 1/3.600 de grau, o equivalente a cerca de 1.800 e 3.200 au projetadas no céu." Motivo: 9,1″ a 350,9 pc dão 3.193 au, abaixo de 3.200; "pelo menos" com número arredondado para cima afirmava um mínimo que a conta não sustenta. Fonte: separações e distância, p. 2.
2. §9. Estava: "Vórtices anticiclônicos são regiões de pressão mais alta que giram contra o cisalhamento do disco". Ficou: "Vórtices anticiclônicos são redemoinhos de pressão mais alta que giram no sentido oposto ao da rotação do disco, o mesmo sentido do cisalhamento, o que lhes permite durar". Motivo: erro de física (contexto externo). No disco kepleriano, o próprio cisalhamento tem vorticidade anticiclônica; os vórtices anticiclônicos giram no mesmo sentido dele, e é por isso que sobrevivem, enquanto os ciclônicos são desfeitos. O artigo só menciona o vórtice (p. 2 e 5).
3. §13. Estava: "Quatro das seis detecções têm como primeiro autor A. S. Booth". Ficou: "Quatro dos seis trabalhos que o artigo cita para essas detecções têm como primeiro autor A. S. Booth". Motivo: o artigo lista seis referências (Walsh et al. 2016; Booth et al. 2021; van der Marel et al. 2021; Booth et al. 2023, 2025, 2026), não uma correspondência explícita entre referências e discos; só cinco discos aparecem nomeados (Tabela 2). Fonte: p. 1 e 5.
4. §16. Estava: "é mantido pelo ESO em parceria com instituições dos Estados Unidos, do Japão, do Canadá, de Taiwan e da Coreia do Sul, em cooperação com o Chile." Ficou: "é uma parceria do ESO com a Fundação Nacional de Ciência dos Estados Unidos (NSF) e os Institutos Nacionais de Ciências Naturais do Japão (NINS), ao lado de instituições do Canadá, de Taiwan e da Coreia do Sul, em cooperação com o Chile." Motivo: o artigo descreve o ALMA como parceria do ESO, da NSF e dos NINS, com NRC, NSC/ASIAA e KASI, operado por ESO, AUI/NRAO e NAOJ; "mantido pelo ESO" dava ao ESO papel que ele divide com os outros dois parceiros principais. Fonte: agradecimentos, p. 6.
5. §17. Estava: "canais de 976,6 quilohertz, resolução de cerca de 1,4 quilômetro por segundo em velocidade." Ficou: "canais espaçados de 976,6 quilohertz, o equivalente a cerca de 1,4 quilômetro por segundo em velocidade." Motivo: o artigo dá o espaçamento nativo dos canais ("native channel spacing"), não a resolução. Fonte: p. 2.
6. §43. Estava: "ferramentas de inteligência artificial na redação, na programação e na busca de informações". Ficou: "ferramentas de inteligência artificial para melhorar a redação, apoiar a programação e ajudar na busca de informações". Motivo: o original diz "for improving written language, supporting coding tasks, and assisting with information retrieval"; "na redação" sugeria que a IA escreveu o texto. Fonte: p. 6.
7. figuras.json, fig01, legenda. Estava: "cada pico que fura a linha tracejada de três vezes o ruído (2,7 mJy) é uma molécula." Ficou: "cada pico rotulado que fura a linha de traço e ponto, de três vezes o ruído (2,7 mJy), é uma linha molecular: três do formaldeído, uma do metanol, uma do DCN e uma do 13CN." Motivo: são seis linhas de quatro moléculas (o formaldeído tem três picos); a linha do limiar é de traço e ponto. Fonte: Figura 1, p. 3.
8. figuras.json, fig01, texto alternativo. Estava: "acima de uma linha tracejada horizontal". Ficou: "acima de uma linha horizontal de traço e ponto". Motivo: descrição da imagem. Fonte: Figura 1, p. 3.
9. figuras.json, fig03, legenda. Estava: "As seis moléculas rotuladas passam desse limiar". Ficou: "As seis linhas rotuladas passam desse limiar". Motivo: mesmo erro do item 7. Fonte: Figura B.1, p. 8.
10. figuras.json, fig03, texto alternativo. Estava: "seis picos que a ultrapassam, rotulados em [...]". Ficou: "seis picos que a ultrapassam estão rotulados em [...], e alguns picos menores sem rótulo também passam dela." Motivo: na imagem, além dos seis rotulados, há picos sem rótulo acima de 5σ (entre eles o de cerca de 7σ em 217,416 GHz). Fonte: Figura B.1, p. 8.
11. figuras.json, fig05, legenda. Estava: "à direita, uma fatia mais estreita cerca o pico do metanol, cujos contornos de cinco e sete vezes o ruído aparecem em azul e branco." Ficou: "à direita, uma fatia mais estreita cerca o pico do metanol. Nos três quadros, os contornos azul e branco marcam cinco e sete vezes o ruído no mapa de brilho máximo do metanol." Motivo: os contornos aparecem nos três painéis e vêm do mapa de pico do metanol, como diz a legenda original. Fonte: Figura C.1, p. 9.
12. figuras.json, fig06, legenda. Estava: "o vertical, a população desse nível, em escala logarítmica." Ficou: "o vertical, a população desse nível dividida pelo número de estados que ele reúne, em escala logarítmica." Motivo: o eixo é N_u/g_u (população dividida pela degenerescência). Fonte: Figura C.2, p. 9.

### Suavização

13. §5. Estava: "Ficam tão perto uma da outra que nenhum telescópio as separa em imagem, e o par é uma binária espectroscópica, reconhecida pelo vaivém das linhas do espectro". Ficou: "Ficam tão perto uma da outra, a cerca de 0,7 milésimo de segundo de arco vistas daqui, que o par se revela no espectro, e não em imagens: é uma binária espectroscópica, identificada pelo vaivém das linhas". Motivo: afirmação absoluta sem respaldo; a fonte só diz "spectroscopic binary" (p. 1); separações dessa ordem estão no limite de interferômetros ópticos, o que torna "nenhum telescópio" arriscado.
14. §8. Estava: "material que continua a cair sobre ele quando a formação das estrelas já deveria ter terminado." Ficou: "material que continua a cair sobre ele numa etapa avançada, quando a nuvem que deu origem às estrelas já deveria ter parado de alimentá-lo." Motivo: as estrelas ainda estão antes da sequência principal, ou seja, em formação; "late-stage gas infall" (p. 1 e 2) refere-se à etapa do disco, não ao fim da formação estelar.
15. §15. Estava: "A resposta que os dados permitem é positiva, com ressalvas". Ficou: "Os dados apontam para uma resposta afirmativa, com ressalvas". Motivo: o artigo não declara a pergunta respondida; é leitura da reportagem (p. 2, 5 e 6).
16. §18. Estava: "e ninguém as escolhe para caçar moléculas." Ficou: "e raramente são planejadas para caçar moléculas." Motivo: afirmação absoluta; a fonte fala apenas da resolução espectral pobre (p. 3–4).
17. §42. Estava: "Transições com faixa mais ampla de energias permitiriam medir a temperatura das duas moléculas". Ficou: "permitiriam restringir melhor a temperatura das duas moléculas". Motivo: o original diz "better constrain" (p. 5).

### Completude

18. §2. Acrescentado: a distância de 350,9 parsecs é "medida pela missão Gaia, da Agência Espacial Europeia". Fonte: "d = 350.9 pc (Gaia Collaboration et al. 2023)", p. 2.
19. §3. Acrescentado: a revista "recebeu a versão revisada em 18 de novembro". Fonte: "Revised 18 November 2026", p. 1.
20. §19. Acrescentado: o raio de 1 segundo de arco é "a extensão máxima da emissão integrada da linha mais brilhante do formaldeído". Fonte: p. 2.
21. §21. Acrescentado: a linha do metanol é "a transição rotulada 4₂−3₁". Fonte: Tabela A.1, p. 7; Figura 1, p. 3.
22. §26. Acrescentado: "As duas linhas fracas, com energias de partida e coeficientes de emissão quase idênticos, deveriam vir das mesmas regiões e ter fluxos parecidos." Fonte: p. 4 (Seção 3.2).
23. §27. Acrescentado: dentro da máscara kepleriana, "os cubos foram limpos até o nível do ruído, de 0,188 a 0,215 milijansky por feixe conforme a linha". Fonte: Apêndice A e Tabela A.1, p. 7.
24. §31. Acrescentadas as incertezas que faltavam: 13,32 (+0,22/−0,12) e 13,23 (+0,09/−0,08). Fonte: Tabela 1, p. 5.
25. §35. Acrescentadas as referências de cada razão da Tabela 2: Booth e colegas (2024) para IRS 48, Evans e colegas (2025) para HD 100546, Booth e colegas (2023) para HD 169142 e Booth e colegas (2025) para HD 100453. Fonte: Tabela 2, p. 5.
26. §41. Acrescentado: "Somado à baixa razão sinal-ruído da detecção, isso pode afetar a razão calculada, admitem os autores." Fonte: p. 5.

### Contexto externo acrescentado

27. §4. Acrescentado, depois da conta de cerca de 23 dias: "perto dos 23,5 dias medidos em 2004 a partir do espectro." Motivo: dá apoio independente à conta da reportagem. O valor (23,4877 ± 0,0013 dias) é da órbita espectroscópica de Torres (2004, Astronomical Journal), trabalho que o próprio artigo cita para as luminosidades; confirmado por busca na web (resumo do preprint astro-ph/0311183).
28. §5. Acrescentado: "a cerca de 0,7 milésimo de segundo de arco vistas daqui". Motivo: conta da reportagem (0,25 au a 350,9 pc), ver seção 5.

### Metadados

29. editorial.json. Estava: "estimativa_palavras": 5544. Ficou: 5731. Motivo: contagem do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

### Confiança alta (conhecimento consolidado, conferido pela redação)

- ALMA no planalto de Chajnantor, a cerca de 5.000 m de altitude, no Atacama; 66 antenas; inauguração oficial em 2013 (§1, §16).
- ESO como organização intergovernamental europeia (§3).
- Banda 6 do ALMA de cerca de 211 a 275 GHz, comprimentos de onda de 1,1 a 1,4 mm (§17).
- Classe das estrelas de Herbig definida por George Herbig em 1960; definição de estrelas Herbig Ae/Be, T Tauri e sequência principal (§5).
- Definições de disco de classe II, disco de transição e disco circumbinário (§6).
- Sol com 4,6 bilhões de anos; au de cerca de 150 milhões de km; Mercúrio a 0,39 au; Netuno a cerca de 30 au; parsec de 3,26 anos-luz (§2, §4, §36).
- Luz espalhada no infravermelho próximo vinda de poeira fina da superfície; contínuo milimétrico vindo de grãos milimétricos perto do plano médio; SPHERE no Very Large Telescope do ESO, no Chile (§7).
- Ideia de vórtices como armadilhas de poeira proposta por Barge e Sommeria (1995); vórtices anticiclônicos como regiões de pressão alta (§9). Ano e autoria confirmados por busca na web (arXiv:astro-ph/9501050).
- Metanol como "álcool de madeira", tóxico; formaldeído com quatro átomos (§10).
- Formaldeído detectado no meio interestelar em 1969, primeira molécula orgânica com mais de dois átomos; metanol em 1970, na direção de Sagitário, no centro da Via Láctea (§10).
- CO e HCN como moléculas comuns em discos; sequência de hidrogenação CO → HCO → H₂CO → CH₃OH reproduzida em laboratório no começo dos anos 2000 (§11).
- TW Hya a cerca de 60 parsecs, disco rico em gás mais próximo da Terra (§13).
- Glicerol como espinha dos fosfolipídios das membranas (§14).
- Efeito Doppler, rotação kepleriana, visibilidades e algoritmo CLEAN, definição do jansky, distribuição de Boltzmann, formas orto e para do formaldeído, linha opticamente espessa como termômetro (§19, §20, §21, §22, §28, §32).
- IRS 48 na região de Ofiúco, com armadilha de poeira em crescente revelada pelo ALMA em 2013 (§35).
- Kepler-16 b, planeta circumbinário confirmado em 2011 com dados do Kepler; metanol liberado por cometas (§44).

### Confiança média

- Fotodessorção que tende a quebrar o metanol em vez de soltá-lo inteiro (§34): resultado associado a Bertin e colegas (2016), que o artigo cita só pela eficiência menor; o texto põe as duas ideias na mesma frase.
- Período orbital de cerca de 23,5 dias (§4): confirmado por resumo de busca na web, ver pendência 1.
- Analogias (café no congelador, velcro e ímã, coral no carrossel, escadaria, lâmpada e parede, vidro limpo, moeda a 14 km): comparações da reportagem, conferidas quanto ao sentido físico.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: o período de 23,4877 dias de HD 34700A (Torres 2004) foi conferido no resumo do preprint astro-ph/0311183, não no artigo publicado.
2. Valores lidos em gráficos, e não escritos no texto da fonte: a posição do crescente "a noroeste do centro" (§7, leitura dos eixos da Figura D.1: deslocamento negativo em ascensão reta e positivo em declinação); "no metanol, o sinal é tênue e se concentra em poucos canais" (§27, Figura D.2); as velocidades de 0,90 a 9,30 km/s e os comprimentos de onda de 1,6 μm e 1,3 mm aparecem só nos rótulos das figuras D.2 e D.1.
3. Inconsistências da fonte: temperatura de 95 (+58/−35) K no resumo do PDF e na Tabela 1 contra "≈ 100 K" na Seção 5 e no resumo do arXiv (a matéria usa 95 K e registra o arredondamento); a Discussão remete à "Table 1" quando a lista de discos é a Tabela 2; "uncommon" no PDF contra "rare" no resumo do arXiv; valores sobrepostos na camada de texto da Figura C.2 (vale o que se vê na figura, igual à Tabela 1); a legenda da Figura D.2 diz que a velocidade está no canto superior direito, mas na primeira coluna está no inferior; "Filer Response" nos eixos das Figuras B.1 e B.2; T_mid calculada a cerca de 150 au, enquanto o pico do contínuo é dado como R ≥ 120 au; o artigo fala em seis discos com metanol e nomeia cinco; o espaçamento de 976,6 kHz equivale a 1,34 km/s a 218 GHz, e o artigo arredonda para "≈ 1,4"; a conta da fórmula de D'Alessio com os dados do artigo dá cerca de 29 K a 150 au, e o artigo escreve "≳ 30 K"; a razão sinal-ruído da linha 3₂,₁−2₂,₀ recalculada com os valores arredondados da tabela dá 6,5, e a tabela traz 6,6; a frequência do formiato de metila não detectado (217,23756 GHz) fica a menos de um canal da do DCN detectado (217,23840 GHz), ponto que o artigo não discute e a matéria não menciona.
4. Estágio de publicação: aceito pela Astronomy & Astrophysics em 8 de dezembro de 2026, sem volume, páginas nem DOI da revista; a versão publicada pode trazer mudanças de texto, números ou figuras.
5. Licença e direitos: versão do arXiv sob CC BY-NC-SA 4.0. A cláusula NC (uso não comercial) exige decisão do editor sobre o uso das oito figuras; a SA obriga a compartilhar derivados pela mesma licença; as figuras entram inteiras. O painel esquerdo da Figura D.1 reproduz a imagem SPHERE de Columba e colegas (2024, A&A 681, A19); convém confirmar que a licença deste artigo cobre o painel.
6. Inferências da redação: chamar Stadler et al. (2026) e Fasano et al. (2026) de "primeiro" e "segundo" da série (o PDF diz que este é o terceiro artigo, mas não numera os outros; a ordem segue os volumes 707 e 709 da revista); "Os dados apontam para uma resposta afirmativa" (§15); a contagem de quatro trabalhos de Booth entre as seis referências (§13); "a fatia do metanol é a menor, e é nela que as incertezas ficam maiores" (§30, coerente com a Tabela 1); "na prática o ajuste tem só dois pontos de apoio" (§32); a ligação entre metanol em discos e cometas (§44); as conversões de log N em moléculas por cm² e as contas da seção 5.
7. Endereços que não abriram: nenhum nesta etapa; não foi aberto endereço novo além de duas buscas na web.
8. Versão conferida: arXiv:2612.17295v1 (PDF de 10 páginas, cabeçalho do manuscrito datado de 11 de dezembro de 2026, enviado ao arXiv em 10 de dezembro de 2026).
9. Revisão de texto posterior à checagem (acrescentado na auditoria final): os 45 parágrafos da reportagem foram reescritos em algum trecho (de 5.731 para 6.107 palavras) e as legendas de sete figuras foram refeitas na redação. Tudo foi relido contra o PDF na auditoria (seção 7), mas o contexto externo trazido pela revisão (CASA como programa-padrão do ALMA, exoALMA, SPHERE e VLT, Kepler-16 b do porte de Saturno, ANID como agência chilena de pesquisa, Zenodo) foi conferido por conhecimento consolidado, sem busca nova.
10. Link do "Saiba mais" da postagem curta: hoje é o DOI do arXiv (10.48550/arXiv.2612.17295), como pede a ficha; quando a Astronomy & Astrophysics atribuir DOI à versão publicada, ele passa a ser o link preferido (e entra em fonte.json e nos créditos das figuras).

## 5. Contas refeitas

- Distância: 350,9 pc × 3,2616 anos-luz/pc = 1.144,5 anos-luz → "cerca de 1.144 anos-luz". Confere.
- Temperaturas em Celsius: 95 K − 273,15 = −178,15 °C → "178 graus Celsius negativos"; 30 K − 273,15 = −243,15 °C → "243 graus Celsius negativos". Conferem.
- Idade: 5 milhões / 4.600 milhões × 80 anos = 0,087 ano ≈ 1,04 mês → "um bebê de um mês". Confere.
- Separação do par: 0,25 au × 149,6 milhões de km = 37,4 milhões de km, menos que os 0,387 au (57,9 milhões de km) de Mercúrio. Confere.
- Período pela terceira lei de Kepler: P² = a³/M = 0,25³ / 4 = 0,015625 / 4 = 0,00390625 → P = 0,0625 ano × 365,25 = 22,8 dias → "cerca de 23 dias". O período medido, 23,49 dias, dá de volta a = (4 × 0,0643²)^(1/3) = 0,255 au. Confere.
- Separação angular do par: 0,25 au / 350,9 pc = 0,000712″ = 0,71 milésimo de segundo de arco → "cerca de 0,7". Confere.
- Companheiras: 5,2″ × 350,9 = 1.824,7 au → "cerca de 1.800"; 9,1″ × 350,9 = 3.193,2 au → "cerca de 3.200" (e não "pelo menos 3.200"). Corrigido.
- Raios: 1,0″ × 350,9 = 351 au → "cerca de 350 au"; 0,2″ × 350,9 = 70,2 au; 0,8″ × 350,9 = 280,7 au → "de 70 a 280 au". Conferem.
- Feixe: 0,298″ × 350,9 = 104,6 au; 0,268″ × 350,9 = 94,0 au → "105 por 94 au". Confere.
- Moeda: 0,298″ / 206.265 = 1,445 × 10⁻⁶ rad; 0,02 m / 1,445 × 10⁻⁶ = 13.840 m → "a 14 quilômetros". Confere.
- Comprimento de onda: 299.792.458 m/s / 218 × 10⁹ Hz = 1,375 mm → "1,38 milímetro". Banda 6: 211 GHz → 1,42 mm; 275 GHz → 1,09 mm → "1,1 a 1,4 milímetro". Conferem.
- Canal em velocidade: 976,6 kHz / 218,0 GHz × 299.792 km/s = 1,34 km/s (artigo: "≈ 1,4"). Sete canais: 7 × 1,4 = 9,8 km/s → "cerca de 10 km/s". Conferem.
- Mapas por canal: 0,90 + 6 × 1,4 = 9,30 km/s. Confere.
- Fluxos: 17,2 / 90,5 = 0,190 → "pouco menos de um quinto". Confere.
- Razões sinal-ruído (pico / RMS): 6,03 / 0,190 = 31,7; 1,85 / 0,188 = 9,8; 1,30 / 0,199 = 6,5 (tabela: 6,6); 1,46 / 0,188 = 7,8; 1,12 / 0,215 = 5,2; 0,94 / 0,214 = 4,4. Conferem com a Tabela A.1, salvo o arredondamento apontado.
- Densidades de coluna: 10^13,62 = 4,17 × 10¹³; 10^13,32 = 2,09 × 10¹³; 10^13,23 = 1,70 × 10¹³ moléculas por cm² → "4,2", "2,1" e "1,7 × 10¹³". Conferem.
- Coluna de ar ao nível do mar: 101.325 Pa / (29 × 1,6605 × 10⁻²⁷ kg × 9,81 m/s²) = 2,15 × 10²⁹ moléculas por m² = 2,1 × 10²⁵ por cm²; 2,1 × 10²⁵ / 4,2 × 10¹³ = 5,1 × 10¹¹ → "500 bilhões de vezes". Confere.
- Faixas de incerteza: 95 + 58 = 153 e 95 − 35 = 60 K; 4,9 + 1,8 = 6,7 e 4,9 − 1,3 = 3,6; 12,4 + 5,3 = 17,7 e 12,4 − 3,6 = 8,8. Conferem.
- Luminosidade: 13 + 12 = 25 luminosidades solares. Confere.
- Netuno: 150 au / 30,07 au = 4,99 → "cinco vezes". Confere.
- Temperatura do plano médio (fórmula de D'Alessio et al., p. 4): T = (φ L / 8π R² σ)^(1/4), com φ = 0,05, L = 25 × 3,828 × 10²⁶ W = 9,57 × 10²⁷ W e R = 150 au = 2,244 × 10¹³ m: φ L = 4,79 × 10²⁶ W; 8π R² σ = 25,13 × 5,04 × 10²⁶ × 5,67 × 10⁻⁸ = 7,18 × 10²⁰; razão = 6,67 × 10⁵; raiz quarta = 28,6 K (32 K a 120 au). O artigo escreve "≳ 30 K" e a matéria repete o valor do artigo como limite inferior; diferença registrada nas pendências.

## 6. Figuras

- fig01 (Figura 1, p. 3), espectro da janela de 218 GHz e as seis linhas: rótulos, cores e fluxos (90,5 ± 3,7; 18,9 ± 3,7; 21,1 ± 3,9; 12,7 ± 4,2; 9,4 ± 4,2; 17,2 ± 3,7 mJy km/s) conferem com a imagem e com a Tabela A.1. Legenda e texto alternativo corrigidos (itens 7 e 8). Marcador depois do §20, que dá os fluxos: correto.
- fig02 (Figura 2, p. 4), mapas de momento 0 e 8 das três linhas do formaldeído e da do metanol: cores, contornos de 3 a 25σ, feixe, barra de 100 au e pontilhado do contínuo conferem; o deslocamento do pico do metanol aparece no painel (h). Legenda sem correção. Marcador depois do §25, que trata dos mapas de momento e do feixe: correto.
- fig03 (Figura B.1, p. 8), resposta do filtro casado: limiar de 5σ, seis linhas rotuladas e pico sem identificação perto de 217,416 GHz conferem. Legenda e texto alternativo corrigidos (itens 9 e 10). Marcador depois do §22, que explica o filtro casado: correto.
- fig04 (Figura B.2, p. 9), janela de 232,6 GHz sem detecções: limiar de 2,3 mJy, linhas verticais em 232,3503 e 232,8724 GHz e painel do filtro conferem. Legenda sem correção. Marcador depois do §24, que trata dessa janela: correto.
- fig05 (Figura C.1, p. 9), máscaras das três regiões: abertura elíptica, fatias de −70 a 0 grau e de −110 a −70 graus, contornos do metanol. Legenda corrigida (item 11). Marcador depois do §30, que descreve as regiões: correto.
- fig06 (Figura C.2, p. 9), diagramas rotacionais: valores do alto dos painéis (13,23 e 54,83 K; 13,32 e 53,91 K; 13,62 e 95,07 K) batem com a Tabela 1 e com os arredondamentos da legenda. Legenda corrigida (item 12). Marcador depois do §31, que dá esses números: correto.
- fig07 (Figura D.1, p. 10), luz espalhada do SPHERE/IRDIS em 1,6 μm e contínuo do ALMA em 1,3 mm em temperatura de brilho: confere com a legenda original. Legenda sem correção. Marcador depois do §7, que descreve cavidade, anel, espirais e crescente: correto.
- fig08 (Figura D.2, p. 10), mapas por canal das seis linhas: seis fileiras por sete colunas, de 0,90 a 9,30 km/s, máscara tracejada cinza, contornos magenta e verde-azulados conferem. Legenda sem correção. Marcador depois do §27, que trata dos mapas por canal e da máscara: correto.
- Créditos: as oito figuras trazem "Crédito: Stadler et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.17295 · CC BY-NC-SA 4.0", no formato da ficha. Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais (16 de dezembro de 2026)

Os números de parágrafo (§) e as contagens de palavras das seções 1 a 6 são os da versão conferida na checagem (5.731 palavras em 45 parágrafos, 8 figuras). Depois dela o material passou pela revisão de texto e por esta auditoria final. A numeração dos 45 parágrafos e a posição das oito figuras não mudaram, de modo que os § citados acima continuam valendo; a única mudança de lugar é o período "O segundo fator é a profundidade óptica", que passou do fim do §38 para o começo do §39.

- O que a revisão de texto mudou: todos os 45 parágrafos tiveram algum trecho reescrito (de 5.731 para 6.107 palavras), com frases reordenadas (a citação sobre as COMs no §10, a conta da temperatura do plano médio no §36, o segundo fator no §39) e explicações acrescentadas: SPHERE e VLT (§7), sublimação e gelo-seco (§12), autocalibração e CASA (§18), spin nuclear (§21), interferômetro (§22), razão sinal-ruído de pico (§23), energia dos níveis em kelvins (§24), ¹³CO e o número J (§25), máscara kepleriana (§27), densidade de coluna e opacidade (§29), temperatura de brilho (§32), mantos de gelo (§33), lei do inverso do quadrado (§38), linha saturada (§39), Zenodo e ANID (§43), Kepler-16 b do porte de Saturno (§44). A revisão também refez a redação das legendas de sete figuras (fig01, fig02, fig03, fig04, fig06, fig07 e fig08; ¹³CN no lugar de 13CN, "kelvins" no lugar de "kelvin", sem mudança de dado) e a linha fina e a chamada para redes de editorial.json.
- Conferência dessas frases contra a fonte: diff por parágrafo entre a versão checada e a revisada, com cada trecho alterado que traz número, unidade, nome, data, citação, relação de causa ou grau de certeza relido contra o PDF (p. 1 a 10, Tabelas 1, 2, A.1 e A.2, legendas das Figuras 1, 2 e B.1 a D.2). Números, incertezas, frequências, energias, datas (21 de setembro, 18 de novembro e 8 de dezembro de 2026), nomes e referências conferem. As 13 passagens entre aspas são idênticas às da versão checada; só mudou o verbo de atribuição ("escreve a equipe", "relatam os autores", "defendem os pesquisadores", "sustentam os pesquisadores", "escrevem Stadler e colegas", "admitem Stadler e colegas"). O contexto externo trazido pela revisão foi conferido por conhecimento consolidado (pendência 9). Três trechos tinham mudado de sentido e foram corrigidos:
  1. §7. Estava (revisão): "foi feita com o SPHERE, câmera de alto contraste do Very Large Telescope". Ficou: "foi feita com o SPHERE, instrumento de alto contraste do Very Large Telescope". Motivo: o SPHERE é um instrumento (óptica adaptativa, coronógrafos e três subsistemas, entre eles a câmera IRDIS, que a legenda da Figura D.1 e o rótulo do painel associam à imagem); a versão checada dizia "instrumento".
  2. §29. Estava (revisão): "a razão entre suas densidades de coluna, a medida de quantas moléculas de cada tipo há ao longo da linha de visada". Ficou: "a contagem de moléculas de cada tipo por centímetro quadrado ao longo da linha de visada". Motivo: a definição acrescentada na revisão omitia a área (a densidade de coluna vem em cm⁻², Tabela 1, p. 5) e desencontrava do "canudo de 1 centímetro quadrado" do §31.
  3. §31. Estava (revisão): "A seção final do artigo arredonda o valor para 100 K." Ficou: "arredonda o valor para cerca de 100 K." Motivo: a Seção 5 escreve "T rot ≈ 100 K" (p. 6); a revisão tinha tirado o "cerca de" da versão checada.
- Auditoria da postagem curta e do kit: cada número, nome, data e citação de post-blog.md, de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, hashtags e briefing) e de editorial.json foi conferido contra a reportagem e o PDF. As duas citações da postagem são fiéis, curtas e com aspas curvas; o título SEO usa aspas simples retas na analogia, como pede a convenção do blog; a linha da revista e o "Saiba mais" (DOI do arXiv, o mesmo de fonte.json e de editorial.json) seguem a ficha; o briefing aponta as posições reais de [IMAGEM 2] e [IMAGEM 3] (antes dos parágrafos 10 e 15); a palavra-chave "metanol" e as quatro secundárias aparecem na postagem; nenhum título promete mais que a fonte. Correções:
  1. post-blog.md, parágrafo 10. Estava: "Metanol em gás é raro porque a molécula se forma no gelo dos grãos de poeira". Ficou: "Metanol em gás é raro em parte porque a molécula se forma no gelo dos grãos de poeira". Motivo: o artigo dá duas causas, os limites de sensibilidade dos telescópios e o aprisionamento no gelo (resumo, p. 1).
  2. post-blog.md, parágrafo 13. Estava: "a luz ultravioleta, que arranca moléculas sem aquecer o gelo, deixa a razão perto de 1". Ficou: "tende a deixar a razão perto de 1". Motivo: o artigo diz que razões perto de 1 são "mais compatíveis" com processos não térmicos e que os modelos de TW Hya são "consistentes" com fotodessorção (p. 2 e 5), não que a fotodessorção sempre produza razão 1.
  3. kit.json (tags_maiusculas) e editorial.json (tags_blog). Estava: "METHANOL". Ficou: "ASTRONOMIA". Motivo: o prompt 01 pede tags de busca em português, e "METANOL" já estava na lista.
  4. Contagens regravadas: editorial.json, estimativa_palavras de 6.107 para 6.110; kit.json, seo.contagem_palavras de 820 para 824 (seo.contagem_paragrafos segue 17).
- Metadados: tags_blog e tags_maiusculas idênticas (30 itens, em maiúsculas, sem repetição); veiculo_curto ("Astronomy & Astrophysics (aceito)") e licenca_curta ("CC BY-NC-SA 4.0") presentes e publicáveis em fonte.json; os oito créditos no formato da ficha, com autores, ano, veículo e estágio, identificador e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta.
- Alterado por último sem nova conferência: nada. As sete correções desta seção foram conferidas contra o PDF quando feitas; depois delas só se regravaram as contagens e se rodaram de novo os validadores.
- Estado final: reportagem com 6.110 palavras em 45 parágrafos e 8 figuras; postagem curta com 824 palavras em 17 parágrafos no corpo (847 contando o intertítulo, a linha da revista e o "Saiba mais"). Os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos.
