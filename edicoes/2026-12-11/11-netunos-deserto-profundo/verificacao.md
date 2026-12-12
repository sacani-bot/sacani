# VERIFICAÇÃO — matéria 11 (TOI-3255 b e os impostores do deserto netuniano) · edição de 11 de dezembro de 2026

Checagem adversarial feita em 12 de dezembro de 2026 contra o texto integral do artigo de Lockley et al., "To be or not to be a Planet: multi-wavelength verification of deep desert Neptunes" (arXiv:2612.13499v1, enviado em 8 de dezembro de 2026, 21 páginas; aceito na Monthly Notices of the Royal Astronomical Society), contra a página do resumo no arXiv e o post do Astrobiology.com de 11 de dezembro; "p. N" é a página N do PDF do arXiv, e "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 350 afirmações conferidas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e os 25 trechos entre aspas, dos quais cerca de 20 são citações diretas do artigo, todas conferidas como tradução fiel), parágrafo por parágrafo, contra texto, tabelas 1 a 8, A1 e A2 e figuras do PDF.
- figuras.json: 10 legendas (cerca de 60 afirmações) comparadas com as legendas originais e com as imagens; 10 créditos e 10 marcadores conferidos.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes).
- fonte.json: cerca de 45 campos (22 autores, 17 afiliações, datas, identificadores, licença, financiamento), todos conferidos contra a p. 1, a p. 16 e a página do arXiv; nenhum erro.
- Total aproximado: 470 afirmações.
- Saldo: 10 erros ou imprecisões corrigidos (9 na matéria e 1 em legenda), 2 suavizações, 6 acréscimos de completude, 2 trechos de contexto externo acrescentados e 2 ajustes de metadados. Nenhum número da fonte estava trocado; os erros foram de sentido, de generalização e de atribuição.
- Validadores, depois das correções: materia APROVADO (5.883 palavras, 45 parágrafos, 10 figuras no texto, nenhum parágrafo acima de 160 palavras); editorial APROVADO (estimativa_palavras regravada para 5.883); figuras APROVADO (10 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §5. Estava: "Planetas do porte de Netuno, ou maiores, que dão uma volta na estrela em poucos dias quase não aparecem." Ficou: "Planetas do porte de Netuno que dão uma volta na estrela em poucos dias quase não aparecem, embora planetas bem menores e gigantes do porte de Júpiter sejam comuns em órbitas curtas." Motivo: gigantes em órbita curta (júpiteres quentes) não faltam; na figura 1 eles formam a mancha densa do canto superior direito, fora da fronteira tracejada (p. 3). O deserto é dos planetas de porte netuniano.
2. §5. Estava: "O título fala em 'deserto profundo' porque os dez alvos estão bem dentro da região, com órbitas de menos de 2,5 dias e raios estimados entre 2 e 10 vezes o da Terra." Ficou: o "deserto profundo" é o miolo da região; a equipe exigiu órbitas de menos de 2,5 dias e raios entre 2 e 10 raios terrestres, mas TOI-5011, com 2,606 dias nas tabelas, passa um pouco desse corte, sem explicação. Motivo: o critério está na p. 2, mas TOI-5011 tem período de 2,606 dias (seção 6.3.2, p. 14; tabela A1, p. 18); a frase original atribuía ao conjunto uma propriedade que um dos dez não tem.
3. §4. Estava: "o candidato a planeta recebe a letra b". Ficou: "o suposto planeta é chamado, como neste artigo, pelo nome da estrela seguido da letra b". Motivo: o número TOI é dado ao sinal; a letra b é a convenção usada pelos autores para o candidato (p. 1 em diante), não uma etapa automática da designação.
4. §14. Estava: "com vales suaves no meio da órbita". Ficou: "com vales suaves no centro de cada gráfico". Motivo: nas curvas dobradas o trânsito é posto na fase 0,5 por convenção do gráfico (figura 2, p. 4); a frase sugeria que o trânsito ocorre no meio da órbita.
5. §16. Estava: "nos outros, a profundidade muda de uma cor para a seguinte". Ficou: "na maior parte dos outros". Motivo: na figura 3 (p. 5), TOI-1966 é quase plano, a curva centrada em TOI-6447 é uma linha reta e TOI-5011 só tem a entrada do trânsito.
6. §20. Estava: a faixa de diferenças de profundidade "nos impostores" ia de 2,05 a 14,4 partes por mil. Ficou: acrescentada a exceção de TOI-6447, cuja diferença medida no alvo é negativa, de −7,42 ± 3,16 partes por mil, com 2,3 sigma. Motivo: tabela 8 (p. 12); TOI-6447 é classificado como HTS, e a frase original o deixava de fora sem aviso.
7. §31 (antigo começo do parágrafo). Estava: "a equipe separou eclipses pares e ímpares e achou profundidades bem diferentes, 13,6 e 7,2 partes por mil". Ficou: "eclipses ímpares e pares [...] 13,6 e 7,2 partes por mil, respectivamente". Motivo: a fonte dá δodd = 13,6 ± 0,4 e δeven = 7,2 ± 0,3 ppt (seção 6.2.4, p. 12); a ordem estava invertida.
8. §35. Estava: "o triceratops+ atribuiu 0,896 ao triplo, com par interno de 1,2454474 dia" e "O triceratops+ dá a esse arranjo apenas 0,011". Ficou: o triceratops+ atribui 0,896 ao triplo; para os autores, um triplo com par interno de 1,2454474 dia é o mais provável; o triceratops+ dá ao planeta em sistema triplo 0,011, "valor que os autores descrevem como relativamente alto". Motivo: o período de 1,2454474 dia é proposta dos autores, não saída do programa, e a fonte chama 0,011 de "relatively higher probability" (seção 6.3.1, p. 14); "apenas" invertia o tom.
9. §42. Estava: discussão e conclusões dizem eclipses mais fundos no azul, "o contrário do que mostram as medidas". Ficou: "o contrário do que mostra a maior parte das medidas". Motivo: na estrela vizinha de TOI-7295 o eclipse é mais fundo em g′ (365,7 ppt) que em zs (289,5 ppt), padrão que os próprios autores explicam (seção 6.2.7, p. 13).
10. figuras.json, fig03, legenda_pt. Estava: "Em TOI-3255, as quatro quedas têm a mesma profundidade; nos falsos positivos, a queda cresce do azul para o vermelho." Ficou: "praticamente a mesma profundidade"; "na maioria dos falsos positivos"; e acrescentado que, no painel do alvo TOI-7295, as curvas foram ampliadas 20 vezes na vertical. Motivo: as profundidades de TOI-3255 concordam dentro de 1 sigma, sem serem idênticas (p. 11); TOI-6747 tem g′ maior que r′ e a vizinha de TOI-7295 é mais funda no azul (p. 13); a marca "scaled x20" está na própria imagem (p. 5).

### Suavização

11. §15. Estava: "uma diferença de profundidade não pode ser atribuída a nuvens, à turbulência do ar ou a mudanças da estrela entre noites". Ficou: "fica difícil atribuir uma diferença de profundidade a [...]". Motivo: é inferência da redação sobre a vantagem da medida simultânea; a fonte não faz essa afirmação absoluta.
12. §26. Estava: "O sinal está ao alcance de espectrógrafos como o HARPS [...], embora a magnitude 14,46 torne a tarefa mais cara em tempo de telescópio." Ficou: para os padrões dos espectrógrafos é um sinal grande (o HARPS mede variações da ordem de 1 m/s em estrelas brilhantes), mas TOI-3255 é fraca, de magnitude 14,46, "o que, na avaliação da reportagem, torna a medida mais cara em tempo de telescópio". Motivo: a fonte só prevê os 32 m/s e recomenda velocidade radial (p. 14); a viabilidade com o HARPS numa estrela dessa magnitude não está no artigo.

### Completude

13. §23. Acrescentado o parâmetro de impacto de TOI-3255 b, 0,71 (+0,02 e −0,03), com a explicação de que o planeta cruza o disco longe do centro. Fonte: tabela 3, p. 9.
14. §31. Acrescentado que o triceratops+ apontou como mais provável uma binária eclipsante vizinha com o período do próprio candidato, 0,6643 dia, com probabilidade de 0,987, antes de a equipe separar eclipses ímpares e pares. Fonte: seção 6.2.4, p. 12.
15. §35. Acrescentada a preferência dos autores pelo triplo em TOI-1966 ("more likely to be a HTS"). Fonte: seção 6.3.1, p. 14.
16. §37. Acrescentado que, dos dois alvos marcados pelo leo-vetter só como alarme falso, TOI-6747 se revelou falso positivo astrofísico e TOI-1966 ficou sem veredito, embora a discussão conte os dois como falsos positivos astrofísicos. Fonte: tabela 4 (p. 10), tabela 8 (p. 12) e seção 7.2 (p. 14).
17. §42. Acrescentado que a discussão dá a natureza do falso positivo como confirmada pela cromaticidade "para seis candidatos". Fonte: seção 7.2, p. 14.
18. §43. Acrescentados os critérios do trabalho de Gomez Barrientos e Knutson (candidatos com menos de 8 raios terrestres, estrelas F, G e K, validação com o triceratops) e o próximo passo proposto (classificar os tipos de falso positivo dessa amostra). Fonte: seção 7.3, p. 15.

### Contexto externo acrescentado

19. §5. "planetas bem menores e gigantes do porte de Júpiter [são] comuns em órbitas curtas": contexto consolidado (júpiteres quentes e super-Terras), visível também na figura 1 (p. 3).
20. §23. "a 71% do raio estelar": definição do parâmetro de impacto (distância projetada da trajetória do planeta ao centro do disco, em raios estelares); coerente com a inclinação e o semieixo do artigo (ver seção 5, conta 26).

### Metadados

21. §7. Estava: "num artigo de Lockley". Ficou: "num artigo de Lockley e colegas". Motivo: a referência é Lockley et al. 2025, MNRAS 541, 919 (p. 2 e lista de referências).
22. editorial.json. Estava: estimativa_palavras 5647. Ficou: 5883, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; conferido por conhecimento de referência e, onde indicado, por busca na web):

- TESS: satélite da NASA, em operação desde 2018, observa quase todo o céu em setores de cerca de 27 dias (busca: HEASARC e artigos da missão dão 27,4 dias por setor); a maior parte dos exoplanetas conhecidos foi achada por trânsito; a profundidade do trânsito é aproximadamente a razão entre as áreas dos discos.
- Pixel do TESS de 21 segundos de arco (busca: HEASARC, "21 arcseconds"; artigo da missão, 21,1″).
- Banda do TESS do vermelho ao infravermelho próximo (600 a 1.000 nm; a faixa verde da figura 4, p. 6, ocupa esse intervalo).
- MuSCAT com espelhos dicroicos que repartem a luz entre os detectores (busca: página do instrumento no Las Cumbres Observatory e artigos que citam "dichroic beam splitters"; o artigo só menciona dicroico no Zorro).
- HARPS no telescópio de 3,6 m do ESO em La Silla, Chile, com precisão da ordem de 1 m/s em estrelas brilhantes.
- Gemini Sul e SOAR no Chile (Cerro Pachón); Haleakala no Havaí (o artigo diz Maui, Havaí, p. 16).
- Explicações de fotoevaporação, migração de alta excentricidade e ruptura por maré; efeito Doppler (sirene de ambulância); velocidade radial pelas linhas do espectro.
- Escala de magnitudes (5 magnitudes = fator 100); limite do olho nu em torno da magnitude 6; 1 parsec = 3,26 anos-luz; 1″ = 1/3.600 de grau; UA como distância média Terra–Sol; Lua cheia com cerca de 31′.
- Sol: temperatura efetiva de cerca de 5.770 K e densidade média de 1,41 g/cm³; Mercúrio a 0,387 UA; 1 UA = 149,6 milhões de km.
- Saturno com 9,1 a 9,4 raios terrestres (raio médio e equatorial); Netuno com 3,9; massas de Netuno (17) e Saturno (95) em massas terrestres; Júpiter com cerca de 0,1 raio solar.
- Disco fino (estrelas em geral mais jovens, órbitas quase circulares) e disco espesso (mais velhas, movimentos mais agitados); Gaia como satélite europeu (ESA).
- Michelle Kunimoto como criadora do leo-vetter: o artigo cita "Kunimoto et al. 2025" e o repositório "mkunimoto/LEO-vetter" (p. 8); o prenome vem de conhecimento de referência.
- Descrições leigas de MCMC, speckle (o artigo dá os 1.000 quadros de 60 ms e a análise de Fourier, p. 3), processo gaussiano, SED e escurecimento de borda.

Confiança média (inferência razoável da redação, sinalizada ou coerente com a fonte):

- "O RAVEN, desenvolvido em Warwick" (§38): o artigo não diz isso; os autores do RAVEN (Hadjigeorghiou, Armstrong, Cui) são de Warwick (p. 1 e referências).
- "a magnitude 14,46 torna a medida mais cara em tempo de telescópio" (§26): avaliação da reportagem, agora atribuída como tal.
- "por exemplo quando o par e a terceira estrela estão perto demais para serem separados" (§18): exemplo da redação para a frase dos autores sobre configurações fora dos limites do speckle.
- "sinal de que o período verdadeiro é o dobro" (§31): inferência coerente com a conclusão dos autores (binária de 1,3286959 dia).

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: espelhos dicroicos do MuSCAT, pixel de 21″ e setores de cerca de 27 dias do TESS. As páginas originais não foram abertas.
2. Valores lidos em gráficos (não usados como número na matéria): na figura 4 (p. 6), as caixas de TOI-1966 ficam perto de 0,4 (g′), 0,2 (r′), 0,7 (i′) e 0,64 (zs) ppt, e a de i′ de TOI-4873 perto de 13 ppt; na figura B1 (p. 21), o limite do SOAR para TOI-4873 a 1″ fica perto de 4,2 magnitudes. As descrições qualitativas dos gráficos (§6, §16, §21, §33, §35) são leitura da reportagem.
3. Inconsistências da fonte, registradas na matéria ou não usadas: (a) raio de TOI-3255 b de 9,3 R⊕ (tabela 3, p. 9; seção 6.1.1, p. 11) contra 7,74 R⊕ (p. 14 e 15); a matéria usa 9,3 e cita o outro valor (§24); 7,74 exigiria estrela de cerca de 0,63 raio solar; (b) "oito" falsos positivos confirmados (p. 15) contra sete nas tabelas, e "dois" HTS confirmados no resumo sem nomeá-los (a matéria indica TOI-6447 e TOI-7295 como os únicos com "fortes indícios", inferência da reportagem), contra "seis" na seção 7.2; (c) direção da cromaticidade na discussão e nas conclusões; (d) TOI-5011 com 2,606 dias, acima do corte de 2,5 dias da seleção; (e) contagens do leo-vetter na seção 7.2; (f) TOI-4873: MuSCAT3 no texto e MuSCAT4 na tabela 1, setores 10, 38, 64 no texto e 10, 37, 64 na tabela; limite do SOAR de 4,3 (p. 3) e 4,2 (p. 12) magnitudes; a matéria usa 4,3; (g) contraste do Gemini para TOI-3255 de 4–7 (p. 3) e 5–7 (p. 11) magnitudes; (h) profundidades de TOI-1966 no texto (zs − g′ = 0,60) contra tabela 8 (0,21 ± 0,13) e figura 4; a matéria usa o texto (0,6 ppt em zs); (i) distância de TOI-1966 de 245,2 pc (p. 3) e 254 pc (p. 18); (j) distância de TOI-3255 (246,6 pc) não é o inverso simples da paralaxe de 3,87 mas (daria cerca de 258 pc); a matéria usa o valor do artigo; (k) rótulo "Rp/R⊙" na tabela 3, erro tipográfico para Rp/R∗; (l) [Fe/H] = 0,75 ± 0,5 de TOI-3255, valor atípico, não usado; (m) a página do arXiv anuncia 11 figuras, e o PDF tem 10 com legenda.
4. Estágio de publicação: aceito em 4 de dezembro de 2026 e publicado on-line em versão antecipada na MNRAS (DOI 10.1093/mnras/stag2376, registrado em 9 de dezembro, segundo a apuração); volume e páginas ainda não existem. A versão final pode corrigir as inconsistências do item 3, sobretudo o raio do planeta e a contagem de falsos positivos.
5. Licença e direitos: as 10 figuras vêm da versão do arXiv, sob a licença não exclusiva de distribuição do arXiv, que não é Creative Commons; reprodução para fins jornalísticos, com crédito. A licença da versão da revista não foi conferida.
6. Inferências da redação a validar: interpretação de "deserto profundo" como o miolo da região (§5); quais são os dois HTS "confirmados" do resumo (§42); "O RAVEN, desenvolvido em Warwick" (§38); custo de telescópio pela magnitude 14,46 (§26).
7. Endereços que não abriram: a página da MNRAS em academic.oup.com não é acessível nesta sessão (segundo a apuração da edição); não foi tentada de novo.
8. Versão conferida: arXiv:2612.13499v1 (PDF com cabeçalho "Preprint 9 December 2026"), página do resumo no arXiv e post do Astrobiology.com de 11 de dezembro de 2026.

## 5. Contas refeitas

1. Datas das observações (tabela 1, p. 7): 19 de junho a 16 de julho de 2025 = 27 dias, "menos de um mês" (§1).
2. Autoria (p. 1): 22 nomes; com afiliação 1, 2 ou 7 (Warwick): Lockley, Armstrong, Cui, Hadjigeorghiou, Eschen, Mitchell, Airey, Apergis, Blake = 9.
3. Diluição (§8): eclipse de 30% da luz do par, com a terceira estrela 29 vezes mais brilhante: 0,30 × 1/(1 + 29) = 0,30/30 = 0,010 = 1%. Júpiter diante do Sol: (69.911 km / 695.700 km)² = 0,1005² = 0,0101, cerca de 1%.
4. Períodos dobrados (§9; tabela A1, p. 18, e seção 6): 1,170315 × 2 = 2,340630 (binária: 2,340629); 0,831292 × 2 = 1,662584 (1,6625782); 0,378070 × 2 = 0,756140 (0,7561400); 0,664348 × 2 = 1,328696 (1,3286959); 0,702591 × 2 = 1,405182 (1,405183); 0,593374 × 2 = 1,186748 (1,1867484); 0,772904 × 2 = 1,545808 (1,545809); 0,622724 × 2 = 1,245448 (1,2454474). Oito de oito.
5. Campo da MuSCAT (§14): 9,1′ / 31′ (Lua cheia) = 0,29, "pouco menos de um terço".
6. Profundidade de TOI-3255 b (§1): 9,9 a 10,9 ppt = 0,99% a 1,09%, "perto de 1%"; TOI-4285 (§1): 13,0 ppt em zs e 0,4 ppt em g′.
7. Contraste do speckle (§17): 10^(0,4 × 4) = 39,8 e 10^(0,4 × 7) = 631, "40 a 630 vezes".
8. 20 milissegundos de arco (§17): 0,020″ / 206.265″ por radiano = 9,70 × 10⁻⁸ rad; 0,02 m / 9,70 × 10⁻⁸ = 206 km, "uns 200 quilômetros".
9. Separações (§17): 0,02″ × 246,6 pc = 4,93 UA; 1,2″ × 246,6 pc = 295,9 UA (artigo: 4,9 a 296 UA).
10. Distância (§1 e §21): 246,6 pc × 3,2616 = 804,3 anos-luz.
11. Brilho (§21): magnitude 14,46 contra limite do olho nu de 6: 10^(0,4 × 8,46) = 10^3,384 = 2.421, "uns 2.400 vezes".
12. Densidade (§22): 3,38 / 1,41 = 2,40 vezes a do Sol; conferência: 0,84 / 0,705³ = 0,84 / 0,3504 = 2,40.
13. Luminosidade (§22): 0,1977 ≈ 1/5,06, "perto de um quinto".
14. Período (§23): 2,245822 × 24 = 53,90 horas; incerteza 0,000001 dia × 86.400 s = 0,086 s, "menos de um décimo de segundo"; §45: "a cada 54 horas".
15. Semieixo (§23): 0,032 × 149,6 milhões de km = 4,79 milhões de km; Mercúrio: 0,387 / 0,032 = 12,1 vezes.
16. Inclinação (§23): 1,493 rad × 57,296 = 85,54°.
17. Temperatura (§23): 1.073 − 273,15 = 799,9 °C, "cerca de 800 graus Celsius".
18. Raio (§24): 0,112 × 0,76 R⊙ × 109,08 R⊕/R⊙ = 9,29 R⊕; para 7,74 R⊕ seria preciso R∗ = 7,74 / (0,112 × 109,08) = 0,63 R⊙.
19. Saturno e Netuno (§24): 58.232 / 6.371 = 9,14 (raio médio); 60.268 / 6.378 = 9,45 (equatorial); Netuno 24.622 / 6.371 = 3,86.
20. Probabilidade de falso positivo (§25): 1 / 2,338 × 10⁻⁵ = 42.772, "uma chance em 43 mil".
21. Semiamplitude (§26): K = 28,4 m/s × (58 / 317,8) × (0,84)^(−2/3) × (2,245822 / 365,25)^(−1/3) = 28,4 × 0,1825 × 1,123 × 5,459 = 31,8 m/s; 32 m/s × 3,6 = 115,2 km/h.
22. TOI-5936 (§28): 0,378 × 24 = 9,07 horas; 0,7561400 × 24 = 18,15 horas.
23. TOI-7295 (§32): 510,2 ppt = 51% da luz, "metade da luz some".
24. TOI-6447 (§31): 3,7″ × 703 pc (tabela A1) = 2.601 UA, "umas 2.600".
25. Pixel do TESS (§33): 4″ / 21″ = 0,19 pixel, "caem com folga no mesmo quadradinho".
26. Parâmetro de impacto (§23): a/R∗ = 0,032 UA × 215,03 / 0,76 = 9,05; b = 9,05 × cos 85,54° = 9,05 × 0,0778 = 0,70, coerente com 0,71 da tabela 3.
27. Diferença de profundidade de TOI-3255 (§20): 10,4 − 9,9 = 0,5 ppt (tabela 8: 0,45 ± 1,00).
28. Taxas de falso positivo (§7): 38% contra 16% (p. 2), sem conta adicional.

## 6. Figuras

- fig01 (Figure 1, p. 3): legenda correta; eixos logarítmicos, linha tracejada e dez círculos rotulados conferidos na imagem. Marcador depois do §5 (deserto), descrito no §6: posição correta.
- fig02 (Figure 2, p. 4): legenda correta (pontos verdes, cruzes pretas, linha preta, siglas VPC, FP e I). Marcador depois do §13 (curvas dobradas), descrito no §14: posição correta.
- fig03 (Figure 3, p. 5): legenda corrigida (item 10 da seção 2). Marcador depois do §15 (observações MuSCAT), descrito no §16: posição correta.
- fig04 (Figure 4, p. 6): legenda correta ("na maioria dos falsos positivos" já estava ressalvado). Marcador depois do §20 (profundidades), descrito no §21: posição correta. Ver pendência 2 sobre TOI-1966.
- fig05 (Figure 5, p. 7): legenda correta (562 nm em azul, 832 nm em vermelho, imagem a 832 nm com barra de 1″). Marcador depois do §16 (Gemini), discutido no §17: posição correta.
- fig06 (Figure 6, p. 8): legenda correta; o quadro menor cobre cerca de 0,35 a 1 micrômetro, com marcas de 0,4 a 0,9. Marcador depois do §21 (SED), resultado no §22: posição correta.
- fig07 (Figure 7, p. 15): legenda correta; oito círculos pretos e a estrela vazada de TOI-3255 (nove símbolos para dez alvos, sem comentário no artigo). Marcador depois do §41 (cinemática): posição correta.
- fig08 (Figure A1, p. 20): legenda correta (cruz branca, máscara do SPOC em quadrados vermelhos, vizinhas do Gaia DR3 em círculos). Marcador depois do §32, descrito no §33: posição correta.
- fig09 (Figure B1, p. 21): legenda correta; os painéis do SOAR trazem os números TIC 242120884 (TOI-1966), 310105752 (TOI-4285) e 228694725 (TOI-4873), conferidos na tabela A1. Marcador depois do §17, descrito no §18: posição correta.
- fig10 (Figure C1, p. 21): legenda correta (linha laranja do processo gaussiano, modelo de trânsito em verde, resíduos). Marcador depois do §34 (TOI-1966), descrito no §35: posição correta.
- Créditos: os 10 seguem o formato da ficha de apuração (autores, ano, revista, versão do arXiv, licença não exclusiva do arXiv, reprodução jornalística). Nenhuma legenda cita outra figura pelo número do artigo.
