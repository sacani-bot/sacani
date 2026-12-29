# Dossiê: Alessi12-PCE e a fase de envelope comum

Fonte principal: Grondin et al. (2026), The Astrophysical Journal 1013:25, 24 páginas, doi:10.3847/1538-4357/aeac29, CC BY 4.0. Recebido em 22/7/2026, revisado em 17/9/2026, aceito em 20/9/2026, publicado em 3/12/2026 (edição de 10/12/2026). As páginas citadas são as do artigo.
Apoio: comunicado da UC San Diego de 1º/12/2026 (marcado "COMUNICADO") e post de Matthew Williams no Universe Today, 13/12/2026 (marcado "POST").

Siglas: CE = envelope comum; WD = anã branca; MS = estrela da sequência principal; AGB = ramo assintótico das gigantes; RGB = ramo das gigantes vermelhas; RV = velocidade radial; αCE = eficiência do envelope comum; PCE = pós-envelope comum.

## 1. Fato central

Uma equipe liderada por Steffani M. Grondin (UC San Diego) usou a idade do aglomerado aberto Alessi 12 como relógio independente para reconstruir a história do Alessi12-PCE, par formado por uma anã branca de 1,06 massa solar e uma anã vermelha que completam uma órbita em cerca de 7 horas. Concluiu que a anã branca veio de uma estrela de 5,4 ± 0,1 massas solares e que só dois momentos do fim da vida dessa estrela reproduzem, nos modelos com convecção, a órbita de hoje. Importa porque quase nunca se conhecem o antes e o depois de um envelope comum no mesmo sistema.

Natureza do trabalho: observação (espectros, fotometria, curva de luz) somada a modelos de evolução estelar. **O envelope comum não foi observado; foi reconstruído por modelos.**

O que é novo, segundo os autores: primeiro par WD+MS pós-CE em aglomerado aberto com propriedades de antes e depois determinadas com precisão (p. 1, 3, 19); o sistema já havia sido apontado como candidato em Grondin et al. (2024), com o nome "Alessi12-c1" (p. 3).

## 2. Inventário de dados

### Resumo e introdução (p. 1-3)
- CE dura "on the order of hundreds of days" (p. 1). A mesma ordem de grandeza está no COMUNICADO.
- Como começa: uma gigante ultrapassa seu lóbulo de Roche, a transferência de massa fica instável e a companheira é engolida; o arrasto retira momento angular e energia da órbita; se a energia basta, o envelope é expulso e sobra um par compacto; se não basta, os núcleos se fundem numa estrela só (p. 1).
- Produtos em cuja formação o CE tem papel: variáveis cataclísmicas, binárias de raios X, fontes de ondas gravitacionais, supernovas do tipo Ia, explosões de raios gama (p. 1).
- αCE: eficiência com que a mudança de energia orbital vira energia para desprender o envelope (p. 2). Alternativas: formalismo γ (Nelemans et al. 2000, momento angular) e SCATTER (Di Stefano et al. 2023). Todos são aproximações em uma dimensão (p. 2).
- Simulações 3D: caras demais; limitadas a poucas massas e configurações (p. 1-2).
- Gaia revelou dezenas de pares WD+MS pós-CE de período longo, ~100 a 1.000 dias (Yamaguchi et al.), difíceis de encaixar no quadro usual (p. 2).
- Problema dos sistemas de campo (fora de aglomerados): sem idade, não se distingue se a WD veio (i) do núcleo de estrela mais maciça numa fase mais inicial, (ii) do núcleo de estrela menos maciça numa fase mais tardia ou (iii) de fusão em sistema múltiplo (p. 2).
- A massa da WD fica a poucos por cento do valor final durante o AGB, por isso serve de medida do núcleo no início do CE (p. 2).
- Em aglomerados com massa de desligamento acima de 1,5 M⊙, o CE mais provavelmente ocorreu no AGB da estrela primária (p. 2).
- Milhares de pares WD+MS são conhecidos na Via Láctea; só três pares separados foram associados a aglomerados antes deste, e só dois são pós-CE confirmados: V471 Tau e HZ9, ambos nas Híades (p. 2). O terceiro, em NGC 2422 (Richer et al. 2019), tem WD também de 1,06 M⊙, mas não tem período orbital medido, e não se sabe se passou por CE (nota 14, p. 2).
- V471 Tau não serve para o método: a WD é maciça e quente demais para a idade das Híades; a explicação preferida é fusão dentro de um sistema triplo, seguida de CE com a terceira estrela (Muirhead et al. 2022; O'Brien et al. 2001) (p. 2-3).
- HZ9 é promissor para WDs de baixa massa (Muirhead et al. 2026, em preparação) (p. 3).

### Descoberta (p. 3-4)
- Catálogo de Grondin et al. (2024): aprendizado de máquina supervisionado (máquina de vetores de suporte) vasculhou centenas de aglomerados abertos; 52 candidatos de alta probabilidade em 38 aglomerados (p. 3).
- Alessi12-PCE era a fonte mais azul da amostra (GBP − GRP = 1,093 mag) e a de maior probabilidade (P = 0,999) (p. 3).
- Dados usados: Gaia, Pan-STARRS1, 2MASS, SDSS; catálogo de aglomerados de Cantat-Gaudin et al. (2020) (p. 3).
- Tabela 1 (p. 4): Gaia DR3 1843297090388761600; ascensão reta 20:46:25,0; declinação +24:38:20,2; paralaxe 1,768 ± 0,144 mas; movimento próprio μα 4,516 ± 0,129 e μδ −4,517 ± 0,147 mas/ano; RUWE 0,950; G = 18,399 ± 0,003; g = 18,837 ± 0,007; r = 18,724 ± 0,008; i = 18,169 ± 0,008; z = 17,635 ± 0,010; y = 17,399 ± 0,006; J = 16,217 ± 0,120; H = 15,756 ± 0,150; Ks = 15,235 ± 0,157.

### Observações (p. 3-6, 21-22)
- Keck I (10 m, Havaí), espectrógrafo LRIS, 17/11/2023; 3140-10300 Å; 1 × 900 s (azul) e 2 × 425 s (vermelho). Nuvens variáveis prejudicaram o fluxo absoluto (p. 3).
- Gemini Norte (8,1 m), GMOS, nove épocas entre 30/4 e 12/7/2024; ~3700-7300 Å; R ~ 1500; 690 a 705 s por exposição; 33 exposições (p. 3-4).
- Shane (3 m, Observatório Lick), espectrógrafo Kast, três noites entre 24/10 e dezembro de 2023; 3520-8750 Å; 1830 s (azul) e 900 s (vermelho) (p. 4).
- Swift/UVOT, 19/12/2024, seis filtros, ~1900-5500 Å; detecção acima de 3σ nas imagens somadas em todos, menos V (p. 5-6, 22).
- ZTF: 919 observações de boa qualidade na banda r ao longo de ~4,7 anos (p. 6).
- O fluxo da componente azul segue subindo no ultravioleta; pico em comprimento de onda menor que ~2000 Å (p. 6). A componente vermelha tem pico entre ~8500 e 9500 Å (p. 5).
- Em 30/5, 1/6 e 9/7/2024 as linhas de emissão ficaram mais fortes e numerosas (p. 4).

### Ajuste dos espectros (p. 6-7)
- 212 modelos de WD × 3 tipos de anã M (M3V, M4V, M5V) = 636 combinações; todas as aceitas em 1σ usam M4V (p. 6).
- WD com atmosfera dominada por hidrogênio (tipo DA) (p. 6).
- Resultado: Teff = 39.100 ± 300 K; log g = 8,69 ± 0,04 (média de 1.000 simulações). Melhor modelo isolado: 39.250 K e log g = 8,70 (p. 7).

### Órbita (p. 7-10)
- Período da curva de luz: 0,2916 dia = 6,9984 h; valor com incerteza 0,29163810 ± 0,00000033 dia, que só inclui o erro fotométrico (p. 7). Resumo: 6,99 h. Sem sinal de eclipses (p. 8).
- Amplitude da variação ~0,2 mag na banda r (p. 3).
- Hα: semiamplitude 221,86 ± 0,34 km/s; velocidade sistêmica 10,97 ± 0,29 km/s (p. 9). Como a emissão vem da face aquecida, a semiamplitude tende a subestimar o movimento real da anã M (p. 10).
- WD e anã M se movem em sentidos opostos: binária espectroscópica de linhas duplas (p. 9).
- Origem da variação: efeito de reflexão ou irradiação. A WD aquece uma face da companheira, que está travada por maré; brilho máximo quando essa face está à vista (fase 0,5) (p. 8, 10). Modulação elipsoidal está descartada, porque teria metade do período (p. 9).
- Desvio de fase ≲0,1 entre as duas curvas, de origem incerta e sem efeito sobre as conclusões (p. 9).

### Hoje (p. 10; Tabela 2, p. 14)
- Distância: 566 (+50/−44) pc (Bailer-Jones et al. 2021).
- Anã M: 0,370 ± 0,058 M⊙ (0,044 estatístico mais 10% sistemático). A massa combina melhor com tipo M3V; o inchaço de até 12% no raio de anãs M em pares fechados pode explicar o desencontro.
- WD: 1,06 ± 0,02 M⊙; idade de resfriamento 21,87 ± 4,85 milhões de anos (10.000 sorteios; modelos de Bédard et al. 2020).
- Separação: 2,070 ± 0,023 R⊙. Razão de massas 0,35 ± 0,04.
- É "a de maior massa num par WD+MS pós-CE associado a um aglomerado". **Não é a maior WD em par desse tipo**: o gráfico da p. 12 mostra várias acima, fora de aglomerados.

### Antes (p. 11-13; Tabela 2)
- Idade do Alessi 12: 134,89 milhões de anos (Cantat-Gaudin et al. 2020); incerteza adotada pela equipe: ± 49,78 milhões de anos. COMUNICADO: "cerca de 100 milhões de anos".
- Formação da WD (e início do CE, por hipótese): idade do aglomerado menos resfriamento = 113,04 ± 50,02 milhões de anos após o nascimento do aglomerado (p. 12).
- Modelos MESA (Wilson & Nordhaus 2019) de 5,2; 5,3; 5,4; 5,5 e 5,6 M⊙. Critérios: núcleo de 1,06 ± 0,02 M⊙ e raio maior que o máximo do RGB. Resultado: 5,4 ± 0,1 M⊙ (p. 12). O resumo escreve 5,40 ± 0,10.
- Duração do AGB nesses modelos: ≈0,1 milhão de anos; crescimento do núcleo ≈0,05 M⊙ no total (p. 12).
- Separação inicial: ≈400 a 1.000 R⊙, conforme o momento do AGB (p. 13).
- Massa da anã M antes = depois, por hipótese: a escala térmica dela (10⁸-10⁹ anos) é longa demais para ganhar massa em centenas de dias (p. 11).

### Física do envelope (p. 13-17)
- αCE = Ebind/ΔEorb (p. 13).
- Sem supor mecanismo ("model-agnostic"), a eficiência depende de quando o CE começou (p. 14): raio a 99% do máximo, αCE ≈ 0,034-0,059; a 66%, ≈ 0,34-0,67; a 33%, até ≈ 1,5. Faixa total: ≈ 0,03-1,58 (p. 17, 19).
- Razão: estrela maior tem envelope mais frouxo e fácil de expulsar. Valores acima de ~1 indicam, em geral, necessidade de outra fonte de energia (p. 14).
- Modelo com convecção (Wilson & Nordhaus 2019): se a convecção leva a energia à superfície mais depressa do que a órbita encolhe, a energia escapa como luz; se a órbita encolhe mais depressa, a energia tem de empurrar o envelope (p. 14).
- Cenário A, meio do AGB: estrela com ~360-390 R⊙ (~50-55% do raio máximo), ~87,93 milhões de anos, αCE ≳ 0,99 (p. 15).
- Cenário B, fim do AGB: ~625-630 R⊙ (≳99% do máximo), ~87,97 milhões de anos, αCE ≲ 0,05 (p. 15).
- No cenário A, a convecção só vence nos ≲20% externos do envelope; no B, em ≳99% (p. 15).
- Um levantamento do céu teria distinguido os dois: com muita energia levada à superfície, a curva de luz sobe devagar, por anos, antes de um platô curto (Noughani et al.) (p. 16). ZTF e Rubin/LSST são citados.
- Literatura: valores universais em torno de 0,2-0,4; por sistema, Zorotovic et al. (2010) 0,05-4,10 (≈75 pares); De Marco et al. (2011) 0,09-33 (≈30); Torres et al. (2025) 0,09-0,98 (≈30) (p. 16-17).
- Conclusão: um valor único de αCE dificilmente descreve a diversidade real (p. 17).

### Outras origens testadas (p. 18-19)
- Fusão: WDs comuns têm ≈0,6 M⊙; as de ≈1,0 M⊙ são ≈5-10% do total; entre as de mais de 0,9 M⊙ a até 100 pc, 30-45% viriam de fusões. O Alessi12-PCE, porém, cai na relação entre massa inicial e final de 122 WDs de aglomerados (Miller et al. 2026) e na de Cummings et al. (2018): compatível com evolução de estrela única.
- Encontro casual no aglomerado: 10.000 aglomerados simulados; 307 membros prováveis; massa média 536,24 ± 22,08 M⊙; menor tempo para um encontro entre duas estrelas isoladas: 10¹¹ anos, mais que a idade do Universo. "Extremely unlikely".

## 3. Citações possíveis

Do artigo (atribuir à equipe, "escrevem os autores"):
1. "Common envelope (CE) evolution is one of the least understood, yet most important phases in the lives of binary stars." (p. 1)
2. "Most post-CE binaries are field stars without precise age determinations." (p. 2)
3. "An independent stellar age constraint is needed to accurately determine the pre-CE binary parameters and trace the full evolution of the system." (p. 2)
4. "it remains just a single example" (p. 3, sobre HZ9)
5. "even modest changes in progenitor radius can produce substantial differences in the inferred αCE" (p. 14)
6. "a single, universal value of αCE—or even a small, restricted range—is unlikely to capture the true diversity of CE outcomes in WD post-CE binaries" (p. 17)
7. "we conclude that it is extremely unlikely that Alessi12-PCE has a dynamical origin" (p. 19)
8. "This makes Alessi12-PCE an excellent benchmark to test CE physics." (p. 19)
9. "a statistically meaningful understanding of the CE physics identified and examined in this work [...] requires a larger characterized sample of systems" (p. 19)

De Steffani Grondin, no COMUNICADO (a fala saiu embaralhada no POST; usar esta):
10. "You can imagine that if you wanted to investigate this middle piece — when the common envelope actually occurred — you need to precisely know the beginning and end piece. If one of these is uncertain, then it doesn't tell you a lot about what's going on in the middle."
11. "With this time constraint in place, we can use what we know about the post-common envelope binary, along with stellar evolution models, to infer what the binary looked like before the interaction."
12. "Because binaries are so widespread in our universe, it's important to understand how these systems evolve over time."
13. "This new cluster-based framework offers a way to uncover the physics behind this brief but highly consequential phase of binary evolution."

Não há entrevista ao Universe Today: as falas do POST são as do comunicado. Atribuição: "em comunicado da Universidade da Califórnia em San Diego".

## 4. Ressalvas e limitações

Declaradas pela fonte:
- Não se sabe em que momento do AGB o CE começou; por isso αCE não pode ser determinado de forma única (p. 14).
- É um sistema só; não dá para estender o resultado a massas maiores ou menores (p. 19).
- A idade do aglomerado tem incerteza grande (± 49,78 milhões de anos), e o catálogo de origem não dá erro individual (p. 11-12).
- Hipóteses: CE coincide com a formação da WD (p. 11); a anã M não ganhou massa nem lançou jatos (p. 11), embora haja indícios disso em outros sistemas; órbita circular e rotação sincronizada no início (nota 24, p. 13).
- Queda do núcleo no fim dos modelos MESA tem origem incerta; usou-se o valor do platô (p. 12).
- Alessi 12 é pouco estudado; o cálculo de encontros amostra propriedades supostas (p. 18-19).
- Se αCE > 1 é fisicamente viável segue em disputa (p. 17).
- Linhas de emissão extras sem caracterização conclusiva (p. 21).

Inconsistências internas (registradas, não resolvidas):
- Tempo de formação: 113,04 ± 50,02 (texto, p. 12) e 113,13 ± 51,29 milhões de anos (legenda, p. 13). Usar "cerca de 113 milhões de anos".
- Período: 0,29163810 dia equivale a 6,9993 h; o texto dá 6,9984 h, o resumo 6,99 h e a Tabela 2, 6,99000 ± 0,00001 h. Usar "6,99 horas" ou "cerca de sete horas"; não citar a precisão da tabela.
- Duração do CE: "hundreds of days" (p. 1 e 11) e "hundreds of years" (nota da Tabela 2, p. 14). Usar centenas de dias.
- Hα: a legenda da p. 8 diz emissão mais forte na fase 0; o texto da p. 10 e o próprio gráfico mostram a mais forte na fase 0,5. Vale o texto.
- "Meio do AGB" são duas coisas: 66% do raio máximo no cálculo sem mecanismo (αCE 0,34-0,67) e ~50-55% no modelo convectivo (αCE ≈ 0,99). Não misturar.
- Idade no cenário A: ~87,93 (p. 15) e 87,92 milhões de anos (gráfico, p. 16).
- Faixa sem mecanismo: "≈0-1,5" (p. 16) e "≈0,03-1,58" (p. 17, 19).
- Espectros do Gemini: o gráfico da p. 21 traz três com a data 1/6/2024 e nenhum de 12/7; a Tabela A1 traz dois de 1/6 e um de 12/7. As datas do gráfico parecem deslocadas; não citar data por espectro.
- Legenda da p. 21: Fe II "2924 Å", fora da faixa descrita (4900-5400 Å); provável erro de digitação. Não citar.
- Número de exposições: 33 do Gemini e 14 do Shane no texto (p. 8), 31 e 16 na legenda (p. 8).
- No gráfico da p. 18, a estrela rosa está perto de 5,5 M⊙ (leitura aproximada); o valor adotado é 5,4.
- Última noite do Shane: 5/12 no texto (p. 4), 6/12 na Tabela A1.
- Linhas usadas nas velocidades da WD: Hβ e Hδ em quase todo o texto, Hβ e Hγ em outro trecho (p. 9).
- Noughani et al. aparece como 2024 no texto e 2026 (New Astronomy 122, 102477) na lista de referências.

Diferenças entre artigo, comunicado e post:
- O COMUNICADO fala em varredura de "centenas de estrelas" e o POST em "centenas de sistemas"; o artigo diz centenas de aglomerados, com 52 candidatos em 38 deles. Usar o artigo.
- O POST diz progenitora de "5" massas solares: é 5,4 ± 0,1.
- O POST diz que a companheira engolida acumula massa até colapsar e explodir em supernova: **errado**. A companheira aqui é uma anã vermelha que, por hipótese do artigo, saiu com a mesma massa. Quem pode explodir como tipo Ia é uma anã branca, em outros sistemas e sob certas condições.
- O POST fala em "explosões violentas" no CE: não é o que o artigo descreve; o envelope é expulso pela energia da órbita.
- O artigo **não diz qual será o futuro do Alessi12-PCE** e não afirma que ele vá explodir. A soma das massas atuais (1,43 M⊙) está perto do limite de Chandrasekhar por coincidência; não sugerir que isso preveja supernova.

## 5. Mapa de contexto (FONTE)

- Paczynski (1976): proposta clássica do envelope comum. Webbink (1984): formalismo de energia.
- Passy et al. (2012), Ricker & Taam (2012), Ivanova et al. (2013): simulações e revisão; Röpke & De Marco (2023): revisão das simulações.
- Wilson & Nordhaus (2019, 2020, 2022): modelo com convecção, que reproduz pares WD+anã M de período menor que um dia, pares de WDs e binárias de grande massa (p. 15).
- Toonen et al. (2017): modelos de população têm dificuldade para reproduzir esses períodos.
- Stauffer (1987) e Young & Capps (1971): V471 Tau e HZ9.
- Grondin et al. (2024): catálogo de candidatos em aglomerados.
- Próximos passos: buscar mais pares em aglomerados, com vários valores de massa e separação; amostra já em preparação (p. 19); outros métodos para a massa da WD (p. 10); observar CEs em curso com o Rubin (p. 16, 19). A recomendação final é que simulações e estudos de população discutam essas nuances (p. 19).
- Financiamento: NSF (EUA) e NSERC (Canadá). O Gemini tem participação do Brasil, pelo ministério da Ciência (agradecimentos, p. 20). Os autores declaram uso de IA (Claude, da Anthropic) para pequenos ajustes de redação e de visualização de dados (p. 20).

## 6. Conceitos para o leitor leigo

- **Envelope comum.** FONTE: a gigante engole a companheira; o arrasto encolhe a órbita; o envelope é expulso ou as estrelas se fundem. CONTEXTO: "envelope" são as camadas externas de gás, muito rarefeitas, em volta de um núcleo pequeno e denso; por isso a companheira consegue orbitar lá dentro sem ser destruída de imediato.
- **Eficiência αCE.** FONTE: fração da energia liberada pelo encolhimento da órbita que serve para desprender o envelope. CONTEXTO: quando duas estrelas se aproximam, a órbita libera energia, como um objeto que cai. Se tudo empurra o gás, a eficiência é 1; se 95% escapam como luz, é 0,05, e a órbita precisa encolher mais para fazer o mesmo serviço.
- **Anã branca.** CONTEXTO: núcleo que resta de estrelas de massa baixa e intermediária quando param de fundir elementos; tem massa comparável à do Sol e tamanho comparável ao da Terra. Sem fonte de energia nova, esfria aos poucos, e a temperatura funciona como relógio. Acima de ~1,4 massa solar (limite de Chandrasekhar), não se sustenta.
- **Anã vermelha M4V.** CONTEXTO: estrela pequena, fria e avermelhada, da classe mais numerosa da Galáxia; "V" indica que ainda funde hidrogênio no núcleo.
- **Ramo assintótico das gigantes (AGB).** CONTEXTO: última fase de gigante de estrelas como a progenitora, com núcleo de carbono e oxigênio (ou, nas mais pesadas, oxigênio e neônio) e camadas de hélio e hidrogênio em fusão ao redor. FONTE: nela o raio passa de 600 R⊙ e a fase dura ≈0,1 milhão de anos nestes modelos.
- **Aglomerado aberto como relógio.** CONTEXTO: as estrelas nascem da mesma nuvem, quase ao mesmo tempo. As de maior massa morrem primeiro; ver quais já saíram da sequência principal dá a idade do grupo. FONTE: idade do grupo menos tempo de resfriamento = quanto a estrela original viveu.
- **Lóbulo de Roche.** CONTEXTO: região em volta de cada estrela de um par em que a gravidade dela domina; gás que passa dali pode cair na vizinha.
- **Convecção.** CONTEXTO: transporte de calor pelo movimento do próprio fluido, como água em fervura. FONTE: no envelope, pode levar a energia da órbita à superfície antes que ela empurre o gás.
- **Velocidade radial.** CONTEXTO: a luz de uma fonte que se aproxima desloca-se para o azul; a que se afasta, para o vermelho. A medida repetida revela a órbita.
- **Supernova do tipo Ia.** COMUNICADO: explosão de uma anã branca que recebe massa da companheira ou se funde com ela. CONTEXTO: é uma das razões gerais para estudar o CE, não o destino demonstrado deste par.
- **Paralaxe e movimento próprio.** CONTEXTO: pequeno vaivém aparente de uma estrela causado pela órbita da Terra (dá a distância) e deslocamento dela no céu (diz com quem ela viaja).

Contas da redação (atribuir à reportagem):
- 566 pc ≈ 1.850 anos-luz.
- 2,07 R⊙ ≈ 1,44 milhão de km, menos de quatro vezes a distância Terra-Lua (≈3,75).
- 400-1.000 R⊙ ≈ 1,9-4,7 unidades astronômicas; a órbita encolheu por um fator de ~190 a ~480.
- 360-390 R⊙ ≈ 1,7-1,8 UA; 625-630 R⊙ ≈ 2,9 UA: no lugar do Sol, a estrela passaria da órbita de Marte (1,52 UA) nos dois casos.
- Entre os cenários A e B passam ~40 mil anos (87,93 e 87,97 milhões de anos).
- 87,9 + 21,9 ≈ 110 milhões de anos: idade total implícita do sistema, dentro da incerteza da idade do aglomerado e perto dos "cerca de 100 milhões" do comunicado.
- log g = 8,69 ≈ 500 mil vezes a gravidade na superfície da Terra.
- 1,06 M⊙ de 5,4 M⊙: a estrela perdeu ~80% da massa.
- 221,86 km/s ≈ 800 mil km/h.
- Posição no céu (20h46, +24°38'): constelação da Raposa (Vulpecula), inferida pelas coordenadas; o artigo não cita constelação.

## 7. Analogias e cenas de abertura

Analogias:
1. Filme com o meio perdido: só restam a primeira e a última cena, e é preciso deduzir o que houve entre elas (ecoa a fala de Grondin sobre começo, meio e fim).
2. αCE como panela em fogo alto: tampada, o vapor empurra a tampa; destampada, a energia escapa e a tampa não se move. Na estrela, a convecção é o que "destampa".
3. Aglomerado como turma de escola: basta saber o ano de matrícula para conhecer a idade de todos, até do aluno que mudou de aparência. Cuidado: idade aproximada, com incerteza de dezenas de milhões de anos.

Cenas:
1. O sistema hoje: uma estrela do tamanho da Terra e massa de Sol ilumina sempre a mesma face da vizinha, e o par completa uma volta em menos tempo que uma noite de sono.
2. O momento do engolimento, há cerca de 22 milhões de anos segundo a idade de resfriamento: uma gigante maior que a órbita de Marte alcança a anã vermelha (deixar claro que é reconstrução por modelo).
3. A busca: um algoritmo varre centenas de aglomerados, separa 52 candidatos, e um deles é o mais azul da lista.

## 8. Inventário visual

O artigo tem 11 figuras (dez numeradas e a A1), todas recortadas do PDF a 300 dpi. Três ilustrações externas completam a série. As legendas originais integrais estão em figuras.json, campo legenda_original.

| Arquivo | Rótulo original | Página | O que mostra |
|---|---|---|---|
| fig01.png | Figure 1 | 4 | posição, movimento próprio e paralaxe do par em relação ao aglomerado |
| fig02.png | Figure 2 | 5 | distribuição de energia do ultravioleta ao infravermelho e espectro do Keck |
| fig03.png | Figure 3 | 7 | ajuste dos modelos de anã branca e anã M4V |
| fig04.png | Figure 4 | 8 | esquema da irradiação, curva de luz e velocidades |
| fig05.png | Figure 5 | 11 | idade de resfriamento e massa da anã branca |
| fig06.png | Figure 6 | 12 | período orbital por massa da anã branca, em comparação com outros pares |
| fig07.png | Figure 7 | 13 | evolução dos modelos de 5,2 a 5,6 massas solares |
| fig08.png | Figure 8 | 16 | eficiência, separação final e balanço de energia dos dois cenários |
| fig09.png | Figure 9 | 17 | eficiências deste e de outros trabalhos |
| fig10.png | Figure 10 | 18 | relação entre massa inicial e massa final |
| fig11.png | Figure A1 | 21 | nove espectros do Gemini Norte |
| fig12.png | ilustração de Sasha Levina/UC San Diego | comunicado | concepção do Alessi12-PCE; direitos reservados, uso com crédito |
| fig13.png | ilustração da NASA, via Universe Today | post | binária simbiótica; **não é envelope comum**, apesar da legenda do post |
| fig14.png | NASA, ESA, Leah Hustak/STScI | página do Hubble | supernova 2013ge, de estrela de grande massa; **não é do tipo Ia** |

Se fig13 e fig14 entrarem na matéria, o texto em volta não pode sugerir que mostrem o envelope comum nem o futuro do Alessi12-PCE. A página original da fig13 na NASA não foi localizada; o crédito é o do Universe Today.

## 9. Imagens acrescentadas

Total: 15 imagens. As três do post do Universe Today já estavam na série: ut01 é a fig12 (versão da UC San Diego), ut02 é a fig13 e ut03 é a fig14 (versão maior, da página do Hubble).

| Arquivo | Origem | Licença | Onde rende mais |
|---|---|---|---|
| fig15.png | "Sunset and Shadow", NOIRLab, https://noirlab.edu/public/images/iotw2133a/ (crédito: International Gemini Observatory/NOIRLab/NSF/AURA/J. Chu, divulgada em 2021) | CC BY 4.0, lida na página de direitos do NOIRLab | trecho das observações: os nove espectros do Gemini Norte em 2024 e a medida do movimento das duas estrelas (perto da fig04 ou da fig11) |

É foto de arquivo do telescópio, não das noites de observação do estudo.

De fora: a versão sem rótulos da ilustração de Sasha Levina, que repete a fig12.
