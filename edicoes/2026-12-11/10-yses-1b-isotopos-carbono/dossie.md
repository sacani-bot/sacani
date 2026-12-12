# Dossiê — razão ¹²CO/¹³CO abaixo da solar em YSES 1 b (GRAVITY/VLTI)

Fonte primária: Spezzano, S. et al. (2026). "Sub-Solar ¹²CO/¹³CO ratio detected in the atmosphere of YSES 1 b with GRAVITY at VLTI". Astronomy & Astrophysics, aceito para publicação (campo Comments do arXiv: "Accepted for publication in A&A"). arXiv:2612.15195v1 [astro-ph.EP; também astro-ph.GA], enviado em 9 de dezembro de 2026. DOI do arXiv: 10.48550/arXiv.2612.15195 (registro "pending registration" na página do arXiv na data da apuração). Licença CC BY 4.0. PDF de 11 páginas, manuscrito "A&A proofs: manuscript no. 13CO_GRAVITY", datado de 10 de dezembro de 2026 no cabeçalho. Ainda sem volume, páginas nem DOI da revista: não escrever "publicado na A&A".

Pauta: post do Astrobiology.com de 11 de dezembro de 2026 (assinado por Keith Cowing), que reproduz o resumo do arXiv; etiquetas do post: astro-ph.EP, astrochemistry, astrogeology, atmosphere, exoplanet, imaging, isotopologues, Protoplanetary Disk, Spectroscopy, YSES 1 b.

Observação sobre as falas: todas as citações abaixo são frases escritas pelos autores no artigo, não entrevistas. Atribuir como "escrevem os autores" ou "afirma a equipe no artigo".

---

## 1. Fato central

Uma equipe liderada pela astroquímica Silvia Spezzano, do Instituto Max Planck de Física Extraterrestre (Garching, Alemanha), usou o instrumento GRAVITY, que combina a luz dos quatro telescópios de 8,2 m do Interferômetro do Very Large Telescope (VLTI), no Observatório do Paranal, no Chile, para obter em maio e junho de 2024 o espectro na banda K (infravermelho próximo, resolução R = 4000) do planeta gigante jovem YSES 1 b, a 94,2 parsecs; a análise detectou o monóxido de carbono com carbono-13 (¹³CO) e mediu uma razão ¹²CO/¹³CO de 39 (+7/−6), bem abaixo do valor do Sistema Solar (89) e do valor da própria estrela (66 ± 5), confirmando o resultado do SINFONI publicado em 2021 e contrariando o do CRIRES+ (88 ± 13, de 2024) — o que importa porque a proporção entre os isótopos do carbono é uma pista, ainda ambígua, de como e onde o planeta juntou seu material no disco em que nasceu.

Formulação cautelosa obrigatória (ficha e resumo do artigo): a razão isotópica e a razão C/O são "traçadores complementares" da formação, mas são influenciadas por formação de nuvens, fracionamento isotópico e evolução da atmosfera; a razão NÃO "revela onde o planeta nasceu" sem essas ressalvas.

Leitura do "abaixo da solar": razão ¹²C/¹³C MENOR significa proporcionalmente MAIS carbono-13. Em YSES 1 b, cerca de uma em cada 40 moléculas de CO carrega carbono-13; no Sistema Solar, cerca de uma em cada 90 (cálculo da redação: razão 39 → fração δ¹³CO ≈ 10^−1,60 ≈ 0,025, ou 2,5%; razão 89 → fração ≈ 1/90 ≈ 1,1%). O enriquecimento em ¹³C é de cerca de 2,3 vezes em relação ao Sistema Solar (89/39 ≈ 2,3, cálculo da redação) e de cerca de 1,7 vez em relação à estrela (66/39 ≈ 1,7, cálculo da redação).

---

## 2. Inventário de dados (na ordem do artigo; página do PDF entre colchetes)

### 2.1 Cabeçalho, autoria e afiliações [p. 1]

- Título: "Sub-Solar ¹²CO/¹³CO ratio detected in the atmosphere of YSES 1 b with GRAVITY at VLTI".
- 13 autores, nesta ordem: S. Spezzano (1), P. E. Cubillos (2, 3), P. Caselli (1), L. Carone (2), J. Kammerer (4), Ch. Helling (2), G. Bourdarot (1), H. A. Bunn (1), F. Eisenhauer (1), K. Kravchenko (1), S. Lacour (5), O. Sipilä (1), P. Woitke (2).
  - O PDF dá só iniciais. O registro de submissão do arXiv diz "From: Silvia Spezzano" (prenome da primeira autora confirmado). Prenomes dos demais: não constam da fonte; não usar sem confirmação.
- Afiliações:
  1. Max-Planck-Institut für Extraterrestrische Physik (MPE), Giessenbachstrasse 1, 85748 Garching, Alemanha.
  2. Space Research Institute, Austrian Academy of Sciences, Schmiedlstrasse 6, A-8042 Graz, Áustria.
  3. INAF – Osservatorio Astrofisico di Torino, Via Osservatorio 20, 10025 Pino Torinese, Itália.
  4. European Southern Observatory (ESO), Karl-Schwarzschild-Str. 2, 85748 Garching, Alemanha.
  5. Laboratoire d'Instrumentation et de Recherche en Astrophysique (LIRA), Observatoire de Paris, PSL University, CNRS, Sorbonne Université, Université Paris Cité, 5 place Jules Janssen, 92195 Meudon, França.
- Palavras-chave: planets and satellites: atmospheres – composition – formation – gaseous planets.
- Agradecimentos [p. 7]: a um parecerista anônimo; apoio da Sociedade Max Planck; S. Lacour agradece à Agence Nationale de la Recherche francesa (ANR-21-CE31-0017, ExoVLTI).

### 2.2 Resumo [p. 1]

- Contexto: "a química tem o potencial de desvendar a diversidade dos exoplanetas" ligando composições observadas às condições físicas e químicas de formação e evolução em discos protoplanetários; detecções recentes de isotopólogos raros em atmosferas de exoplanetas oferecem um diagnóstico novo, usado há muito tempo para estudar regiões de formação estelar.
- Objetivo: medir a razão ¹²CO/¹³CO na atmosfera do planeta gigante jovem YSES 1 b, que orbita um análogo solar jovem.
- Métodos: GRAVITY com os quatro telescópios de 8,2 m do VLTI; espectro na banda K "com alta resolução (R = 4000)" (ver inconsistência na seção 4); caracterização com o código Pyrat Bay, que usa amostragem aninhada bayesiana (*Bayesian nested sampling*).
- Resultados: detecção de ¹³CO; razão ¹²CO/¹³CO "abaixo da solar" de 39 (+7/−6), compatível com medidas anteriores do SINFONI em resolução parecida, incompatível com resultados do CRIRES+ em resolução mais alta (R = 100 000).
- Conclusões: C/O e ¹²C/¹³C atmosféricos são traçadores complementares da formação de gigantes, com pistas sobre a contribuição relativa de gás e sólidos, a composição química do disco natal e a história de formação e migração. Esses observáveis são influenciados por vários processos (formação de nuvens, fracionamento isotópico, evolução atmosférica); o potencial diagnóstico completo exige combinar observações com modelos químicos que acompanhem a evolução isotópica e molecular desde as regiões de formação estelar até as atmosferas. A razão abaixo da solar medida com SINFONI e GRAVITY "aponta para uma composição isotópica do carbono que destaca a necessidade de considerar o ambiente químico e a história de formação de planetas que se formam a grandes separações orbitais".
- Diferença menor entre versões do resumo: no PDF, a última frase diz "measured for YSES 1 b with SINFONI and GRAVITY"; na página do arXiv e no post do Astrobiology.com, sem "with SINFONI and GRAVITY".

### 2.3 Introdução [pp. 1–3]

- Moléculas existem em todas as etapas da formação de estrelas e planetas, das nuvens moleculares às atmosferas planetárias; abundâncias e razões de abundância servem para estudar química e evolução física; transições moleculares medem temperatura e cinemática do gás [p. 1].
- Fracionamento isotópico: "conjunto de processos químicos que distribui os isótopos estáveis menos abundantes de um elemento nas moléculas"; o resultado é a variação da razão isotópica nas moléculas em relação às abundâncias elementares cósmicas (ex.: D/H ∼ 10⁻⁵, Linsky 2003) e aos valores do Sistema Solar (ex.: ¹²C/¹³C ∼ 89, Clayton & Nittler 2004) [p. 1].
- Variações podem ser enormes, como no fracionamento do deutério (Crapsi et al. 2005, 2007): D/H em moléculas chega a 20% em núcleos de nuvens moleculares [p. 1].
- A herança de material é bem traçada pelo fracionamento do deutério (Ceccarelli et al. 2014). O enriquecimento em isótopos pesados vem de diferenças de energia de ponto zero entre isotopólogos leves e pesados; por isso é eficaz em baixas temperaturas (Roueff et al. 2015; Walmsley et al. 2004) e ligado à formação em condições frias do meio interestelar. Também pode ser causado por autoblindagem seletiva por isótopo (*isotope selective self-shielding*; Nomura et al. 2023) [p. 1].
- Abordagem combinada de observação e modelagem estudou a herança na formação estelar (Cleeves et al. 2014). Observações de orto- e para-H₂D⁺ permitiram derivar a idade de um núcleo de nuvem que forma uma estrela tipo Sol (Brünken et al. 2014). Água e seus isotopólogos deuterados mostraram que fração substancial da água do Sistema Solar foi herdada do núcleo pré-estelar onde o Sol se formou (Cleeves et al. 2014). Metanol (CH₃OH) também teve a herança traçada pela deuteração em regiões de formação estelar e em cometas (Drozdovskaya et al. 2022; Lin et al. 2023; Spezzano et al. 2026) [p. 2].
- Deutério em planetas extrassolares segue "largamente não restringido"; a primeira evidência de HDO (água semipesada) numa atmosfera de exoplaneta foi relatada por Gruebel et al. 2026 no Júpiter quente WASP-39 b (na lista de referências: arXiv e-prints, arXiv:2607.19579 — preprint) [p. 2].
- ¹³CO já observado num "super-Júpiter jovem em acreção" (Zhang et al. 2021, 2024 — é o próprio YSES 1 b) e num Júpiter quente (Line et al. 2021). Em Zhang et al. (2021) e Line et al. (2021), ¹²CO/¹³CO ∼ 30, bem abaixo do meio interestelar local (68, Milam et al. 2005) e do Sistema Solar (89, Clayton & Nittler 2004) [p. 2].
- Variações locais de ¹²C/¹³C (em relação a 68) em regiões de formação estelar dependem das propriedades do gás, do ambiente e da molécula. Magalhães et al. (2018): ¹²C/¹³C = 45 em HCN no núcleo sem estrelas L1498. Jensen et al. (2024): razões de 20–30 em HCN numa amostra de núcleos sem estrelas e pré-estelares. Modelos (Colzi et al. 2020; Loison et al. 2020): a razão varia muito no tempo e depende da taxa local de ionização por raios cósmicos. Razões baixas também em moléculas maiores (CH₃CN e CH₃OH) em protoestrelas jovens (Hsieh et al. 2025; Busch et al. 2025), sugerindo herança das variações. Em discos protoplanetários: variações previstas (Visser et al. 2018) e observadas para CO (Yoshida et al. 2022, disco de TW Hya, variação de mais de um fator 4) [p. 2].
- Histórico do YSES 1 b: primeira detecção da razão com SINFONI (R = 4500; Zhang et al. 2021); reavaliada com CRIRES+ (R = 100 000) para ∼88 (Zhang et al. 2024), compatível com o Sistema Solar [p. 2].
- β Pictoris b (super-Júpiter): CRIRES+ e GRAVITY+ (R = 4000) deram valores compatíveis entre si e com o Sistema Solar (von Stauffenberg et al. 2026; González Picos et al. 2026) [p. 2].
- HR 8799: Ruffio et al. (2026) usaram o JWST para medir ¹²CO/¹³CO em "três gigantes gasosos que orbitam a mesma estrela" e obtiveram ∼30, ∼60 e ∼100 [p. 2].
- Dificuldade: linhas de ¹³CO são fracas e muitas vezes mascaradas pelas linhas dominantes de ¹²CO; diferenças de qualidade de dados (alta vs. baixa resolução, cobertura larga vs. estreita) e escolhas de modelagem podem gerar incertezas e sistemáticos substanciais; "é preciso cautela"; ampliar a amostra estatística é crítico [p. 2].
- Espectros moleculares informam formação e evolução (Madhusudhan 2019); ligar discos a atmosferas é crucial para entender a formação de planetas, a formação da Terra e "a disponibilidade de ingredientes que podem tornar um planeta 'habitável'". Conhecimento das abundâncias químicas de exoplanetas ainda é "relativamente pobre"; não há levantamento uniforme [p. 2].
- C/O: previsto para apontar onde o planeta se formou no disco (Öberg et al. 2011; Helling et al. 2014; GRAVITY Collaboration et al. 2020a). Revisões (Hoch et al. 2023; Khorshid et al. 2023): usar C/O como traçador evolutivo não é direto, é enviesado pela técnica e pela resolução; a única característica que se correlaciona com C/O é a massa do planeta (Figura 12 de Hoch et al. 2023). Fracionamento isotópico, junto com C/O, pode traçar a evolução do material em discos e revelar processos químicos na atmosfera — herança do disco vs. processos atmosféricos [p. 2].
- Ângulo astrobiológico [p. 2]: fracionamento isotópico foi proposto como um dos sinais de vida mais fortes teoricamente detectáveis numa atmosfera (Neveu et al. 2018). Vida primitiva na Terra pode ser inferida por ¹²C/¹³C (Rothschild & Desmarais 1989); a razão é afetada por metabolismo (fotossíntese, quimiossíntese; Mackenzie & Lerman 2006) e por processos geofísicos/químicos (desgaseificação de magma basáltico, Mattey 1991; troca química no disco protoplanetário, Woods & Willacy 2009). Glidden et al. (2022) concluíram que medições nas próximas décadas não conseguirão detectar fracionamento mediado biologicamente. Mesmo assim, entender o fracionamento do carbono é ferramenta-chave (Bergin et al. 2026) e ajudará "no futuro distante" quando for possível observar fracionamento biológico.
- Carbono em atmosferas ricas em oxigênio pode participar de química cinética/fotoquímica (Bilger et al. 2013; Bangera et al. 2025), abrindo caminhos para moléculas complexas (Rimmer & Helling 2016; Barth et al. 2021). Helling et al. (2020) propuseram dois conjuntos de partículas de nuvem: névoas de hidrocarbonetos e partículas minerais. Exoplanetas mornos levemente ricos em carbono formariam nuvens com fração substancial de carbono (Helling et al. 2017), com enorme efeito de opacidade, como nas estrelas AGB ricas em carbono (Fleischer et al. 1991; Woitke 2001) [p. 2].
- O sistema [p. 3]:
  - YSES 1 b: planeta gigante jovem, fotografado diretamente; juventude e luminosidade relativamente alta favorecem espectroscopia de alto sinal-ruído.
  - YSES 1: "análogo do Sol jovem (17 milhões de anos)", distância 94,2 ± 0,1 pc (Gaia Collaboration et al. 2021; Kammerer et al. 2025).
  - Dois companheiros subestelares, YSES 1 b e c (Bohn et al. 2020a,b), a distâncias projetadas de 160 au e 320 au, massas estimadas de 14 ± 3 MJup e 6 ± 1 MJup, respectivamente.
  - Mais adiante [p. 6]: análise do levantamento THYME (TESS Hunt for Young and Maturing Exoplanets) indica que YSES 1 provavelmente pertence à associação MELANGE-4, de 27 milhões de anos (Wood et al. 2023), e não à população mais jovem de Lower Centaurus-Crux; a idade maior implica massa significativamente maior: 21,8 ± 3 MJup.
  - Separação angular do companheiro em relação à estrela: ∼1,7″ [p. 3].
- Conversões (cálculo da redação, não estão no PDF): 94,2 pc ≈ 307 anos-luz; 160 au ≈ 5,3 vezes a distância de Netuno ao Sol (30,1 au) e ≈ 31 vezes a de Júpiter (5,2 au); 320 au ≈ o dobro.

### 2.4 Observações [p. 3; Tabela 1, p. 4]

- YSES 1 b observado em maio e junho de 2024 com o GRAVITY (GRAVITY Collaboration et al. 2017) no VLTI, Observatório do Paranal do ESO, Chile.
- Programa 113.26QU.001 (pesquisadora principal: S. Spezzano). Modo de campo duplo fora do eixo (*dual-field off-axis*), estratégia de GRAVITY Collaboration et al. (2020b). Modo fora do eixo obrigatório porque o companheiro está a ∼1,7″ da estrela, longe demais para o modo no eixo com os Unit Telescopes (UTs).
- Calibração de astrometria e espectro: binária bem conhecida HD 123227 (Nowak et al. 2024), observada antes ou depois de YSES 1 b. Astrometria de YSES 1 b publicada à parte (Roberts et al. 2025). Espectros extraídos na posição do planeta e somados (*co-added*) como em Kammerer et al. (2025).
- Redução: scripts oficiais ESO Reflex, pipeline GRAVITY do ESO versão 1.6.4b1; script Python run_gravi_astrored_astrometry das ferramentas do consórcio (gravi_tools, no GitLab do Observatório de Paris); procedimento do Apêndice A de GRAVITY Collaboration et al. (2020b). Espectro de contraste convertido em fluxo com modelos da estrela YSES 1 e da binária HD 123227 (Apêndice C de Kammerer et al. 2025).
- Tabela 1 (todas as noites em modo fora do eixo, R = 4000; Nexp/Nf/Tf = exposições / quadros por exposição / tempo por quadro em segundos):

  | Data | Nexp/Nf/Tf | Massa de ar | τ₀ [ms] | Seeing [″] |
  |---|---|---|---|---|
  | 2024-05-30 | 6/4/100 | 1,32–1,37 | 3,60–4,70 | 0,62–0,96 |
  | 2024-05-31 | 2/4/100 | 1,34–1,35 | 3,72–4,24 | 0,58–0,70 |
  | 2024-06-23 | 6/4/100 | 1,31–1,36 | ∼2,26 (b) | ∼2,10 (b) |
  | 2024-06-24 | 4/4/100 | 1,31–1,32 | 2,01–2,50 | 0,69–0,85 |
  | 2024-06-25 | 6/4/100 | 1,31–1,34 | 1,98–3,07 | 0,59–0,82 |
  | 2024-06-30 | 12/4/100 | 1,32–1,50 | 3,74–6,96 | 0,56–0,80 |

  Nota (b): problema no DIMM (Differential Image Motion Monitor) na noite de 23 de junho deixou as medidas incertas.
- Cálculo da redação (não está no PDF): seis noites; 36 exposições × 4 quadros × 100 s = 14 400 s, ou 4 horas de integração somadas.

### 2.5 Análise — modelagem atmosférica (*retrieval*) [pp. 3–4]

- Código: Pyrat Bay, de código aberto (Cubillos & Blecic 2021; Cubillos et al. 2026). Modela propriedades globais e atmosféricas; gera o espectro de fluxo do hemisfério diurno integrado com transferência radiativa plano-paralela; amostragem bayesiana do posterior por amostragem aninhada (Skilling 2004, 2006).
- Perfis de temperatura paramétricos (Madhusudhan & Seager 2009); equilíbrio termoquímico e hidrostático. Distância adotada para o fluxo: 94,2 pc (Zhang et al. 2024).
- Atmosfera amostrada de 100 a 10⁻⁸ bar, em 61 camadas. Abundâncias em equilíbrio termoquímico calculadas com o pacote chemcat (Cubillos et al. 2026), com espécies neutras e carregadas portadoras de H, He, C, O, N, Na, K, S, Si, Mg, Fe, Ti, V e Cl. Composição elementar: abundâncias solares escaladas (Asplund et al. 2021), parametrizadas pela metalicidade [M/H] e pela razão C/O.
- Opacidades: espalhamento Rayleigh de H₂ e He (Kurucz 1970); absorção induzida por colisão H₂–H₂ e H₂–He (Borysow et al. 1988; Borysow & Frommhold 1989; Borysow et al. 1989, 2001; Borysow 2002; Jørgensen et al. 2000); absorção molecular linha a linha de CO (Li et al. 2015) e H₂O (Polyansky et al. 2018). Testadas também CO₂ (Rothman et al. 2010), CH₄ (Hargreaves et al. 2015), H₂S (Chubb et al. 2018) e NH₃ (Coles et al. 2019; Yurchenko et al. 2024): sem impacto significativo.
- Nuvens: camada de topo cinza (independente do comprimento de onda) onde a atmosfera fica opaca; parâmetros: pressão do topo da nuvem (p_cl) e fração de cobertura (ϕ_patchy), que divide o modelo entre atmosfera limpa e nublada (Line & Parmentier 2016).
- Resolução de amostragem das opacidades e da transferência radiativa: R = 100 000; o espectro sintético é convoluído com um núcleo gaussiano para R = 4000, deslocado por efeito Doppler pela velocidade radial do sistema e interpolado nos comprimentos de onda observados. Teste a R = 500 000: sem diferenças importantes.

### 2.6 Modelagem da razão isotópica [pp. 3–4]

- Nova funcionalidade no Pyrat Bay para buscar razões ¹²CO/¹³CO não terrestres: extrai isótopos individuais de listas de linhas (Exomol ou HITRAN; Tennyson et al. 2024; Gordon et al. 2026); "ao contrário do que se costuma supor", as seções de choque de saída não são ponderadas pelas razões isotópicas terrestres.
- Parâmetros livres de fração isotópica: valores numéricos (ex.: log δ¹³CO = −1,9) ou "preenchimento" para o isótopo mais abundante (ex.: δ¹²CO = 1 − δ¹³CO − δC¹⁸O). Definição (nota de rodapé, p. 4): δ¹³CO = ¹³CO / (¹³CO + ¹²CO).
- Conversão útil (cálculo da redação): ¹²CO/¹³CO = (1 − δ)/δ; valor terrestre 89 → log δ ≈ −1,95 (é a linha "Earth" das figuras).

### 2.7 Retrievals de YSES 1 b — configuração e resultados [pp. 4–6; Tabelas 2 e 3, pp. 8 e 10]

- Configuração básica: até 14 parâmetros astrofísicos livres — seis do perfil de temperatura, um de deslocamento Doppler (velocidade radial), dois de massa e raio (Mp, Rp), dois de composição ([M/H], C/O), um de fração isotópica de ¹³CO, dois de nuvem (p_cl, ϕ_patchy). Priors uniformes, exceto a massa: gaussiana de 14 ± 3 MJup (Bohn et al. 2020b). Mais um parâmetro instrumental de inflação de erro (σ′ᵢ = S σᵢ).
- Amostragem: pacote mc3 (Cubillos et al. 2017), algoritmo MultiNest (via pymultinest; Feroz et al. 2009; Buchner et al. 2014), 1000 pontos vivos (*live points*).
- Dados: os do GRAVITY e o espectro público do SINFONI de Zhang et al. (2021). Vantagens declaradas: validar o novo esquema isotópico; comparar estatisticamente os dois instrumentos, com bandas sobrepostas e poderes de resolução parecidos; explorar variabilidade temporal entre observações separadas por 5 anos.
- Discrepância de nível de fluxo entre GRAVITY e SINFONI (visível na figura do espectro): a calibração fotométrica dos espectros fora do eixo do GRAVITY sofre sistemáticos (perdas na injeção nas fibras, mudança de condições entre ciência e calibração, modelagem dos espectros do calibrador; Kammerer et al. 2025). O fluxo do GRAVITY foi multiplicado por um fator constante de 1,53 para igualar o do SINFONI antes da análise.
- SINFONI sozinho: concorda com Zhang et al. (2021) — espectro dominado por absorção de H₂O e CO, composição solar com C/O = 0,5, estrutura térmica não invertida; fração isotópica log δ¹³CO = −1,61 ± 0,08 (¹²CO/¹³CO = 40 +8/−7), reproduzindo Zhang et al. (2021) dentro de 1σ.
- GRAVITY sozinho: detecção independente de log δ¹³CO = −1,44 ± 0,20 (¹²CO/¹³CO = 26 +16/−10), compatível dentro das barras de 90% de confiança com Zhang et al. (2021), abaixo da solar. Demais propriedades qualitativamente compatíveis com o SINFONI, mas com metalicidade e C/O maiores e temperaturas menores.
- Raios: GRAVITY e SINFONI (ajustes independentes) diferem em 0,42 ± 0,07 RJup, "discordância de cerca de 25%"; "não é fisicamente plausível", mas surge da degenerescência entre área emissora (proporcional ao raio) e intensidade (dependente da atmosfera) ao modelar fluxos absolutos de uma fonte pontual. Raios precisos de planetas jovens são necessários para restringir modelos evolutivos, sobretudo com nuvens (Poser & Redmer 2024).
- Ajustes conjuntos GRAVITY–SINFONI: compartilham parâmetros que não deveriam mudar de época para época (Mp, Rp, ¹³CO); escala de erro, perfil de temperatura e cobertura de nuvens independentes; composição ([M/H], C/O) testada compartilhada e independente.
- Qualidade dos ajustes: todas as configurações deram ajustes adequados; inflação de erro desprezível para o SINFONI e fator de escala de ∼13% para o GRAVITY, compatível com o χ² reduzido de 1,12 sem parâmetros de escala. Fração de nuvens irregulares com impacto desprezível e pouco restrita; discussão segue com modelos sem ϕ_patchy.
- Frase-chave: "Independentemente da configuração, os dois instrumentos apontam para uma razão isotópica de ¹³CO consistentemente abaixo da solar."
- Resultado principal (ajuste com abundâncias conjuntas): log δ¹³CO = −1,60 ± 0,07 → ¹²CO/¹³CO = 39 (+7/−6).
- Comparação bayesiana de modelos (evidências E da amostragem aninhada): detecção "decisiva" de ¹³CO, Δ ln E = 23,2 em relação a um modelo sem absorção de ¹³CO. Em relação a um modelo com ¹³CO/¹²CO fixo no valor terrestre: Δ ln E = 1,85 a favor do enriquecimento em ¹³CO, evidência "positiva a substancial" (Raftery 1995; Thorngren et al. 2026). Cálculo da redação: fatores de Bayes ≈ e^23,2 ≈ 10¹⁰ e e^1,85 ≈ 6. ATENÇÃO: contra o valor terrestre a evidência é bem mais modesta que contra a ausência de ¹³CO; não confundir as duas comparações.
- Composição no ajuste conjunto: metalicidade compatível com a solar e C/O "ligeiramente abaixo da solar". Valores da Tabela 2/Tabela 3 (prior de Bohn): [M/H] = 0,005 (+0,037/−0,038), C/O = 0,492 ± 0,011, Mp = 15,6 ± 1,5 MJup, Rp = 1,799 (+0,017/−0,016) RJup.
- C/O com composição independente: GRAVITY 0,54 ± 0,02 vs. SINFONI 0,49 ± 0,01 (diferença de 1,6σ) — mais CO em relação a H₂O, linhas de CO mais fortes no espectro do GRAVITY. Pode refletir sistemáticos instrumentais ou variabilidade atmosférica real por nuvens que afetam as abundâncias de modo diferente em cada época (Helling 2019; Helling et al. 2023). Observações do CRIRES+ de 2023 sugerem outro C/O: 0,57 ± 0,01 (Zhang et al. 2024).
- Nuvens e C/O: em regiões que formam nuvens de silicatos ricos em oxigênio, o C/O global pode subir até 0,2 (Helling et al. 2019); variações na localização das regiões de nuvens causam flutuações de C/O; se as observações vêm de regiões de formação de nuvens, o C/O total incluindo o oxigênio preso nas nuvens pode ser ainda menor que o medido.
- "Retrievals atmosféricos são frequentemente afligidos por degenerescências severas"; separar as hipóteses exigirá observações repetidas com o mesmo instrumento em épocas diferentes.
- Química livre (*free chemistry*, razões de mistura como parâmetros diretos): posteriores compatíveis com os de equilíbrio químico (Tabela 2: log VMR_H₂O = −3,409 ± 0,036/0,037; log VMR_CO = −3,360 +0,047/−0,046; log δ¹³CO = −1,595 +0,070/−0,076).
- Correlação cruzada (Apêndice A, Fig. A.1): recupera o sinal de ¹³CO com a força prevista para o SINFONI, mas não é restritiva para o GRAVITY; em resolução média a correlação cruzada tem poder bem menor que o retrieval completo.
- Teste de massa (prior de Wood et al. 2023, N(21,8; 3,0) MJup) [p. 6; Tabela 3]: os posteriores de massa seguem os priors (Bohn: 15,6 ± 1,5; Wood: 22,3 ± 2,0 MJup — ou seja, o espectro não mede a massa); impacto desprezível em raio (1,799 vs. 1,793 RJup), C/O (0,492 vs. 0,485) e δ¹³CO (−1,598 vs. −1,573); só a metalicidade muda, para levemente supersolar com o prior maior (0,005 vs. 0,117; diferença de 2σ); estrutura térmica e nuvens compatíveis em 1σ.
- Escala de erro (Tabela 3): log Sσ = 0,056 ± 0,006 para o GRAVITY (≈ 14%, cálculo da redação) e 0,002 (+0,002/−0,001) para o SINFONI.

Tabela 2 — valores principais por configuração (GRAVITY | SINFONI; um só valor quando compartilhado) [p. 8]:

| Parâmetro (prior) | Conjunto, nuvens irregulares | Conjunto, nublado | Conjunto Mp, Rp, δ¹³CO | Conjunto, química livre | Independentes |
|---|---|---|---|---|---|
| RV km/s (U −30, 30) | 21,7 ±1,1 \| −0,74 +0,53/−0,50 | 21,8 ±1,1 \| −0,72 ±0,48 | 21,7 ±1,1 \| −0,69 ±0,52 | 21,8 +1,1/−1,2 \| −0,73 +0,52/−0,50 | 21,4 ±1,3 \| −0,77 +0,45/−0,47 |
| T₀ K (U 400, 2000) | 905,4 \| 1730,3 | 973,4 \| 1729,6 | 1263,4 \| 1666,0 | 902,3 \| 1735,5 | 1436,2 \| 1624,3 |
| Mp MJup (N 14, 3) | 16,0 +1,6/−1,7 | 15,6 ±1,5 | 17,2 +1,5/−1,7 | 15,9 ±1,6 | 15,4 +1,9/−2,2 \| 15,4 +1,2/−1,4 |
| Rp RJup (U 1,0, 3,5) | 1,796 | 1,799 | 1,835 | 1,797 | 2,200 +0,071/−0,063 \| 1,778 +0,021/−0,019 |
| [M/H] (U −2, 2,5) | 0,021 | 0,005 | 0,045 \| 0,092 | — | 0,37 +0,12/−0,10 \| 0,045 |
| C/O (U 0,01, 0,95) | 0,494 | 0,492 | 0,538 \| 0,493 | — | 0,676 ±0,030 \| 0,499 |
| log δ¹³CO (U −3, −0,3) | −1,597 (impresso na linha de H₂O; ver seção 4) | −1,598 (idem) | −1,567 +0,067/−0,073 | −1,595 +0,070/−0,076 | −1,44 +0,18/−0,20 \| −1,613 +0,069/−0,077 |
| log p_cl bar (U −5, 2) | 0,90 \| 1,04 | 0,98 \| 1,11 | 1,06 \| 1,05 | 0,97 \| 1,03 | 1,00 \| 1,05 |
| ϕ_patchy (U 0, 1) | 0,49 \| 0,49 | — | — | — | — |

- Nota da Tabela 2: valores = mediana do posterior marginal e limites do intervalo de credibilidade central de 68% (Andrae 2010).
- RV: o GRAVITY dá ∼21,7 km/s e o SINFONI ∼−0,7 km/s; o artigo não comenta a diferença (provavelmente referenciais de calibração distintos, mas isso NÃO está na fonte — não interpretar na matéria).
- Perfis de temperatura (figuras): de cerca de 1000–1800 K nas camadas altas a cerca de 2700–3500 K perto de 10 bar, conforme a configuração (leitura aproximada dos gráficos; o artigo não dá temperatura efetiva).

### 2.8 Discussão [pp. 6–7]

- Todas as razões da Seção 3 são "substancialmente menores" que o valor canônico global do Sistema Solar, 89. Clayton & Nittler (2004) não dão incerteza; os autores adotam ± 1 seguindo Milam et al. (2005). Em relação a essa referência, as medidas mostram "enriquecimento significativo em ¹³C".
- Robustez: mesma metodologia em dois conjuntos independentes, separados por cerca de cinco anos, com instrumentos diferentes de resoluções comparáveis (R = 4500 SINFONI, R = 4000 GRAVITY). Dois propósitos: reproduzir Zhang et al. (2021) com os dados do SINFONI; investigar variabilidade em cinco anos. Resultado: reprodutibilidade da análise e estabilidade das feições espectrais em escalas de vários anos.
- Zhang et al. (2024), CRIRES+: confirmaram ¹³CO com alta significância, mas razão bem maior, 88 ± 13, compatível com o Sistema Solar e com a composição isotópica da estrela (66 ± 5). Reanalisaram o SINFONI com seu método atualizado: a diferença não vinha da metodologia (o SINFONI continuou favorecendo razão baixa), e sim de diferenças nas feições de absorção de ¹³CO — o espectro do SINFONI mostra assinatura de ¹³CO mais forte que o do CRIRES+. Discutiram efeitos instrumentais ou dependentes dos dados; a origem "permaneceu sem solução".
- Este trabalho é teste independente: GRAVITY, cerca de cinco anos depois do SINFONI, recupera razão compatível com a do SINFONI; a concordância, apesar de instrumento e época diferentes, "sustenta a robustez da razão ¹²CO/¹³CO baixa"; e indica ausência de variabilidade significativa na composição isotópica nessa escala de tempo.
- Variabilidade em outro planeta fotografado: von Stauffenberg et al. (2026) relataram variabilidade de fluxo tentativa em β Pictoris b durante sequência de ∼7 horas com GRAVITY+, amplitude de ≈ 1,4 (+0,6/−0,7) %, possivelmente modulação rotacional por inomogeneidades (nuvens, variações químicas); sem evidência de variação na razão ¹²CO/¹³CO.

### 2.9 Resumo e conclusões [p. 7]

- Detecção de ¹³CO com GRAVITY a R = 4000; razão ∼39, compatível com SINFONI (R = 4500, Zhang et al. 2021), incompatível com CRIRES+ (R = 100 000); menor que o valor estelar de 66 ± 5 (Zhang et al. 2024).
- Cobertura espectral: o CRIRES+ de Zhang et al. (2024) cobriu 2,064–2,472 µm (∼0,4 µm) em cinco ordens espectrais, mas só ∼0,20 µm efetivos desse intervalo; o GRAVITY cobre a banda K inteira, de 1,98 a 2,4 µm. Alta resolução separa linhas individuais, mas cobertura estreita pode afetar a avaliação da mistura de linhas (*line blending*) com componentes principais (CH₄, H₂O). O efeito combinado de cobertura e resolução sobre ¹²CO/¹³CO "deve ser explorado em estudos futuros".
- C/O e ¹²C/¹³C como traçadores complementares (Helling et al. 2014; Bergin et al. 2026). C/O reflete sobretudo a contribuição relativa de gás e sólidos acretados, mas o valor observável é afetado por nuvens de modo não homogêneo no globo (Helling et al. 2016, 2019, 2020, 2021). Planetas que se formam além das linhas de neve de voláteis e acretam muitos sólidos gelados devem ter C/O diferente do da estrela; planetas dominados por acreção de gás podem manter C/O estelar. Interpretação degenerada: depende do local de formação, do momento da acreção de gás e planetesimais, da migração, da evolução atmosférica e, "mais proeminentemente", das nuvens no momento da observação.
- ¹²C/¹³C traça a composição isotópica do reservatório de carbono incorporado e visível na atmosfera. Razões baixas em relação ao meio interestelar são compatíveis com enriquecimento em material com ¹³C produzido por química seletiva por isótopo. A ligação com o local de formação "permanece incerta" porque fracionamento, mistura radial e contribuições relativas de gás e sólidos podem modificar a assinatura original do disco. Interpretação exige acoplar medidas a modelos de química de disco, migração e nuvens (Helling et al. 2014); modelagem química do fracionamento do carbono, das regiões de formação estelar às atmosferas, será crucial.
- Nuvens aumentam o C/O ao incorporar oxigênio em silicatos como Mg₂SiO₄ (Helling et al. 2014). "A química do fracionamento do carbono oferece uma visão nova da formação de planetas." A composição química da atmosfera é complementar aos parâmetros globais porque se relaciona com os blocos construtores no disco (planetesimais, seixos — *pebbles* — ou gás). Sinergia entre observações e modelos estabelecerá abundâncias e razões isotópicas como ferramentas robustas.

### 2.10 Apêndice A — correlação cruzada [p. 11]

- Correlação cruzada dos resíduos (espectro observado menos o melhor modelo sem ¹³CO) com o molde de ¹³CO para os dois instrumentos. A função de correlação cruzada (CCF) "não discorda" do retrieval, mas é "muito menos convincente": em resolução média (R ∼ 4000), as linhas individuais não são resolvidas, a resposta é mais rasa, menos restritiva e "puramente qualitativa"; em alta resolução (ex.: R = 100 000) a CCF é mais aguda.
- ¹²CO (usado como teste): pico em 0 km/s nos dois instrumentos, como previsto pela autocorrelação — modelo e dados no mesmo referencial de velocidade. ¹³CO: só marginalmente visível; no SINFONI, pico em 0 km/s com aproximadamente a altura prevista, mas com picos de ruído de amplitude comparável; no GRAVITY, ruído grande demais para identificar o pico.
- Fatores de escala do molde (1 = ajuste perfeito): ¹³CO 0,62 ± 0,24 (SINFONI) e 0,85 ± 0,87 (GRAVITY); ¹²CO 1,07 ± 0,05 (SINFONI) e 0,77 ± 0,17 (GRAVITY).

---

## 3. Citações possíveis (originais em inglês, escritas pelos autores no artigo)

1. "Chemistry has the potential to unravel the diversity of exoplanets by linking their observed compositions to the physical and chemical conditions under which they formed and evolved within protoplanetary disks." [p. 1, resumo]
2. "We detect ¹³CO in the atmosphere of YSES 1 b and retrieved a sub-Solar ¹²CO/¹³CO ratio of 39+7−6." [p. 1, resumo]
3. "The ¹²CO/¹³CO ratio in exoplanetary atmospheres is still poorly constrained and understood." [p. 2]
4. "Detecting ¹³CO and reliably deriving the ¹²CO/¹³CO ratio in exoplanet atmospheres remains particularly challenging because ¹³CO lines are faint, and often masked by dominant ¹²CO lines." [p. 2]
5. "Therefore, caution is required when interpreting these ratios." [p. 2]
6. "Isotopic fractionation has been proposed to be among the strongest signs of life that theoretically can be detected in a planet's atmosphere." [p. 2]
7. "YSES 1 b offers the opportunity to investigate atmospheric chemistry and isotopic fractionation in a young, directly imaged giant planet." [p. 3]
8. "Regardless of the retrieval configuration, both instruments point to a ¹³CO isotopic ratio consistently sub-Solar." [p. 5]
9. "Atmospheric retrieval analyses are often afflicted by severe degeneracies." [p. 6]
10. "Relative to this reference value, our measurements show a significant enrichment in ¹³C compared with the bulk Solar System composition." [p. 6]
11. "The agreement between the SINFONI and GRAVITY results, despite differences in instrument and observing epoch, supports the robustness of the low ¹²CO/¹³CO ratio." [p. 6]
12. "While high spectral resolution resolves individual lines, narrow spectral coverage might have effects on the assessment of line blending due to main atmospheric components (such as CH₄ and H₂O)." [p. 7]
13. "However, the connection between atmospheric ¹²C/¹³C and formation location remains uncertain because isotope fractionation processes, radial mixing, and the relative contributions of gas and solids can modify the original disk signature." [p. 7]
14. "Carbon fractionation chemistry provides a novel view into planet formation." [p. 7]
15. "The synergy between observations and state-of-the-art chemical modelling will establish molecular abundance and isotopic ratios as robust astrophysical tools for understanding the origin and diversity of planetary systems." [p. 7]
16. "The cross-correlation function (CCF) does not disagree with the results of the retrieval, but it is much less convincing." [p. 11]
17. Sobre Zhang et al. 2024: "The authors discussed possible instrumental or data-dependent effects, while noting that the origin of the discrepancy remained unresolved." [p. 6]

---

## 4. Ressalvas, limitações e inconsistências

Declaradas pela fonte:
- Cautela ao interpretar razões isotópicas: dados de qualidade diferente (resolução, cobertura) e escolhas de modelagem geram incertezas e sistemáticos substanciais [p. 2].
- C/O e ¹²C/¹³C são afetados por formação de nuvens, fracionamento isotópico, mistura radial, contribuições de gás e sólidos, migração e evolução atmosférica; a ligação com o local de formação "permanece incerta" [pp. 1, 7].
- Calibração fotométrica do GRAVITY fora do eixo tem sistemáticos; fluxo reescalado por 1,53 [p. 4].
- Raios incompatíveis entre instrumentos (0,42 ± 0,07 RJup; "não é fisicamente plausível") por degenerescência área–intensidade [p. 5].
- Degenerescências severas nos retrievals; a diferença de C/O entre instrumentos pode ser sistemática ou variabilidade real; distinguir exige observações repetidas com o mesmo instrumento [pp. 5–6].
- A massa não é medida pelo espectro: o posterior segue o prior [p. 6].
- Contra o valor terrestre, a evidência bayesiana é só "positiva a substancial" (Δ ln E = 1,85) [p. 5].
- A correlação cruzada é "puramente qualitativa" em R ∼ 4000; o ¹³CO é só marginal no SINFONI e indetectável assim no GRAVITY [p. 11].
- A discrepância com o CRIRES+ não está resolvida; os autores sugerem que cobertura espectral estreita pode afetar a mistura de linhas, mas pedem estudos futuros [p. 7].
- O ¹³CO medido pelo GRAVITY sozinho tem incerteza grande (26 +16/−10); o valor de 39 vem do ajuste conjunto com o SINFONI.
- Biossinais isotópicos não serão detectáveis nas próximas décadas (Glidden et al. 2022, citado) [p. 2] — a matéria não deve sugerir que a medida tem relação com vida em YSES 1 b.

Inconsistências internas encontradas (registradas, não resolvidas):
- Resolução: o resumo chama R = 4000 de "high resolution"; o Apêndice A chama R ∼ 4000 de "medium resolution" e contrasta com R = 100 000. Na matéria, preferir "resolução média" ou "moderada" diante do CRIRES+, explicando o número.
- Tabela 2 [p. 8]: nas colunas "Joint-VMR patchy clouds" e "Joint-VMR cloudy", os valores −1,597 (+0,068/−0,074) e −1,598 (+0,066/−0,069) aparecem na linha "log VMR_H₂O", e a linha "log δ¹³CO" mostra "···" — pela ordem de grandeza (fração de água de 2,5% seria incompatível com a figura, que mostra ∼4 × 10⁻⁴) e pela Tabela 3, esses números são de δ¹³CO, deslocados de linha. Nas colunas de química livre, VMR de H₂O e de CO aparecem idênticos para GRAVITY e SINFONI (−3,409 e −3,360), provavelmente valor compartilhado impresso duas vezes.
- Pequenas diferenças entre números impressos nas figuras e nas tabelas: figura dos retrievals vs. Tabela 2 — ajuste conjunto [M/H] 0,020 vs. 0,021; C/O 0,494 +0,012/−0,012 vs. +0,011/−0,012; δ¹³CO −1,598 +0,068/−0,072 vs. −1,597 +0,068/−0,074; GRAVITY independente Rp 2,199 vs. 2,200, C/O 0,675 vs. 0,676, δ¹³CO −1,44 +0,19/−0,20 vs. +0,18/−0,20 (e ± 0,20 no texto); SINFONI independente δ¹³CO −1,613 +0,070/−0,075 vs. +0,069/−0,077, [M/H] da composição independente 0,093 vs. 0,092. Figura do teste de massa vs. Tabela 3 — Mp 15,5 vs. 15,6 (prior de Bohn), 22,3 +1,9/−1,9 vs. +2,0/−2,0 (Wood); δ¹³CO −1,597 vs. −1,598 e −1,572 vs. −1,573; [M/H] 0,005 +0,037/−0,039 vs. +0,037/−0,038. Na matéria, usar os números do texto e do resumo.
- C/O: o texto cita GRAVITY 0,54 ± 0,02 vs. SINFONI 0,49 ± 0,01, que são os da configuração "conjunto com composição independente"; no ajuste totalmente independente o GRAVITY dá C/O = 0,676 ± 0,030, valor que o texto não comenta.
- Massa: a massa de 21,8 ± 3 MJup é apresentada no texto como consequência da idade de 27 milhões de anos de Wood et al. (2023), e a Tabela 3 atribui o prior N(21,8; 3,0) a "Wood et al. (2023)"; o artigo não diz explicitamente quem fez a conversão de idade em massa.
- Lista de referências: "GRAVITY Collaboration, Nowak, M., Lacour, S., et al. 2020a" e "2020b" têm dados idênticos (A&A, 633, A110) — provável duplicação na lista; não confirmado qual trabalho seria o 2020a.
- HR 8799: o artigo fala em "três gigantes gasosos que orbitam a mesma estrela" medidos por Ruffio et al. (2026); o sistema tem quatro planetas gigantes conhecidos (CONTEXTO) — a matéria deve dizer "três dos planetas".
- Ficha de apuração diz que o PDF tem "3 figuras"; há 3 figuras numeradas no corpo e 1 no apêndice (Fig. A.1): 4 no total, todas extraídas.

O que NÃO está na fonte (não inventar): temperatura efetiva, luminosidade, gravidade superficial, período orbital, massa e tipo espectral da estrela, datas das observações do SINFONI, nome alternativo TYC 8998-760-1, constelação, distância em anos-luz, tempo total de exposição (só a Tabela 1, da qual a redação calculou 4 h).

---

## 5. Mapa de contexto

Antecedentes do sistema (CONTEXTO confirmado em fontes abertas nesta apuração):
- YSES 1 também é catalogada como TYC 8998-760-1 (confirmado no resumo de Zhang et al. 2024, arXiv:2409.16660, e no de Bohn et al. 2020b, arXiv:2007.10991).
- Bohn et al. 2020b (ApJ Letters 898, L16; arXiv:2007.10991): no âmbito do Young Suns Exoplanet Survey (YSES), detecção do segundo companheiro de massa planetária (c, 320 au, 6 ± 1 MJup, razão de massa q = 0,57 ± 0,10%) em torno da estrela tipo solar de 17 milhões de anos TYC 8998-760-1, no subgrupo Lower Centaurus Crux da associação Scorpius-Centaurus; com o companheiro de 14 ± 3 MJup a 160 au, é "o primeiro sistema multiplanetário fotografado diretamente em torno de um análogo solar jovem". Órbitas circulares são estáveis; excentricidades acima de 0,1 levariam a caos em escalas de bilhões de anos.
- Bohn et al. 2020a (MNRAS 492, 431): descoberta de YSES 1 b (citado no PDF; detalhes do instrumento — o SPHERE, no VLT — CONTEXTO de memória, não confirmado nesta apuração).
- Zhang et al. 2021 (Nature 595, 370; arXiv:2107.06297), "The ¹³CO-rich atmosphere of a young accreting super-Jupiter": ¹³CO em TYC 8998-760-1 b com significância > 6σ; ¹²CO/¹³CO = 31 (+17/−10) (90% de confiança); enriquecimento em ¹³C em relação ao padrão terrestre e ao meio interestelar local; os autores postularam, por estar a mais de 160 au (bem além da linha de neve do CO), que o planeta acretou fração significativa do carbono a partir de gelos enriquecidos em ¹³C por fracionamento. O resumo desse artigo também lembra que ¹²C/¹³C ≈ 89 no Sistema Solar e ≈ 68 no meio interestelar local, e cita os mecanismos: partição gelo/gás, troca iônica isotópica a baixa temperatura e fotodissociação seletiva. (O PDF atual diz só "∼30".)
- Zhang et al. 2024 (AJ 168, 246; arXiv:2409.16660), ESO SupJup Survey III, CRIRES+ (R ∼ 100 000) na banda K: confirmação do ¹³CO em YSES 1 b com 12,6σ; ¹²CO/¹³CO = 88 ± 13 (1σ), compatível com a estrela (66 ± 5); C/O = 0,57 ± 0,01, interpretado como formação por instabilidade gravitacional ou acreção de núcleo além da linha de gelo do CO; detecção de H₂O (7,3σ) e CO (5,7σ) em YSES 1 c, com C/O = 0,36 ± 0,15; v sen i de 5,34 ± 0,14 km/s para b e 11,3 ± 2,1 km/s para c, possivelmente por inclinações diferentes ou freio magnético pelo "disco circumplanetário de longa vida" de YSES 1 b.
- Hoch et al. 2025 (Nature 643, 938–942, 24 de julho de 2025; arXiv:2507.18861; DOI 10.1038/s41586-025-09174-w) — NÃO citado pelo PDF; confirmado no resumo do arXiv: com o JWST, primeiras observações diretas de nuvens de silicato na atmosfera de YSES-1 c (feição de absorção de 9–11 µm; piroxênio amorfo enriquecido em ferro, ou MgSiO₃ e Mg₂SiO₄ amorfos, partículas ≤ 0,1 µm a 1 milibar) e primeira emissão de silicato de um disco circumplanetário em torno de YSES-1 b (grãos submicrométricos de olivina, talvez de colisões de corpos em formação no disco). J. Kammerer é coautor desse trabalho e do atual. Útil para a matéria: nuvens de silicato no sistema reforçam a ressalva de que nuvens mexem no C/O; e o disco em torno de b mostra que o planeta ainda está "em obra".

Trabalhos anteriores citados pela fonte (autor e ano como na lista de referências):
- Razões e fracionamento em formação estelar: Caselli & Ceccarelli 2012; Nomura et al. 2023 (Protostars and Planets VII); Linsky 2003 (D/H ∼ 10⁻⁵); Clayton & Nittler 2004 (¹²C/¹³C ∼ 89); Milam et al. 2005 (68 no meio interestelar local); Crapsi et al. 2005, 2007; Ceccarelli et al. 2014; Roueff et al. 2015; Walmsley et al. 2004; Cleeves et al. 2014 (Science; herança da água); Brünken et al. 2014 (Nature; idade de núcleo por H₂D⁺); Drozdovskaya et al. 2022; Lin et al. 2023; Spezzano et al. 2026 (ACS Earth and Space Chemistry); Magalhães et al. 2018 (L1498, 45 em HCN); Jensen et al. 2024 (20–30 em HCN); Colzi et al. 2020; Loison et al. 2020; Hsieh et al. 2025; Busch et al. 2025; Visser et al. 2018; Yoshida et al. 2022 (TW Hya).
- Exoplanetas: Zhang et al. 2021 (Nature 595, 370); Zhang et al. 2024 (AJ 168, 246); Line et al. 2021 (Nature 598, 580; ¹³CO num Júpiter quente — CONTEXTO: o alvo desse trabalho é WASP-77A b, observado com o IGRINS no Gemini Sul; identificação da redação, não está no PDF); Gruebel et al. 2026 (HDO em WASP-39 b; arXiv:2607.19579); von Stauffenberg et al. 2026 (A&A 711, L2; β Pic b); González Picos et al. 2026 (A&A 711, A87; β Pic b); Ruffio et al. 2026 (Nature Astronomy 10, 511; HR 8799 com JWST); Madhusudhan 2019 (ARA&A); Öberg et al. 2011 (C/O e linhas de neve); Helling et al. 2014 (Life 4, 142); GRAVITY Collaboration 2017, 2020a,b; Hoch et al. 2023; Khorshid et al. 2023; Kammerer et al. 2025 (A&A 704, A318); Roberts et al. 2025 (AJ 170, 273; astrometria); Nowak et al. 2024 (HD 123227); Wood et al. 2023 (AJ 165, 85; MELANGE-4, 27 milhões de anos); Bohn et al. 2020a (MNRAS 492, 431), 2020b (ApJ 898, L16); Gaia Collaboration et al. 2021.
- Vida e isótopos: Neveu et al. 2018 (Astrobiology 18, 1375); Rothschild & Desmarais 1989; Mackenzie & Lerman 2006; Mattey 1991; Woods & Willacy 2009; Glidden et al. 2022 (ApJ 930, 62); Bergin et al. 2026 (ARA&A 64, 363).
- Nuvens e química: Helling 2019; Helling et al. 2016, 2017, 2019, 2020, 2021, 2023; Bilger et al. 2013; Bangera et al. 2025; Rimmer & Helling 2016; Barth et al. 2021; Fleischer et al. 1991; Woitke 2001; Poser & Redmer 2024.
- Métodos: Cubillos & Blecic 2021; Cubillos et al. 2017, 2026; Skilling 2004, 2006; Feroz et al. 2009; Buchner et al. 2014; Madhusudhan & Seager 2009; Line & Parmentier 2016; Asplund et al. 2021; Andrae 2010; Raftery 1995; Thorngren et al. 2026; listas de linhas Li et al. 2015 (CO), Polyansky et al. 2018 (H₂O), Tennyson et al. 2024 (ExoMol), Gordon et al. 2026 (HITRAN).

Estado da área (síntese da fonte): poucas medidas de ¹²CO/¹³CO em exoplanetas, com valores espalhados (∼30 a ∼100) e resultados conflitantes para o mesmo alvo dependendo do instrumento; YSES 1 b é o caso mais estudado e o mais controverso (31 → 88 → 39).

Implicações e próximos passos apontados pela fonte:
- Ampliar a amostra estatística de razões isotópicas em exoplanetas [p. 2].
- Modelos químicos que acompanhem o fracionamento do carbono das nuvens moleculares às atmosferas, acoplados a química de disco, migração e nuvens [pp. 1, 7].
- Observações repetidas com o mesmo instrumento em épocas diferentes, para separar variabilidade atmosférica de sistemáticos [p. 6].
- Estudar como a combinação de cobertura e resolução espectral afeta a medida de ¹²CO/¹³CO [p. 7].
- Planetas que se formam a grandes separações orbitais pedem atenção ao ambiente químico e à história de formação [p. 1].

---

## 6. Lacunas para o leitor leigo

- Exoplaneta — CONTEXTO: planeta que orbita outra estrela que não o Sol. A contagem de planetas confirmados passa de 6.000 (número não confirmado nesta apuração; se usado, conferir no NASA Exoplanet Archive e alinhar com as matérias 03 e 11). A maioria é detectada indiretamente (trânsitos, velocidade radial); poucas dezenas são fotografadas diretamente, em geral gigantes jovens e distantes da estrela, como YSES 1 b. (Explicar igual às matérias 03 e 11 da edição.)
- Espectro — CONTEXTO: a luz decomposta por comprimento de onda, como o arco-íris de um prisma estendido ao infravermelho. Cada molécula absorve ou emite em comprimentos de onda próprios, deixando um padrão de linhas que funciona como um código de barras. FONTE: o espectro de YSES 1 b na banda K é dominado por absorção de H₂O e CO.
- Isótopos do carbono — CONTEXTO: átomos do mesmo elemento com número diferente de nêutrons. O carbono-12 tem 6 prótons e 6 nêutrons; o carbono-13, 6 prótons e 7 nêutrons; os dois são estáveis. Na Terra, cerca de 98,9% do carbono é ¹²C e 1,1% é ¹³C. (O carbono-14, radioativo, é outro isótopo e não tem papel aqui.)
- Isotopólogo — CONTEXTO: a mesma molécula montada com isótopos diferentes; ¹²C¹⁶O e ¹³C¹⁶O são isotopólogos do monóxido de carbono. A molécula mais pesada vibra e gira um pouco mais devagar, e por isso suas linhas aparecem deslocadas para comprimentos de onda maiores — é o que permite separá-las no espectro. Na banda K, a primeira "cabeça de banda" do ¹²CO fica perto de 2,29 µm e a do ¹³CO perto de 2,35 µm (CONTEXTO; compatível com as marcações da figura do espectro, setas de ¹²CO a partir de 2,29 µm e faixas de ¹³CO perto de 2,35 e 2,38 µm).
- Razão isotópica "abaixo da solar" — FONTE/CONTEXTO: ¹²C/¹³C ≈ 89 no Sistema Solar; ≈ 68 no meio interestelar local hoje (as estrelas enriquecem a galáxia de ¹³C com o tempo — CONTEXTO); 66 ± 5 na estrela YSES 1; ∼39 no planeta. Número menor = mais ¹³C.
- Fracionamento isotópico — FONTE: processos que redistribuem os isótopos raros entre moléculas; dois mecanismos citados: diferença de energia de ponto zero (eficaz no frio) e autoblindagem seletiva. CONTEXTO: no gás frio, a reação de troca ¹³C⁺ + ¹²CO ⇄ ¹²C⁺ + ¹³CO libera cerca de 35 K de energia e, abaixo de algumas dezenas de kelvin, empurra o ¹³C para dentro do CO; já a radiação ultravioleta destrói mais facilmente o ¹³CO, porque o ¹²CO, muito mais abundante, se "autoprotege" (as camadas externas absorvem os fótons que o dissociariam), o que libera ¹³C para outras moléculas e para os gelos.
- Disco protoplanetário e linhas de neve — CONTEXTO: disco de gás e poeira em torno de uma estrela recém-nascida, onde os planetas se formam. Linhas de neve são as distâncias além das quais cada substância congela: a da água fica perto de 150 K; a do monóxido de carbono, perto de 20 K, muito mais longe da estrela. Um planeta que se forma além delas pode engolir muito gelo, e os gelos podem ter assinaturas isotópicas próprias. FONTE: YSES 1 b está a 160 au (projetados); Zhang et al. 2021 postularam acreção de gelos ricos em ¹³C (contexto confirmado no resumo de 2021).
- Razão C/O — FONTE/CONTEXTO: proporção entre átomos de carbono e de oxigênio. No Sol vale cerca de 0,59 pelas abundâncias de Asplund et al. 2021 (log ε C = 8,46; log ε O = 8,69 — CONTEXTO, o PDF não dá o número; a matéria pode dizer só "ligeiramente abaixo da solar", como o artigo). Gás e gelos têm C/O diferentes conforme a distância à estrela (Öberg et al. 2011), por isso C/O foi proposto como "GPS" da formação — mas nuvens de silicato prendem oxigênio e alteram o valor visível (até 0,2, Helling et al. 2019).
- Interferometria e GRAVITY — CONTEXTO: combinar a luz de vários telescópios separados para obter a nitidez de um telescópio do tamanho da distância entre eles. O VLTI pode combinar os quatro Unit Telescopes de 8,2 m (Antu, Kueyen, Melipal e Yepun) com separações de até cerca de 130 m. O GRAVITY, construído por um consórcio liderado pelo MPE (Frank Eisenhauer, coautor do artigo, é o pesquisador principal do instrumento — CONTEXTO), ficou famoso por acompanhar estrelas em órbita do buraco negro central da Via Láctea, trabalho ligado ao Nobel de Física de 2020 de Reinhard Genzel (CONTEXTO). FONTE: aqui o GRAVITY foi usado no modo de campo duplo fora do eixo, porque o planeta está a 1,7″ da estrela; o produto principal deste trabalho é o espectro; a astrometria saiu em Roberts et al. 2025.
- Banda K — CONTEXTO: janela do infravermelho próximo, de cerca de 2,0 a 2,4 µm, em que a atmosfera terrestre é razoavelmente transparente; ali planetas jovens e quentes ainda brilham bem e o CO tem suas bandas. FONTE: GRAVITY cobre 1,98–2,4 µm.
- Resolução espectral R — CONTEXTO: R = λ/Δλ; com R = 4000, na banda K (2,2 µm) o instrumento separa detalhes de cerca de 0,55 nanômetro (cálculo da redação), o equivalente a cerca de 75 km/s em velocidade; com R = 100 000, cerca de 0,022 nm ou 3 km/s. Em R ∼ 4000 as linhas individuais não são separadas e se misturam (FONTE, Apêndice A).
- *Retrieval* atmosférico — CONTEXTO: "inversão" do espectro. Em vez de prever o espectro a partir de uma atmosfera conhecida, testa-se um enorme número de atmosferas sintéticas (temperatura, composição, nuvens, massa, raio) e mede-se quais reproduzem os dados; o resultado é uma distribuição de probabilidade para cada parâmetro. FONTE: Pyrat Bay, MultiNest com 1000 pontos vivos, 14 parâmetros astrofísicos.
- Prior, posterior e evidência bayesiana — CONTEXTO: o prior é o que se supõe antes de olhar os dados (ex.: massa de 14 ± 3 MJup); o posterior é o que resta depois de confrontar com os dados; a evidência mede quão bem um modelo inteiro explica os dados, e a diferença de seus logaritmos (Δ ln E) compara modelos. FONTE: Δ ln E = 23,2 (com vs. sem ¹³CO) e 1,85 (enriquecido vs. terrestre).
- Metalicidade [M/H] — CONTEXTO: em astronomia, "metais" são todos os elementos além de hidrogênio e hélio; [M/H] = 0 é a proporção solar, em escala logarítmica.
- Imagem direta — CONTEXTO: fotografar o próprio planeta, separando sua luz da da estrela com óptica adaptativa e coronógrafos; funciona melhor para gigantes jovens (ainda quentes da formação, brilhantes no infravermelho) e afastados da estrela.
- Massa de Júpiter e limite das anãs marrons — CONTEXTO: 1 MJup ≈ 318 massas terrestres. Acima de cerca de 13 MJup um objeto consegue fundir deutério, critério usado para separar planetas de anãs marrons; com 14 ± 3 MJup (ou 21,8 com a idade maior), YSES 1 b fica na fronteira ou acima dela — o artigo fala em "companheiros subestelares" e em "planeta gigante jovem". Evitar afirmar categoricamente que é planeta ou anã marrom.
- Unidade astronômica e parsec — CONTEXTO: 1 au ≈ 150 milhões de km (Terra–Sol); 1 pc ≈ 3,26 anos-luz.
- Correlação cruzada — CONTEXTO: técnica que "desliza" um molde de linhas previstas sobre o espectro e mede a semelhança em cada posição; um pico na velocidade certa indica que a molécula está lá.
- Instrumentos de comparação — CONTEXTO: SINFONI era um espectrógrafo de campo integral no infravermelho do VLT (desativado em 2019 — não confirmado nesta apuração); CRIRES+ é o espectrógrafo infravermelho de alta resolução do VLT, versão atualizada do CRIRES. FONTE: SINFONI R = 4500; CRIRES+ R = 100 000.
- Paranal — CONTEXTO: Cerro Paranal, no deserto do Atacama, Chile, a cerca de 2.600 m de altitude.
- Carbono e vida — FONTE (citando Neveu 2018, Rothschild & Desmarais 1989, Mackenzie & Lerman 2006, Glidden 2022) / CONTEXTO: a fotossíntese prefere o ¹²C, e a matéria orgânica fica "leve" em carbono; isso é usado para procurar sinais de vida antiga em rochas terrestres (contexto: rochas da Groenlândia com cerca de 3,7–3,8 bilhões de anos — data não confirmada nesta apuração). Glidden et al. 2022 concluíram que esse tipo de assinatura não será detectável em exoplanetas nas próximas décadas — a medida de YSES 1 b é química de formação, não biossinal.

---

## 7. Analogias e cenas de abertura

Analogias:
1. Isotopólogos como a mesma canção cantada por um barítono e por um baixo: ¹²CO e ¹³CO "tocam" a mesma partitura, mas a molécula mais pesada vibra um pouco mais devagar e cada nota sai deslocada para o grave (comprimentos de onda maiores). O espectrógrafo é o ouvido que separa as duas vozes num coral onde o baixo canta uma vez para cada 40 ou 90 barítonos.
2. Areia de praias diferentes: a proporção de grãos claros e escuros num saco de areia indica de que praia ela veio — mas vento, marés e quem misturou areias no caminho alteram a mistura. A razão ¹²C/¹³C é a "cor da areia" do carbono de YSES 1 b; fracionamento, mistura radial e nuvens são o vento e as marés (fiel à ressalva do artigo).
3. Lupa versus binóculo para ler um código de barras comprido: o CRIRES+ (R = 100 000) lê cada barra com nitidez, mas só num trecho estreito (∼0,2 µm efetivos); o SINFONI e o GRAVITY (R ∼ 4000) veem as barras borradas, mas o código inteiro (1,98–2,4 µm). A pergunta em aberto é qual leitura engana menos quando as barras de outras moléculas se sobrepõem (argumento da cobertura espectral do artigo).
4. Retrieval como reconstruir uma receita provando o prato: o cozinheiro testa milhões de combinações de ingredientes e temperaturas até achar as que reproduzem o sabor; o resultado não é uma receita única, mas uma faixa de receitas plausíveis com suas probabilidades.
5. Uma em cada 40 contra uma em cada 90: num estádio com 90 mil pessoas de camisa branca e mil de camisa azul (proporção terrestre aproximada), em YSES 1 b seriam cerca de 2.250 de azul (cálculo ilustrativo: 90 000/40).

Cenas de abertura:
1. Paranal, noites de maio e junho de 2024: os quatro espelhos de 8,2 m do VLT apontados juntos para um ponto fraquíssimo a 1,7 segundo de arco de uma estrela jovem parecida com o Sol, a cerca de 307 anos-luz; a luz do planeta é capturada por fibras ópticas e conduzida pelos túneis do interferômetro até o GRAVITY, seis noites, 36 exposições.
2. Um retrato de família do Sistema Solar jovem: uma estrela de 17 milhões de anos — o Sol, quando os planetas ainda se assentavam —, com um gigante de cerca de 14 massas de Júpiter a 160 au e outro a 320 au, ambos ainda brilhando no infravermelho com o calor da formação; o primeiro sistema com mais de um planeta fotografado diretamente em torno de um análogo solar jovem (Bohn et al. 2020b).
3. O carbono do leitor: em cada 90 átomos de carbono do corpo humano, do grafite de um lápis ou de um meteorito, cerca de um é carbono-13; geoquímicos usam essa proporção para ler a história da vida em rochas antigas. Na atmosfera de YSES 1 b, a proporção é de um para 40 — e ninguém sabe ainda dizer com certeza por quê.

---

## 8. Inventário visual

Quatro figuras no PDF (três no corpo, uma no apêndice); três tabelas (não entram). Todas reproduzidas sob CC BY 4.0. Crédito: "Crédito: Spezzano et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.15195 · CC BY 4.0".

- fig01 — Figure 1, p. 4. Legenda original: "Fig. 1. YSES 1 b spectrum observed with GRAVITY (green markers with 1σ error bars) and SINFONI (red, from Zhang et al. 2021). The blue curves show the atmospheric-retrieval fit (median of posterior) to the observations. The black labels mark the wavelength regions where H2O, 12CO, and 13CO have their largest impact on the observed spectrum. The gray shaded areas further show the location of the strongest 13CO lines."
- fig02 — Figure 2, p. 5. Legenda original: "Fig. 2. YSES 1 b atmospheric retrieval characterization. Left: marginal parameter posteriors under different retrieval configurations (labelled rows). Posteriors are colour coded to denote parameters derived from GRAVITY (green), SINFONI (red), or a shared joint fit (blue). Numbers above panels indicate the median and 1σ span of the posterior (also vertical dashed line and shaded area, respectively). For δ13CO, the additional vertical dashed lines mark the values for the Earth (gray) and from Zhang et al. (2021). The full list of free parameters is summarized in Table 2. Center: retrieved volume-mixing-ratio abundances for H2O and CO derived from the respective posteriors from the left panels. Dark and light-shaded regions mark the 1σ and 2σ span of the VMR posterior at each pressure, respectively. Right: retrieved temperature profiles for the respective posteriors from the left panels. The solid curve denotes the median temperature at each pressure for each instrument (see legend). The dark and light shaded areas denote the 1σ and 2σ span of the temperature posterior, respectively. The curves at the left edge of the panels show the pressure layers probed by the observations."
  - Rótulos internos das fileiras: "Joint fit" (duas fileiras: com e sem nuvens irregulares), "Joint fit, independent composition", "Fully independent fit"; linhas verticais "Earth" (cinza) e "Z2021" (preta).
- fig03 — Figure 3, p. 6. Legenda original: "Fig. 3. YSES 1 b joint-fit atmospheric retrieval comparing two adopting mass priors. The top panels show the retrieval marginal posteriors for the mass, radius, and composition parameters assuming a mass prior from Bohn et al. (2020b, in blue) and from Wood et al. (2023, in black). Values in each panel denote the median and 1σ span of the posterior (vertical dashed line and shaded area, respectively). The bottom-left panels show the corresponding abundance posteriors of H2O and CO (1σ and 2σ credible regions). The bottom-right panels show the thermal-structure posteriors for each observation (same as in Fig. 2). The black dashed lines denote the median profile of the alternative mass prior (Wood et al. values in Bohn et al. panel, and vice versa). The full set of parameters is listed in Table 3."
  - Rótulos internos: "Prior: Mp = 14.0 ± 3MJup (Bohn+2020)" e "Prior: Mp = 21.8 ± 3MJup (Wood+2023)"; na figura, a segunda série aparece em cinza-escuro (a legenda diz "black").
- fig04 — Figure A.1, p. 11. Legenda original: "Fig. A.1. Cross-correlation functions (CCFs) between the CO model templates and the residual spectra of YSES 1 b, as a function of radial velocity in the planet rest frame. The panels show SINFONI (left column) and GRAVITY (right column) data correlated with the 12CO (top row) and 13CO (bottom row) templates. In each panel, the solid black curve is the cross-correlation of the data with the template. The dashed blue curve is the autocorrelation of the template, shown for reference."

Tabelas (não reproduzidas): Tabela 1 (observações, p. 4), Tabela 2 (posteriores por configuração, p. 8), Tabela 3 (dependência do prior de massa, p. 10).

Imagem de destaque do post do Astrobiology.com: arquivo "subsolar.png" do próprio site (não usada; as figuras vêm do PDF).
