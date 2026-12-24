# VERIFICAÇÃO — matéria 06 (órbitas e demografia num levantamento simulado de exo-Terras com o HWO) · edição de 22 de dezembro de 2026

Checagem adversarial feita em 24 de dezembro de 2026 contra o PDF completo da versão v1 do arXiv (arXiv:2612.29930v1, 47 páginas, 22 figuras e 1 tabela), a página do resumo no arXiv (campo Comments e licença), a página do programa Habitable Worlds Observatory no site NASA Science e as próprias imagens das figuras; "p. N" é a página N desse PDF, e "§N" é o N-ésimo parágrafo de texto de materia.md, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas (números, unidades, incertezas, datas, nomes, instituições, atribuições, relações de causa e efeito e as 11 citações entre aspas).
- figuras.json: 23 legendas (22 figuras do artigo e uma imagem de apoio da NASA), cerca de 120 afirmações, com cada imagem aberta e comparada com a legenda original e com o que mostra.
- editorial.json: cerca de 12 afirmações (título, linha fina, chamada para redes, fontes). fonte.json: cerca de 25 campos (autores, instituições, identificadores, datas, licença, estágio).
- Total aproximado: 475 afirmações.
- Saldo: nenhum número errado encontrado no texto; 10 imprecisões corrigidas (6 no texto, 3 em legendas, 1 na chamada para redes); 2 suavizações (3 trechos); 5 acréscimos de completude; 1 acréscimo de contexto externo; 1 correção de metadado (estimativa de palavras). As 11 citações diretas são traduções fiéis de frases existentes no artigo.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.692 palavras, 46 parágrafos, 23 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (23 figuras). A estimativa de palavras de editorial.json foi regravada com 5.692.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §7. Estava: "um espelho de 6 metros separa, pelo limite da difração, uns 0,02 segundo de arco". Ficou: "a escala de difração de um espelho de 6 metros, a razão entre o comprimento de onda e o diâmetro, é de uns 0,02 segundo de arco". Motivo: 0,02″ é λ/D (0,0206″); o limite de resolução pelo critério de Rayleigh é 1,22 λ/D, cerca de 0,025″. Conta da reportagem; comprimento de onda e diâmetro na p. 6.
2. §8. Estava: "77% dos candidatos [...] eram impostores, em sua maioria planetas maiores, com raio médio de 2,3 vezes o terrestre". Ficou: "[...] em sua maioria planetas maiores; o raio médio dos candidatos era de 2,3 vezes o terrestre". Motivo: o artigo fala em "mean candidate radius of 2.3 R⊕", e não em raio médio dos falsos positivos (p. 34).
3. §15. Estava: "O ajuste das órbitas, feito com a terceira lei de Kepler, devolve milhares de órbitas compatíveis com as medidas, cada uma com seu peso". Ficou: "O ajuste das órbitas, em que o período sai do tamanho da órbita e da massa da estrela pela terceira lei de Kepler, devolve milhares de órbitas compatíveis com as medidas, mais numerosas onde a solução é mais provável". Motivo: a terceira lei de Kepler só dá o período a partir do semieixo maior e da massa estelar; as amostras do OFTI e do MCMC não levam pesos individuais (p. 5).
4. §17. Estava: "a probabilidade de o planeta estar fora da máscara naquele instante". Ficou: "a probabilidade de o planeta estar, naquele instante, na faixa de separações que o coronógrafo enxerga, entre os ângulos interno e externo". Motivo: pgeom conta as órbitas entre o IWA e o OWA (Equação 9, p. 7).
5. §19. Estava: "A adaptativa chega lá com metade das visitas e define bem a órbita na quarta; a uniforme precisa de seis visitas para as duas coisas." Ficou: "A adaptativa chega à certeza de 100% com metade das visitas, na terceira, e define bem a órbita na quarta; a uniforme precisa de seis visitas para as duas coisas, embora já passe do limiar de 95% na quinta." Motivo: o texto do artigo fala em seis visitas para 100% de confiança (p. 8), mas o quadro da quinta visita da Figura 3 marca HZ 3,5%, isto é, 96,5% de confiança de que o planeta está fora da zona habitável, acima do limiar de 95% usado no resto do artigo (p. 7 e 10). Sem a ressalva, o leitor superestimaria a vantagem da cadência adaptativa.
6. §44. Estava: "Os dados e os programas do estudo estão no repositório público Zenodo." Ficou: "Os dados produzidos e os programas que geram as figuras do estudo estão no repositório público Zenodo." Motivo: o artigo arquiva "the data products generated for this study and the scripts to generate all the figures" (p. 37).
7. Legenda da figura fig09. Estava: "inclinações em raio, período e massa estelar" e "As linhas tracejadas e os pontos vermelhos marcam os valores usados para gerar os planetas". Ficou: "expoentes de raio, período e massa estelar" e "marcam os valores de referência da população simulada, entre eles a média sorteada de 3,98 planetas por estrela". Motivo: "inclinações" se confundia com a inclinação orbital, que tem papel central na matéria; e a linha de f marca a média realizada (3,98), não o valor de entrada da fórmula (3,80), como diz a legenda original (p. 23).
8. Legenda da figura fig19. Estava: "A curva azul mede o quanto as órbitas compatíveis e incompatíveis com a zona habitável se separam no céu; a laranja, a chance geométrica de o planeta estar fora da máscara". Ficou: acrescentado "e, depois que o planeta é classificado como fora da zona habitável, a dispersão das órbitas que restam" e trocado "fora da máscara" por "entre os ângulos interno e externo do coronógrafo". Motivo: legenda original e Equação A7 (p. 38 e 39).
9. Legenda da figura fig20. Estava: "feita com o catálogo da configuração de referência simulada". Ficou: "feita com o catálogo da configuração de referência simulada, aqui com visitas a intervalos fixos". Motivo: o apêndice diz que, nessa verificação, os alvos foram observados com cadência fixa, e não adaptativa (p. 40).

### Suavização

10. §3. Estava: "O financiamento veio da National Science Foundation (NSF)". Ficou: "O trabalho teve apoio da National Science Foundation (NSF)". Motivo: os agradecimentos dizem que o trabalho teve apoio da NSF (concessão nº 2510959), sem afirmar que ela foi a única fonte de recursos (p. 37).
11. §29. Estava: "Os parâmetros de raio, período, massa estelar e taxa total quase não se mexeram." Ficou: "[...] ficaram relativamente estáveis." Motivo: "remain comparatively stable" (p. 43).
12. §29. Estava: "Os autores tratam os casos mais extremos como testes deliberadamente conservadores, sem valor de medida astrofísica." Ficou: "Os autores tratam os casos de uma e duas larguras de casa como testes deliberadamente conservadores, e não como medidas astrofísicas da largura da distribuição." Motivo: tradução fiel de "deliberately conservative stress tests of a weakly identified eccentricity-distribution width, rather than as astrophysical measurements of that width" (p. 43).

### Completude

13. §13. Acrescentado: "em órbitas circulares, diz o artigo, isso corresponde a períodos de 0,65 a 2,35 anos". Fonte: p. 22.
14. §27. Acrescentado: o catálogo sem filtro do teste de ruído chega a 19 exo-Terras, o limite de 3 horas atrasa uma detecção sem reduzir o total, e 155 planetas e 19 exo-Terras diferem dos 156 e 18 da referência pelo relógio de 24 horas por visita. Estava só a diferença de 155 para 156. Fonte: p. 20.
15. §30. Acrescentado: "A amostra também dá pouca alavanca para esse expoente, porque 70% das estrelas têm entre 0,8 e 1,2 massa solar." Fonte: p. 22.
16. §34. Acrescentado: das 123 soluções orbitais após três tentativas, 70 com ajuste refeito naquela etapa e 53 com a solução anterior; das 156 após oito, 81 e 75. Fonte: p. 43.
17. §43 (parágrafo novo, desmembrado do antigo parágrafo sobre Guimond e Cowan, que passaria de 160 palavras). Acrescentado: Romero-Wolf e colegas (2021), para uma missão de sombra estelar com o Roman, acharam incerteza mediana de cerca de 3% no semieixo maior entre planetas da zona habitável detectados em pelo menos três de quatro janelas. Fonte: p. 34.

### Contexto externo acrescentado

18. §43. Acrescentado: "sombra estelar, anteparo que voaria à frente do telescópio Roman para bloquear a luz da estrela". Motivo: explicar ao leigo o termo "starshade" usado pelo artigo (p. 34); definição consolidada, e o mesmo termo, "sombra estelar", aparece na matéria 04 desta edição.

### Metadados

19. editorial.json, chamada_redes. Estava: "a agenda adaptativa classificou 13 de 24 exo-Terras simuladas, contra 8 da agenda fixa". Ficou: "a agenda adaptativa classificou com 95% de confiança 13 de 24 exo-Terras simuladas, contra 8 da agenda fixa". Motivo: o número depende do limiar de 95% (resumo, p. 1).
20. editorial.json, estimativa_palavras: de 5.492 para 5.692, valor do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:
- §2: The Astronomical Journal é revista da Sociedade Astronômica Americana (fato consolidado).
- §4: o HWO é a próxima missão-capitânia de astrofísica da NASA depois do Roman, telescópio para infravermelho, luz visível e ultravioleta, recomendado pelo "Pathways to Discovery in Astronomy and Astrophysics for the 2020s", herdeiro do HabEx e do LUVOIR, "primeiro telescópio projetado especificamente para procurar sinais de vida" e estudado por conceitos de engenharia como o EAC-1, que provavelmente não será o desenho final: tudo conferido na página do programa no site NASA Science. Divulgação do Astro2020 em 2021 (novembro de 2021): fato consolidado; o artigo cita a edição de 2023 do relatório.
- §5: oxigênio e metano como bioassinaturas possíveis (página da NASA); 1 unidade astronômica ≈ 150 milhões de km (consolidado).
- §6: coronógrafo criado por Bernard Lyot no início dos anos 1930 para estudar a coroa solar sem eclipse; conferido por busca na web (resumo de busca: invenção em 1930 e primeira foto da coroa fora de eclipse em 1931). Uso de coronógrafo pelo HWO: coerente com o artigo, que simula um coronógrafo "HWO-like" (p. 6).
- §7: 1″ = 1/3.600 de grau; parsec = 3,26 anos-luz e definição pela unidade astronômica (consolidado); moeda de R$ 1 com 27 mm de diâmetro, conferido por busca na web (resumo de busca citando folder do Banco Central).
- §11: Kepler, telescópio da NASA em operação de 2009 a 2018, que achou milhares de planetas por trânsito; descrição do método de velocidade radial (consolidado).
- §12: definições de superterra e subnetuno (consolidado).
- §13: nomes "Vênus recente" e "Marte primitivo" ligados à história dos dois planetas (Kopparapu et al. 2013); excentricidade da Terra de 0,017 (consolidado).
- §15 e §38: descrição do MCMC e da estatística de Poisson (consolidado).
- §46: foto "Pálido Ponto Azul" da Voyager 1 em 14 de fevereiro de 1990, a cerca de 6 bilhões de km; conferido por busca na web (resumo de busca com páginas da NASA).

Confiança média:
- §9: "Por duas décadas" (de Brown, 2005, até hoje), leitura da reportagem sobre o histórico citado na p. 2.
- §1: a cena de abertura (um mundo duas vezes maior, mais afastado e numa fase escura imitando o brilho de uma Terra) é ilustração da redação, coerente com os falsos positivos de Guimond e Cowan descritos na p. 34.

## 4. Pendências para o editor humano

1. Estágio de publicação: o campo Comments do arXiv diz "Accepted for publication in the Astronomical Journal"; o cabeçalho do PDF traz ao mesmo tempo "(Accepted December 17, 2026)" e "Submitted to AJ" (p. 1), além de "Draft version December 21, 2026". A matéria diz "aceito para publicação". Não há volume, páginas nem DOI da revista; o estágio pode mudar e a versão diagramada pode trazer números revistos.
2. Versão conferida: arXiv:2612.29930v1, enviada em 18 de dezembro de 2026. Se sair uma v2, os números devem ser reconferidos.
3. Inconsistência da fonte (seção 3.5, p. 12): "13 [...] compared to 11 [...] and 9 and 8 for the uniform strategies", ordem ambígua. A matéria usa o resumo (13 contra 8, com contraste de 2,5 × 10⁻¹¹); pela leitura da reportagem no painel de 95% da Figura 5, a uniforme com 2,5 × 10⁻¹¹ marca 8 e a com 4 × 10⁻¹¹ marca 9 na quarta visita (leitura de gráfico, aproximada).
4. Inconsistência da fonte (caso 2): o texto (p. 8) e a legenda da Figura 3 dizem que a cadência adaptativa classifica o planeta, como fora da zona habitável, na terceira visita; o Apêndice A e a legenda da Figura 19 (p. 39) dizem segunda visita. Os quadros da Figura 3 (HZ 44,2% na segunda visita e 0,0% na terceira) apoiam a terceira, que é a versão usada.
5. Contagens que mudam com o desenho: 156 planetas e 18 exo-Terras na referência (Figura 7) contra 155 e 19 no teste de ruído (Figura 8), diferença explicada pelos autores (p. 20) e agora explicada no §27; com contraste de 10⁻⁹, 5, 2 e 0 exo-Terras na análise geral (p. 25) contra 3, 3 e 0 na análise só de exo-Terras (p. 30), diferença que os autores não comentam (a matéria diz isso no §39).
6. Inconsistência da fonte: amostra "mid-F to early-M" com 0,44 a 1,39 massa solar (p. 3) e "late-F to K stars" (p. 4), com 0,4 a 1,5 massa solar (p. 22). A matéria usa a forma da p. 3.
7. Inconsistência da fonte: "contrast floors of deeper than 10⁻¹⁰" (p. 36) e "≤ 10⁻¹⁰" (p. 37). A matéria usa a forma da conclusão.
8. Inconsistência da fonte: a legenda escrita da Figura 8 atribui as curvas vermelha, verde e laranja a 3, 12 e 24 horas; a legenda interna do gráfico mostra laranja para 3 horas, verde para 12 e vermelho para 24 (e a curva laranja, a mais baixa, é a mais restritiva). A legenda em português segue o gráfico.
9. Inconsistência da fonte: a legenda escrita da Figura 19 chama de "gray curve" a observabilidade geométrica pgeom, que no gráfico é laranja. A legenda em português segue o gráfico.
10. Inconsistência da fonte: a legenda da Figura 5 diz que a adaptativa com o contraste mais profundo lidera "at all epochs"; no painel de 95%, segunda visita, ela marca 0 e as outras 1 (leitura de gráfico). A legenda em português diz que ela fica à frente a partir da terceira visita.
11. Inconsistência da fonte: a p. 28 diz que os intervalos do expoente de massa estelar e dos parâmetros de excentricidade ficam "approximately three times wider" na análise só de exo-Terras; pela conta da reportagem, o de massa estelar fica cerca de seis vezes mais largo (de 0,70 para 4,35). A matéria não usa esse número; usa só o fator de cerca de oito vezes para raio e período, que confere (8,3 e 8,1).
12. Inconsistência da fonte: o título da seção 3.4.2 (p. 8) chama o caso 2 de "face-on", mas o texto o descreve como "moderately inclined" (i = 25,8°). A matéria dá só a inclinação.
13. Caso 1: o texto diz "∼90% confidence by the second epoch" (p. 8), mas os quadros da Figura 2 marcam 94,2% (uniforme) e 97,3% (adaptativa) na segunda visita. A matéria segue o texto ("cerca de 90%").
14. Valores tirados de rótulos impressos nas figuras, e não do corpo do texto: as porcentagens visita a visita do caso 2 (§19: 19,7%, 25,6%, 34,9%, 45,5%, 3,5% e 0%; 18,8%, 44,2% e 0%) e as não detecções do caso 3 (§21) estão escritas nos quadros das Figuras 3 e 4 e foram conferidas na imagem; não são leitura de curva.
15. Valores lidos em gráficos nas legendas: "fica à frente a partir da terceira visita" (fig05), "Quase todas as órbitas têm excentricidade abaixo de 0,2" (fig11, coerente com a conta da Rayleigh na seção 5) e "sete sem classificação" no §22, que é do texto (p. 12) e também confere com o gráfico (17 de 24).
16. Contexto confirmado só por resumo de busca na web: datas de Lyot (1930 e 1931), diâmetro da moeda de R$ 1 (27 mm) e distância da Voyager 1 no "Pálido Ponto Azul" (cerca de 6 bilhões de km).
17. Inferências da redação, marcadas no texto como contas ou raciocínio da reportagem: contraste de cerca de 1,7 × 10⁻¹⁰ para uma Terra meio iluminada (§5); a leitura de que 10⁻⁹ só deixa passar exo-Terras em condições especiais (§35); as analogias da moeda, da rede de pesca e das estradas; a cena de abertura.
18. η⊕ é descrito (§31) como "fração de estrelas iguais ao Sol que têm uma exo-Terra"; tecnicamente é o número médio de exo-Terras por estrela, que se aproxima da fração quando o valor é baixo. Mantido por ser a forma usual de divulgação e a da ficha de apuração.
19. Licença e direitos: as figuras do artigo vêm da versão do arXiv, sob CC BY 4.0, com crédito a Abbas et al. (2026); a licença da versão da revista não foi conferida. A imagem de apoio (EAC-1) é da NASA, com crédito "NASA Goddard/Conceptual Image Labs", reduzida para 2.000 px de largura; o uso livre com crédito segue a política de imagens da NASA, que vale conferir para material produzido por terceiros contratados.
20. Endereços: nesta etapa nenhum endereço novo foi aberto além das buscas na web; o repositório GitHub dos autores e o registro do Zenodo não foram visitados (o DOI do Zenodo foi conferido na apuração, segundo a ficha); o Astrobiology.com não foi aberto, por regra da produção.
21. Crédito da imagem de apoio (fig23) sem ano: o conferidor de fechamento (`confere_edicao.py`) acusa AVISO de formato. O crédito segue a forma que a ficha de apuração manda usar ("Crédito: NASA Goddard/Conceptual Image Labs · material da NASA, uso livre com crédito"); a página do programa no site NASA Science foi publicada em 11 de dezembro de 2023 e atualizada em 7 de abril de 2026, mas não informa o ano da ilustração, e nenhum ano foi acrescentado para não inventar um.
22. Postagem curta no limite: 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"), para um teto de 850. Qualquer acréscimo na postagem pede corte equivalente.
23. Numeração dos parágrafos: os §N das seções 1 a 6 são os da versão checada (46 parágrafos). Na versão final (47 parágrafos), o antigo §27 virou §27 e §28, e do antigo §28 em diante o número final é o antigo mais um (por exemplo, a eta-Terra do item 18 está no §32 final). Detalhes na seção 7.
24. As correções feitas na auditoria final (seção 7) foram conferidas contra a fonte por quem as fez, sem nova checagem independente.

## 5. Contas refeitas

- Contraste de uma Terra (Equação 4, p. 6): ε = A × (Rp/r)² × Φ(α). Com A = 0,3, Rp = 6.371 km, r = 1,496 × 10⁸ km e α = 90°: (6.371 / 1,496 × 10⁸)² = (4,259 × 10⁻⁵)² = 1,814 × 10⁻⁹; Φ(90°) = (1/π) × [sen 90° + (π − π/2) × cos 90°] = 1/π = 0,3183; ε = 0,3 × 1,814 × 10⁻⁹ × 0,3183 = 1,73 × 10⁻¹⁰. Confere com "perto de 1,7 × 10⁻¹⁰" (§5 e §35).
- Comparação do cotidiano: 1 / 1,73 × 10⁻¹⁰ = 5,78 × 10⁹; 5,78 × 10⁹ segundos / 3,156 × 10⁷ segundos por ano = 183 anos. Confere com "um segundo e quase dois séculos" (§5).
- 10⁻¹⁰ = 1 / 10.000.000.000, uma parte em dez bilhões (§6).
- 1 unidade astronômica = 1,496 × 10⁸ km ≈ 150 milhões de km (§5).
- 10 parsecs × 3,26 anos-luz por parsec = 32,6 anos-luz (§7).
- Separação máxima de uma Terra a 10 parsecs: 1 ua / 10 pc = 0,1″ (§7).
- Moeda: 0,06″ = 0,06 / 206.265 rad = 2,909 × 10⁻⁷ rad; 27 mm / 2,909 × 10⁻⁷ = 92.820 m ≈ 93 km (§7). Para 0,1″, a mesma moeda estaria a cerca de 56 km, coerente com "dezenas de quilômetros" (§1).
- Difração: λ/D = 0,6 × 10⁻⁶ m / 6 m = 1,0 × 10⁻⁷ rad = 0,0206″ ≈ 0,02″; 0,0206 / 0,06 = 0,34, cerca de um terço (§7). Pelo critério de Rayleigh, 1,22 λ/D = 0,025″.
- Incerteza astrométrica: 0,003″ × 10 pc = 0,03 ua; 0,03 × 1,496 × 10⁸ km = 4,49 × 10⁶ km ≈ 4,5 milhões de km (§15).
- Zona habitável do Sol (Equação 1, p. 3): √(1/1,78) = 0,7495 ua; √(1/0,32) = 1,768 ua, ou 0,75 a 1,77 ua (§13). Períodos circulares: 0,7495^1,5 = 0,649 ano e 1,768^1,5 = 2,351 anos, conferindo com os 0,65 a 2,35 anos da p. 22.
- Excentricidade 0,2: apoastro / periastro = (1 + 0,2) / (1 − 0,2) = 1,5, ou 50% mais longe (§13).
- Faixa de períodos em semieixo para 1 massa solar: 0,03^(2/3) = 0,0965 ua ≈ 0,1 ua; 10^(2/3) = 4,64 ua ≈ 5 ua (§12; o artigo diz "∼0.1-5 au", p. 4).
- Intervalo da cadência uniforme (Equação 7, p. 7): aHZ = √(0,7495 × 1,768) = 1,151 ua; PHZ = 1,151^1,5 = 1,235 ano; 1,235 / 4 = 0,309 ano = 3,71 meses (§16, "cerca de 3,7 meses"). Sete intervalos entre oito visitas: 7 × 0,309 = 2,16 anos, "pouco mais de dois anos".
- Planetas por estrela: 390 / 98 = 3,98 (§12).
- Fração detectada na referência: 156 / 390 = 40,0% (§26).
- Exposição por visita: 365,25 × 24 h = 8.766 h; 8.766 / (98 × 8 = 784) = 11,18 h, os 11,2 h da Equação 22 (p. 20), arredondados pelos autores para 12 h (§25).
- Reduções do teste de ruído: (155 − 143) / 155 = 7,74%; (155 − 154) / 155 = 0,65%; o artigo dá 7,7% e 0,6% (§27).
- Expoentes em escala linear: −0,19 − 1 = −1,19; 0,26 − 1 = −0,74 (§30).
- Compatibilidade da taxa total com 0,06″ e 10⁻⁹: 6,06 − 2,23 = 3,83, abaixo de 3,98, portanto dentro de um desvio-padrão (§36).
- Incerteza relativa da eta-Terra no ajuste completo: (2,85 + 2,71) / 2 = 2,78; 2,78 / 25,07 = 11,1%, "perto de 10%" (§38; o artigo diz "approximately 10%", p. 29).
- Análise só com exo-Terras: (6,62 + 5,30) / 2 = 5,96; 5,96 / 21,25 = 28,0% (§38); 1/√17 = 1 / 4,123 = 0,2425 = 24,3% (§38).
- Fator de alargamento: raio, de 0,36 (±0,18) para 2,99 (+1,54/−1,45), 8,3 vezes; período, de 0,18 (±0,09) para 1,45 (+0,79/−0,66), 8,1 vezes (§38, "cerca de oito vezes").
- Rayleigh com σ = 0,061: P(e < 0,2) = 1 − exp[−0,2² / (2 × 0,061²)] = 1 − exp(−0,04 / 0,007442) = 1 − exp(−5,375) = 1 − 0,0046 = 99,5% (§33, "mais de 99%").
- Apêndice C: 113/123 = 91,9%; 138/156 = 88,5%; 107/123 = 87,0%; 132/156 = 84,6%; 70 + 53 = 123 e 81 + 75 = 156 (§34).
- População dez vezes maior: 3.730 / 98 = 38,1 planetas por estrela (§40).
- Casos ilustrativos: três visitas contra seis = metade (§19); classificação na quinta contra a sétima = duas visitas antes (§21).
- Cadência no conjunto: 24 − 20 = 4 sem classificação com 95% na melhor estratégia; 24 − 17 = 7 na uniforme com o mesmo contraste (§22).
- Guimond e Cowan (2018): 100% − 77% = 23%, "cerca de um quarto" de gêmeos verdadeiros (p. 34; não usado em número na matéria).

## 6. Figuras

- Comparação: as 23 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Todas as 22 figuras do artigo estão presentes, na ordem do PDF em figuras.json, com o crédito "Crédito: Abbas et al. (2026), The Astronomical Journal (aceito), arXiv:2612.29930 · CC BY 4.0"; a imagem de apoio da NASA (fig23) tem o crédito "Crédito: NASA Goddard/Conceptual Image Labs · material da NASA, uso livre com crédito" e foi reduzida para 2.000 px. Nenhuma legenda cita outra figura pelo número do artigo; as Figuras 7, 12, 14 e 17 descrevem os pontos como planetas simulados; as Figuras 3 e 4 dizem que o planeta acaba classificado fora da zona habitável.
- Legendas corrigidas: fig09 (expoentes, e não "inclinações"; a linha de f marca a média sorteada de 3,98), fig19 (o que a curva azul mede depois da classificação; pgeom é a chance de estar entre os ângulos interno e externo) e fig20 (verificação feita com cadência fixa).
- Conferido na imagem e mantido: fig03 (porcentagens dos quadros e classificação na terceira visita adaptativa e na sexta uniforme), fig04 (não detecções da uniforme nas visitas 2, 4, 5, 6 e 8, classificação na sétima; adaptativa com não detecção na terceira e classificação na quinta), fig05 (13 contra 8 na quarta visita, com 95%), fig07 (156 e 234 planetas; 18 e 6 exo-Terras), fig08 (cores pela legenda interna do gráfico), fig12 e fig13 (disposição da grade), fig14 (contornos de 1, 10, 20 e 25 estrelas), fig16 (3, 3 e 0 exo-Terras com 10⁻⁹), fig18 (só a massa do planeta escapa da faixa), fig21 (mediana quase inalterada no painel de baixo), fig22 (123 e 156 planetas) e as demais.
- Marcadores: os 23 marcadores estão junto do parágrafo que trata do assunto de cada figura; nenhum foi movido. fig23 depois do §4 (HWO e EAC-1); fig01 depois do §12 (população sorteada); fig02 depois do §18 (caso 1); fig03 depois do §19 (caso 2); fig19 depois do §20 (agendador no caso 2); fig04 depois do §21 (caso 3); fig05 depois do §22; fig06 depois do §23; fig07 depois do §26 (completeza); fig08 depois do §27 (ruído); fig20 depois do §28 (verossimilhança marginalizada e apêndice); fig21 depois do §29 (teste de estresse); fig09 depois do §30 (posteriores); fig10 depois do §32 (checagem preditiva); fig11 depois do §33 (excentricidade); fig22 depois do §34 (órbitas individuais); fig12 depois do §35 (nove arquiteturas); fig13 depois do §36 (taxa total por arquitetura); fig14 depois do §37 (programa só de exo-Terras); fig15 depois do §38; fig16 depois do §39; fig17 depois do §40 (população dez vezes maior); fig18 depois do §41 (modelo errado). As figuras do apêndice (19 a 22) aparecem no texto junto dos parágrafos que tratam delas, e não no fim.

## 7. Rodadas finais

Auditoria final feita em 24 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF (arXiv:2612.29930v1, "p. N" como nas seções anteriores), a página do resumo no arXiv e a página do programa HWO no site NASA Science.

### Numeração e contagens

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.692 palavras, 46 parágrafos). A revisão de texto dividiu em dois o parágrafo do teste de ruído (antigo §27, hoje §27 e §28). Até o §26 os números coincidem; do antigo §28 em diante, o número final é o antigo mais um (o antigo §28 é o §29, o antigo §43 é o §44, o antigo §46 é o §47). Nesta seção, os §N são os da versão final.

### O que a revisão de texto mudou

A revisão reescreveu, ao menos em parte, todos os parágrafos e levou a reportagem de 5.692 para 6.190 palavras e de 46 para 47 parágrafos. As mudanças são de três tipos: (a) explicações acrescentadas para o leigo (exo-Terra no §2; título do Astro2020 traduzido e nomes do HabEx e do LUVOIR no §4; definição de contraste no §5; difração no §7; ExEP no §10; ExoPAG, taxa de ocorrência e método do trânsito no §11; excentricidade no §13; ângulo externo, transmissão e *speckles* no §14; escala de inclinação no §18; nodos no §21; razão sinal-ruído no §27; espectropolarimetria no §29; desvio-padrão no §37; nome "Pálido Ponto Azul" no §47); (b) verbos no condicional para o que o telescópio simulado faria (§24, §26, §36, §40, §41, §43); (c) troca de palavras e de ordem nas frases. Nas legendas, mudaram só a fig04 ("marcados") e a fig11 ("efetivamente"). Em editorial.json, a linha fina e a chamada para redes foram reescritas, sem número novo.

### Conferência das frases reescritas

Cada parágrafo foi comparado com a cópia anterior à revisão, e todo trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza (cerca de 90 trechos) foi conferido no PDF ou, no §4, na página da NASA. As explicações acrescentadas conferem com a fonte ou são definições consolidadas: EAC é a sigla de *Engineering Architecture Concepts*, e "equilibrar tamanho, sensibilidade e estabilidade" traduz "the best balance between telescope size, instrument sensitivity, and stability" (NASA); o SAG13 foi compilado de estudos do Kepler e de velocidade radial (p. 3); o planeta do caso 3 só é detectável perto dos nodos (p. 11); razão sinal-ruído de 7, poeira exozodiacal de 3 zodis e contraste três vezes pior junto ao ângulo interno (p. 18 a 20); espectropolarimetria em seis fases, com 14% e 3% de incerteza no raio (p. 15); 42% de detectados na população dez vezes maior, na configuração de referência (p. 33); Guimond e Cowan (2019), "few to ten percent" na terceira detecção (p. 34); "keepout constraints" (p. 37). O resto preserva o sentido da versão checada. Seis trechos tinham mudado de sentido ou de grau de certeza e foram corrigidos:

1. §15. Estava: "O ajuste usa a terceira lei de Kepler, que tira o período do tamanho da órbita e da massa da estrela, e devolve milhares de soluções compatíveis com as medidas". Ficou: "No ajuste, o período sai do tamanho da órbita e da massa da estrela, pela terceira lei de Kepler, e o resultado são milhares de soluções compatíveis com as medidas". Motivo: a frase reescrita voltava a sugerir que a lei de Kepler faz o ajuste e devolve as soluções, imprecisão que a checagem tinha corrigido (seção 2, item 3; p. 5).
2. §8. Estava: "o raio médio dos candidatos chegava a 2,3 vezes o terrestre". Ficou: "era de 2,3 vezes o terrestre". Motivo: "chegava a" sugere um máximo; o artigo dá a média ("mean candidate radius of 2.3 R⊕", p. 34).
3. §25. Estava: "12 horas de exposição, arredondamento do que se obtém ao dividir um ano de tempo de exposição entre 98 estrelas e oito visitas". Ficou: "12 horas de exposição, perto das 11,2 horas que se obtêm ao dividir [...]". Motivo: 11,2 horas arredondadas dariam 11; o artigo diz que 12 horas é "approximately" o resultado da divisão (p. 15; Equação 22, p. 20).
4. §25. Estava: "O processamento das imagens e a estabilidade do instrumento justificam limites efetivos de poucas vezes 10⁻¹¹". Ficou: "levam a supor limites efetivos de poucas vezes 10⁻¹¹". Motivo: o artigo diz que eles "motivate" esses limites (p. 15), e não que os demonstrem.
5. §37. Estava: "crava 3,85 (+0,28/−0,26)". Ficou: "chega a 3,85 (+0,28/−0,26)". Motivo: "crava" sugere acerto exato; o valor fica 0,13 abaixo dos 3,98 do sorteio, dentro da margem.
6. §39. Estava: "No ajuste original, a margem relativa ficava perto de 10%". Ficou: "No ajuste completo, a margem [...]". Motivo: a comparação é com o ajuste de toda a população, chamado de "ajuste completo" na frase anterior; "original" podia ser lido como outra análise.

### Auditoria da postagem e do kit

post-blog.md e kit.json foram escritos depois da checagem e conferidos aqui pela primeira vez. Conferem com a matéria e com a fonte: 13 contra 8 exo-Terras até a quarta visita com 95% de confiança e contraste de 2,5 × 10⁻¹¹ (uma parte em 40 bilhões); 24 exo-Terras, 80 planetas na zona habitável, 390 planetas, 98 estrelas, 0,8 a 1,4 raio terrestre; 1,7 × 10⁻¹⁰ e "um segundo e quase dois séculos" (conta da reportagem, seção 5); 60 milissegundos de arco e a moeda a 93 km; 77% de impostores em Guimond e Cowan (2018); 3,7 meses; HD 72905, período de dois anos, terceira contra sexta visita; nove arquiteturas, 5, 2 e 0 exo-Terras com 10⁻⁹ e 18 ou mais com 10⁻¹⁰; 25,07% contra 24,90%; 16 autores, NSF, Astro2020 em 2021. As duas citações têm aspas curvas e traduzem frases do artigo ("is not yet a confirmed exo-Earth"; "complementary levers"). Estágio (aceito), linha da revista e "Saiba mais" (DOI do arXiv, igual a doi_arxiv de fonte.json) estão certos; a palavra-chave e as quatro secundárias aparecem no texto; as posições do briefing conferem. Corrigido:

1. post-blog.md, lide. Estava: "confirmaria 13 de 24 exo-Terras simuladas". Ficou: "reconheceria com 95% de confiança 13 de 24 exo-Terras simuladas". Motivo: o resultado é uma classificação com 95% de confiança, e não uma confirmação (resumo, p. 1).
2. kit.json, segundo parágrafo do meta-texto. Estava: "confirmaria 13 das 24 exo-Terras simuladas". Ficou: "reconheceria com 95% de confiança 13 das 24 exo-Terras simuladas". Mesmo motivo.
3. kit.json, meta-descrição. Estava: "Em simulação com 24 exo-Terras, a cadência adaptativa do futuro HWO situaria 13 [...]". Ficou: "De 24 exo-Terras simuladas, a cadência adaptativa num telescópio como o HWO situaria 13 [...]" (154 caracteres). Motivo: o telescópio simulado é "HWO-like", e a configuração não é o desenho da missão (p. 2 e 15).
4. post-blog.md, parágrafo 10. Estava: "a tirada logo depois da bifurcação". Ficou: "a tirada depois da bifurcação". Motivo: compensar parte das quatro palavras acrescentadas ao lide e manter o total abaixo de 850.
5. figuras.json, fig04. Aspas retas em "Non-detection" trocadas por curvas.
6. Contagens regravadas com os números do validador: estimativa_palavras de 6.190 para 6.195 (editorial.json); seo.contagem_palavras de 822 para 825 e contagem_paragrafos 18 (kit.json).

Mantidos depois de conferidos: o título SEO, com aspas simples retas em 'hora certa', aceitas pelo blog segundo o formato do kit; a manchete, os títulos alternativos, a linha fina e a chamada, que dizem "simulação" ou "simuladas" e usam o condicional.

### Coerência dos metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) são a mesma lista, com 30 itens em maiúsculas e sem repetição. fonte.json traz veiculo_curto ("The Astronomical Journal (aceito) · arXiv") e licenca_curta ("CC BY 4.0 (versão do arXiv); imagem de apoio: NASA"). Os 22 créditos das figuras do artigo têm autor, ano, veículo com estágio, identificador e licença; o da imagem de apoio segue a ficha e não traz ano (seção 4, item 21). Nenhuma legenda cita figura pelo número do artigo. Nenhum arquivo .md ou .json da matéria, nem os metadados das 23 imagens, traz caminho de máquina ou anotação de trabalho.

### Alterado por último sem nova conferência independente

As correções desta auditoria, listadas acima, foram conferidas contra a fonte por quem as fez, sem outra checagem. Nada mudou depois delas, além desta seção e dos itens 21 a 24 da seção 4.

Estado final: reportagem com 6.195 palavras, 47 parágrafos e 23 figuras (22 do artigo e 1 imagem de apoio); corpo da postagem com 825 palavras em 18 parágrafos; 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); `validar.py tudo`: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, com 0 erro e 0 aviso.
