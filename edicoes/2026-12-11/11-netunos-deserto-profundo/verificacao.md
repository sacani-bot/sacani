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
9. Temperatura de equilíbrio (§24 da versão final): o artigo dá 1.073 K (+16 e −17) sem dizer como a calculou. A conta da reportagem com calor espalhado por igual pelo planeta e albedo zero, 4.585 K × √(0,76 R☉ / (2 × 0,032 UA)), dá cerca de 1.077 K, coerente com o valor publicado; por isso a matéria diz só que o número não considera o efeito estufa, sem afirmar nada sobre a circulação de calor.
10. "Quase 800" candidatos no deserto (p. 2): o artigo os conta desde o lançamento do TESS, sem dizer que todos são do TESS. Na auditoria final, a postagem e o fecho da matéria (§46) deixaram de atribuir os 800 ao satélite; o §7 ("O TESS multiplicou os suspeitos, e o estudo situa 'quase 800' deles no deserto") foi mantido.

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

## 7. Rodadas finais

Auditoria final feita em 12 de dezembro de 2026, sobre os arquivos atuais da matéria, com o texto integral do artigo ao lado (arXiv:2612.13499v1). A auditoria foi refeita inteira depois de uma interrupção da sessão; esta é a única seção 7.

### Numeração

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.883 palavras, 45 parágrafos). A revisão de texto dividiu o antigo §23 em dois (o atual §23, com excentricidade, período e semieixo, e o atual §24, com inclinação, parâmetro de impacto, temperatura e insolação). Por isso, de §1 a §23 a numeração não mudou e, a partir do antigo §24, o número atual é uma unidade maior (o antigo §45 é o atual §46). Os itens 9 e 10 da seção 4 e esta seção usam a numeração final.

### O que a revisão de texto mudou

- Mexeu em 43 dos 45 parágrafos e levou a reportagem de 5.883 para 6.224 palavras e de 45 para 46 parágrafos. Dividiu frases longas, trocou verbos de atribuição ("afirmam", "alertam os autores", "conclui o artigo", "segundo o grupo") e acrescentou explicações para o leitor leigo: cromaticidade, tipo espectral, curva de luz, nanômetro, análise de Fourier, escala de magnitudes, paralaxe, excentricidade, temperatura de equilíbrio, leo-vetter, semiamplitude, isócronas, movimento próprio e missão Kepler. Acrescentou um dado de contexto externo, de confiança alta: Mercúrio leva 88 dias para dar uma volta no Sol (§23).
- Conferência contra a fonte, frase a frase, de cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza. Todos os números, incertezas, nomes e datas das frases reescritas são iguais aos da versão checada, e as citações entre aspas mantêm texto e autoria. Os arredondamentos novos estão certos: "pouco mais de 800 anos-luz" (804; §1), "pouco menos de 800 graus Celsius" (1.073 K = 799,9 °C; §24), "quase 5 sigma" (4,9 na tabela 8; §30), "À distância de 703 parsecs" (tabela A1; §32). As relações de causa novas estão na fonte: "Por isso, o cálculo foi refeito com órbita circular" (excentricidade compatível com zero dentro de 1,5 sigma, p. 8); o RAVEN "aplicou também a setores posteriores aos 55 primeiros, os únicos usados no treinamento" (seção 5.2, p. 9).
- Três frases da revisão mudaram de sentido e foram corrigidas:
  1. §24. Estava: "Trata-se de um valor de referência, calculado apenas com o calor que o planeta recebe, sem levar em conta efeito estufa nem ventos que espalhem esse calor pela atmosfera." Ficou: "[...] calculado apenas com o calor que o planeta recebe da estrela, sem levar em conta o efeito estufa de uma atmosfera." Motivo: o artigo não diz como calculou os 1.073 K, e a fórmula usual, coerente com esse valor, supõe o calor espalhado por igual pelo planeta, o contrário do que a frase afirmava (ver o item 9 da seção 4).
  2. §27. Estava: "Dos planetas confirmados na região, 32% orbitam anãs K". Ficou: "cerca de 32%". Motivo: a fonte dá "∼ 32%" (seção 7.1, p. 14); a revisão tirou a aproximação.
  3. §42. Estava: "tendências assim ainda não foram estudadas no deserto". Ficou: "ainda não foram estudadas em detalhe no deserto". Motivo: "have not been studied in detail for the Neptunian desert" (seção 7.4, p. 15).
- Uma correção fora da revisão, no fecho: §46. Estava: "Num deserto onde o TESS apontou quase 800 suspeitos". Ficou: "Num deserto onde já se contam quase 800 suspeitos". Motivo: o artigo conta os candidatos do deserto desde o lançamento do TESS, sem dizer que todos vieram do satélite (p. 2; item 10 da seção 4).

### Postagem curta e kit

Conferidos contra a matéria e a fonte: os números, nomes, datas e citações da postagem (804 anos-luz; 9,9 a 10,9 partes por mil; 9,3 raios terrestres; 53,9 horas; 4,8 milhões de quilômetros; 12 vezes; 1.073 kelvins; uma chance em 43 mil; 58 massas terrestres; 32 m/s e 115 km/h; 9,8 raios terrestres; 0,4 e 13,0 partes por mil; 3,7 e 4 segundos de arco; sete falsos positivos e dois sem veredito; 7,74 raios terrestres; 38% e 16%; 0,1 a 10 dias; 29 vezes, 30% e 1%; 22 pesquisadores; Szabó e Kiss em 2011; fevereiro a agosto de 2025); as duas citações, curtas, fiéis e com aspas curvas; a linha da revista e o "Saiba mais", iguais aos da ficha e ao url_principal de fonte.json; a palavra-chave e as quatro secundárias, todas presentes na postagem; o briefing (marcadores antes dos parágrafos 1, 9 e 15, como dizem as posições); título SEO e alternativos (as aspas simples retas da analogia seguem a convenção do blog), linha fina, meta-descrição, manchete, chamada e hashtags, sem mudança. Correções:

1. Postagem, 4º parágrafo. Estava: "Ele já apontou quase 800 suspeitos no deserto, onde perto de 38% dos candidatos foram declarados falsos positivos". Ficou: "No deserto, já são quase 800 suspeitos, e perto de 38% dos candidatos dali foram declarados falsos positivos". Motivo: o mesmo do §46.
2. Postagem, 11º parágrafo (primeiro depois do intertítulo). Estava: "a queda ficou perto de 1%, de 9,9 a 10,9 partes por mil, com diferenças dentro da margem de erro, a mesma que Júpiter causaria passando diante do Sol". Ficou: "a queda ficou perto de 1%, a mesma que Júpiter causaria passando diante do Sol: de 9,9 a 10,9 partes por mil, com diferenças dentro da margem de erro". Motivo: "a mesma" parecia se referir à margem de erro, e não à queda de 1%.
3. Postagem, 15º parágrafo. Estava: "mais de 30 vezes maior". Ficou: "cerca de 30 vezes maior". Motivo: a razão é conta da reportagem (13,0 / 0,4 = 32,5), e as incertezas (13,0 ± 0,7 e 0,4 ± 0,1) a deixam entre cerca de 25 e 46.
4. Postagem, 17º parágrafo. Estava: "os autores admitem que, em cada impostor, um par de estrelas mais distante, alinhado por acaso, não pode ser descartado". Ficou: "em cinco dos sete". Motivo: a ressalva sobre binária de fundo aparece para TOI-4285, TOI-4873, TOI-5936, TOI-6747 e TOI-6775 (seções 6.2.1 a 6.2.3, 6.2.5 e 6.2.6); para TOI-6447 e TOI-7295, os autores defendem o cenário de estrelas ligadas, com apoio do Gaia, e só pedem a checagem de vizinha eclipsante do solo.
5. kit.json, primeiro parágrafo do meta-texto. Estava: "e por que perto de 38% dos candidatos do satélite TESS ali já foram descartados". Ficou: "e a suspeita dos autores para o descarte de perto de 38% dos candidatos do satélite TESS ali". Motivo: a causa é hipótese do artigo ("We hypothesise", p. 2), não explicação estabelecida.
6. Contagens gravadas: kit.json, seo.contagem_palavras, de 817 para 818 (seo.contagem_paragrafos segue 18); editorial.json, estimativa_palavras, de 6224 para 6226.

### Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, com 30 itens em maiúsculas e sem repetição. veiculo_curto ("MNRAS (aceito)") e licenca_curta presentes e publicáveis em fonte.json. Os dez créditos trazem autores, ano, revista, versão do arXiv e licença, no formato da ficha. Nenhuma legenda cita figura pelo número do artigo. Nenhum arquivo da pasta da matéria traz caminho de máquina nem anotação de trabalho.

### Alterado por último

As correções desta seção foram as últimas alterações da matéria, da postagem e do kit. Todas foram conferidas contra a fonte, mas não passaram por uma segunda leitura independente.

Estado final: reportagem com 6.226 palavras, 46 parágrafos e 10 figuras; corpo da postagem com 818 palavras em 18 parágrafos; 846 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: (1) materia.md, §3: a frase de 54 palavras com a lista de instituições virou duas, e “do MIT” passou a “do Instituto de Tecnologia de Massachusetts (MIT)”, porque a frase passava do teto de 50 palavras e a sigla não era explicada na primeira vez (afiliações 10 e 14, p. 1). (2) materia.md, §7: “espectrógrafos como o HARPS” → “espectrógrafos, instrumentos que decompõem a luz da estrela em suas cores, o espectro. Um deles é o HARPS”, porque a reportagem usava espectro sem explicar, e as outras matérias de exoplanetas da edição explicam. (3) figuras.json, fig09: “no detalhe; os três com curvas” → “no detalhe. Os três com curvas”, para dividir uma frase de 59 palavras, sem mudar o conteúdo (Figure B1, p. 21). (4) post-blog.md, 1º parágrafo: “Dos dez candidatos a planeta que o satélite TESS […] apontou no deserto netuniano” → “Entre dez candidatos a planeta apontados pelo satélite TESS […] no deserto netuniano”. A frase tinha 51 palavras, e o artigo definido sugeria que o TESS só apontou dez ali, quando são quase 800 e a amostra foi sorteada (p. 2, seções 1 e 2.1). (5) post-blog.md, 2º parágrafo: “impostores assim distorceriam as estimativas […], as fronteiras do deserto e as teorias sobre a sua origem” → “impostores distorceriam as estimativas […] e talvez as fronteiras do deserto e as teorias sobre sua origem”. O artigo só é categórico sobre as estimativas (“will be biased”) e usa “may” para as fronteiras e a origem (seção 7.3, p. 15). (6) post-blog.md, 5º parágrafo: “do Centro de Pesquisa Ames da NASA, do MIT” → “da NASA, do Instituto de Tecnologia de Massachusetts”, para explicar a sigla (afiliações 5, 10, 11 e 14, p. 1). (7) post-blog.md, 6º parágrafo: “Se ela brilhar 29 vezes mais, um eclipse que apaga 30% da luz do par vira uma queda de 1%” → “Pelas contas da reportagem, se ela brilhar 29 vezes mais, um eclipse que apaga 30% do par cai para 1%”. A conta é da redação (seção 5, conta 3), e o artigo só dá o princípio (p. 2, seção 1). (8) post-blog.md, 17º parágrafo: “como um segundo raio de 7,74 vezes o da Terra” → “como oito falsos positivos nas conclusões e 7,74 raios terrestres”. A postagem adotava o sete das tabelas (tabela 8, p. 12) sem registrar o oito das seções 7.3 e 8 (p. 15), divergência já anotada no item 3 da seção 4. (9) editorial.json, chamada_redes: “região onde quase não há planetas do porte de Netuno, passaram por um teste de cores feito do solo” → “região onde quase não há planetas do porte de Netuno em órbitas curtas, passaram por um teste de cores”. O deserto é uma área do diagrama de período e raio (p. 1, seção 1; corte de P < 2,5 dias, seção 2.1), e a chamada fica com 340 caracteres. (10) kit.json, meta_texto, 1º parágrafo: “para o descarte de perto de 38%” → “para parte do descarte de perto de 38%”, porque a hipótese dos triplos explica só “in part” a taxa elevada de falsos positivos (p. 2, seção 1). (11) fonte.json, licenca_curta: “reprodução jornalística com crédito” → “reprodução para fins jornalísticos”, o mesmo texto dos dez créditos e da 03. (12) Contagens gravadas: editorial.json, estimativa_palavras, de 6226 para 6248; kit.json, seo.contagem_palavras, de 818 para 816 (seo.contagem_paragrafos segue 18). A troca “em órbitas muito curtas” → “em órbitas curtíssimas”, proposta para o mesmo lide de 51 palavras, não entrou, porque a troca do item 4 já resolve o tamanho da frase. Os quatro JSONs da matéria já estavam com recuo de 2 espaços.

Estado final: reportagem com 6.248 palavras, 46 parágrafos e 10 figuras; corpo da postagem com 816 palavras em 18 parágrafos; 844 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
