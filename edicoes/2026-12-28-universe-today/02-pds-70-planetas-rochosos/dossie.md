# Dossiê: PDS 70, uma versão em escala do Sistema Solar jovem

Páginas "p. N" são do artigo na versão da revista. M⊕ = massa da Terra; M⊙ = massa do Sol; MJup = massa de Júpiter; au = unidade astronômica; My/Myr = milhão de anos.

## 1. Fato central

Em artigo publicado em 7 de dezembro de 2026 na *The Astrophysical Journal Letters*, Rogerio Deienno e David Nesvorný (Southwest Research Institute, Boulder, EUA) e Alessandro Morbidelli (Collège de France e Observatoire de la Côte d'Azur, França) mostram, com 150 **simulações** de computador, que as colisões entre os corpos que formaram Mercúrio, Vênus, Terra e Marte manteriam poeira em produção contínua na região interna do Sistema Solar; a massa estimada fica abaixo, mas perto do limite inferior, da medida com o ALMA no disco interno de PDS 70, o que leva os autores a propor que o Sistema Solar jovem pareceria ao ALMA uma versão mais tênue daquele sistema.

**Natureza do resultado:** simulação e comparação com medidas já publicadas por outros. A equipe não fez observações. Nenhum planeta rochoso foi observado em PDS 70: o que se observa é poeira.

## 2. Inventário de dados

### Registro (p. 1)
- *The Astrophysical Journal Letters*, 1013:L7 (7 p.); a edição traz a data 10 de dezembro de 2026. Recebido 22/9/2026; revisto 28/10/2026; aceito 4/11/2026; publicado 7/12/2026. Acesso aberto, CC BY 4.0.
- arXiv:2612.13102, enviado em 8/12/2026, já como publicado.
- Afiliações: Deienno e Nesvorný, Solar System Science & Exploration Division, SwRI, Boulder, Colorado; Morbidelli, Collège de France (Paris) e Département Lagrange, Observatoire de la Côte d'Azur (Nice).

### Resumo (p. 1)
- Dois anéis quimicamente distintos de material não carbonáceo (NC) na região terrestre, ambos internos a ≈2 au, e pelo menos um reservatório externo carbonáceo (CC), de onde saíram os planetas gigantes.
- Taxa mediana de produção de poeira: 0.03–0.14 M⊕ My⁻¹ (até 0.13–0.34 M⊕ My⁻¹).
- Massa de poeira que poderia sobreviver em estado estacionário, em escala de um milhão de anos: "could reach 0.01–0.03 M⊕".
- Massa de poeira no disco interno de PDS 70: 0.04–0.31 M⊕.

### 1. Introdução (p. 1–2)
- Anéis e lacunas são onipresentes em discos protoplanetários de alta resolução (Andrews et al. 2018); costumam ser lidos como armadilhas de poeira em máximos de pressão (Pinte et al. 2023).
- Dicotomia isotópica NC/CC em meteoritos de ferro: pelo menos dois reservatórios parcialmente isolados por vários milhões de anos (Kruijer et al. 2017).
- Quadro anterior: um anel interno NC de ≈0.3 au de largura para os planetas terrestres (Hansen 2009); anel externo rico em CC para os núcleos dos gigantes (Morbidelli et al. 2022).
- Por que dois anéis internos: a Terra é um extremo em quase todos os sistemas isotópicos medidos e dificilmente se monta com meteoritos conhecidos (Burkhardt et al. 2021); Marte é mais oxidado e Mercúrio mais reduzido que a Terra (McCoy et al. 2022; Grewal et al. 2024). É difícil conciliar isso com um só anel homogêneo (Dale et al. 2025).
- Cenário: Mercúrio, Vênus e Terra vêm sobretudo de reservatório interno reduzido, a menos de ≈0.7 au, provavelmente sem amostra entre os meteoritos; Marte, de anel mais oxidado, além de ≈1.5 au, semelhante aos condritos ordinários (Nesvorný et al. 2025; Goldberg et al. 2026).
- Disco esvaziado por ventos magnéticos (Suzuki et al. 2016) leva à migração convergente dos protoplanetas (Ogihara et al. 2024), chave para reproduzir órbitas e massas, em especial a separação Vênus-Terra.
- Premissa: Júpiter já fechou por completo a chegada de poeira do Sistema Solar externo (Kruijer et al. 2020; Morbidelli et al. 2022).

### PDS 70, dados citados de outros trabalhos (p. 2)
- Estrela T Tauri tipo K7; massa 0.76 ± 0.02 M⊙; idade 5.4 ± 1.0 Myr (Müller et al. 2018; Haffert et al. 2019).
- Região de formação estelar Sco-Cen; distância 112.39 ± 0.24 pc.
- Disco interno: "presumably depleted of primordial dust" (Perotti et al. 2023); subestruturado; borda externa em 11–16 au (Casassus & Cárcamo 2022); poeira 0.04–0.31 M⊕ (Fasano et al. 2025).
- Cavidade: ≈50 au de raio (Keppler et al. 2018), com apenas ≈1% da densidade de poeira do disco externo (Wahhaj et al. 2024).
- Disco externo: até ≈100 au; pico da densidade superficial de gás perto de 75 au (Portilla-Revelo et al. 2023).
- PDS 70 b em ≈20 au e PDS 70 c em ≈34 au, confirmados, "likely blocking the dust influx from the outer to the inner disk".
- Disco circumplanetário variável em torno de c (Isella et al. 2019; Benisty et al. 2021; Casassus & Cárcamo 2022).
- O artigo **não dá a massa de b nem de c**.

### 2. Métodos (p. 2–3)
- Do planetesimal ao protoplaneta, por 5 My após as inclusões ricas em cálcio e alumínio (CAI), dentro da nebulosa solar; duração compatível com o paleomagnetismo (Weiss et al. 2021) e com a idade de PDS 70.
- Distribuição inicial: a do melhor caso de Nesvorný et al. (2025), "model203".
- Júpiter e Saturno incluídos, em ressonância 3:2, órbitas quase circulares e planas, Júpiter em ≈5.47 au.
- Gás em decaimento exponencial, com escala de 1, 2 e 3 My, uniforme no disco (simplificação declarada).
- Código LIPAD (Levison et al. 2012), N-corpos lagrangiano, com lei de colisões de Benz & Asphaug (1999). Traçadores: cada partícula representa muitos planetesimais de tamanho e órbita parecidos.
- Traçador: massa 0.005 M⊕; densidade 3 g cm⁻³. Quando um traçador passa a representar um só corpo, vira embrião e interage por completo.
- **Definição de poeira:** todo corpo moído até menos de 1 m de diâmetro sai da simulação e é contado como poeira. Tudo acima de 1 m segue ativo.
- Massa inicial: anel interno 1.40–2.40 M⊕; externo 0.70–1.70 M⊕; passos de 0.25 M⊕ (cinco valores por anel). O melhor caso de 2025 usava 1.40 e 0.70 M⊕.
- Tamanhos iniciais: (i) q = 0, todos com 100 km; (ii) q = 4.5 entre 100 e 1000 km e q = 1.5 abaixo de 100 km. São "the two most accepted predictions" de simulações de instabilidade de fluxo (*streaming instability*).
- Efeito de pedregulhos (*pebbles*) não incluído.

### 3. Resultados (p. 3–5)
- 150 simulações: 5 × 5 massas, 2 distribuições, 3 tempos do gás.
- No exemplo mostrado (2.40 e 0.95 M⊕; q = 0), a distribuição final reproduz em linhas gerais massas e órbitas dos planetas reais; as 150 mostram tendência semelhante de massa por distância. Protoplaneta = mais de 0.01 M⊕.
- Nesvorný et al. (2025) seguiram o sistema por mais ≈100–200 My. Aqui a conta para em 5 My: os planetas ainda **não** estão prontos.
- Planetesimais sobreviventes, sobretudo do anel externo: provável origem de crateras dos mundos terrestres (Brasser et al. 2020; Nesvorný et al. 2023).
- Mais corpos pequenos no início dão mais poeira: fator de alguns no anel interno, fator maior no externo.
- O anel interno pode produzir até uma ordem de grandeza mais que o externo com q = 0; só alguns fatores com q = 4.5. A taxa de colisão cai com o cubo da distância à estrela e cresce com a massa do disco.
- O tempo de dissipação do gás tem efeito mínimo.
- Após 2 My: q = 0, mediana 0.03–0.05 M⊕ My⁻¹ (limite superior 0.13–0.18); q = 4.5, mediana 0.07–0.14 M⊕ My⁻¹ (limite superior 0.15–0.34). Mínimo: pode chegar a zero com q = 0 (poucos casos, discos de pouca massa); 0.01–0.05 com q = 4.5.
- Leitura **aproximada** do gráfico: no primeiro milhão de anos, medianas perto de 0.7 (q = 0) e 1 M⊕ My⁻¹ (q = 4.5).
- Deriva: velocidade do som ≈1500 m s⁻¹; fragmentação a 1 m s⁻¹; H/r ≈ 0.05; η ≈ 1.8 × 10⁻³. Sobrevivência máxima quando acreção de gás e deriva se igualam, com α ≈ 5 × 10⁻⁴; velocidade ≈10⁻⁵ au por ano.
- Um grão produzido perto de 1 au leva cerca de 0.1 My para cair na estrela. Os autores interpretam "optimistically" que a massa presente é cerca de um décimo da produzida por milhão de anos.
- PDS 70 tem "about 10 times" essa massa (p. 5). Causas possíveis: mais massa em planetesimais; gás muito rarefeito em PDS 70, que alonga a vida da poeira.

### 4. Conclusões (p. 5–7)
- A partir de ≈2 My após as CAI, o Sistema Solar teria mantido até ≈0.01–0.03 M⊕ de poeira de colisões e pareceria ao ALMA uma versão mais fraca de PDS 70: (i) poeira interna de planetas terrestres em crescimento; (ii) gigantes numa cavidade, mais longe, barrando a poeira externa.
- Terceiro planeta **candidato**, PDS 70 d, em torno de 13 au (Christiaens et al. 2024; Hammond et al. 2025). Estruturas de poeira sugerem possível gigante adicional de ≈3 MJup, interno a b; pode ser só subestrutura do disco (Balsalobre-Ruza et al. 2026).
- Apoio: NASA Emerging Worlds (80NSSC25K0348) e Exoplanet Research (80NSSC24K0148); ERC "HolyEarth" (101019380); CLOE/SSERVI da NASA (80NSSC23M0176); Collège de France.

### Comunicado do SwRI, 7/12/2026
- PDS 70 a 370 anos-luz, na constelação do Centauro; idade 5,4 milhões de anos. b à distância de Urano e c à de Netuno. O comunicado fala em "three times" e "twice the size of Jupiter".

## 3. Citações possíveis

Do artigo (atribuir aos autores):
1. "Our modeling provides a first one-to-one quantitative comparison of the solar system early stages to the observed protoplanetary disk PDS 70." (p. 2)
2. "Our results indicate that dust production in the terrestrial region reaches a sustained steady state." (p. 2)
3. "We acknowledge that this is a simplification, but leave the implementation of self-consistent evolution for future work." (p. 2)
4. "We can only compute the dust production rates, but we cannot estimate the dust residence time or dust size distribution." (p. 4)
5. "This difference in observed mass is expected, as the higher amount of dust in PDS 70 may be due to a larger mass in the colliding planetesimal population." (p. 5)
6. "We do not expect PSD 70 to be a system exactly like the solar system." (p. 6; "PSD" é erro de digitação do original)
7. "It is therefore not necessarily true that we should expect PDS 70 to have solar system–like terrestrial planets forming near 1 au." (p. 6)
8. "Nonetheless, we can arguably say that the dust observed in the PDS 70 inner cavity is fragment-generated dust produced during terrestrial planet accretion." (p. 6)
9. "…this work provides, for the first time, evidence that PDS 70 is a scaled version of the solar system, i.e., given the right proportions, the closest analog of the early solar system to be observed." (p. 6–7)

De Deienno, só como "disse Deienno no comunicado do SwRI":
10. "Inside the orbit of these two gas giants is a detectable ring of dust, providing evidence of further planet formation."
11. "Our simulations indicate that terrestrial planet formation can generate a sustained population of dust. Our early solar system may have looked like a fainter, smaller-scale version of PDS 70 while Earth, Venus, Mars and Mercury were forming."
12. "Likewise, the inner disc of dust is likely held in place by other protoplanets in early stages of formation. Otherwise, the star would have consumed the dust. The fact that we see an inner ring of dust around PDS 70 tells us that planets could be growing there. Our models indicate that growing planets produce a lot of dust from collisions during their early stages of formation."

Não há entrevista exclusiva ao Universe Today: a fala do post vem do comunicado.

## 4. Ressalvas da própria fonte

- A simulação para em corpos de 1 m; a dinâmica da poeira e o tamanho dos grãos não são calculados. A massa sobrevivente é estimativa separada, chamada de otimista (p. 4–5).
- Evolução magnética do disco não é autoconsistente; gás decai por igual em todo o disco (p. 2).
- Acreção de pedregulhos fora da conta; os autores esperam compensação, mas pedem trabalho futuro para verificar se os valores se mantêm (p. 3–4).
- O isolamento dos anéis internos é premissa, não resultado (p. 1–2).
- O disco interno de PDS 70 se estende muito além de 1 au, e a produção de poeira depende fortemente da distância. Não se calculou a massa inicial necessária para gerar a poeira observada tão longe; pode haver superterras em formação ali (p. 6).
- Pode haver um terceiro gigante, e b e c estão muito mais longe da estrela que Júpiter e Saturno do Sol (p. 6).
- Essas ressalvas "make it difficult to directly compare the fine structures" dos dois sistemas (p. 6).

## 5. Mapa de contexto

Citados pela fonte:
- Hansen (2009), planetas terrestres a partir de anel estreito; Kruijer et al. (2017), dois reservatórios de meteoritos; Andrews et al. (2018), anéis comuns no ALMA; Nesvorný et al. (2025), modelo de duas fontes; Izidoro et al. (2022) e Lichtenberg et al. (2021), ligação entre anéis e arquitetura do Sistema Solar; Weiss et al. (2021), duração da nebulosa.
- Próximos passos: incluir pedregulhos e evolução magnética do disco; estimar o disco necessário para gerar a poeira de PDS 70 a maiores distâncias; novas observações sobre o possível terceiro gigante.

Apuração externa (resumos ou textos consultados no arXiv e no ESO):
- PDS 70 b: Keppler et al. (2018, arXiv:1806.11568), com VLT/SPHERE, NaCo e Gemini/NICI, a cerca de 22 au projetados. ESO, 2/7/2018: "first confirmed image of a planet caught in the act of forming"; massa "a few times that of Jupiter"; cerca de 1000 °C.
- PDS 70 c: Haffert et al. (2019, arXiv:1906.01486), com VLT/MUSE, por emissão de hidrogênio (H-alfa). **O ALMA não descobriu nem "confirmou" b e c.** Nesse artigo: b com 4–17 MJup e c com 4–12 MJup, este talvez superestimado.
- Massas dinâmicas: Trevascus et al. (2025, arXiv:2504.11210), com VLTI/GRAVITY: limites superiores (2σ) de 4.9 MJup para b e 13.6 MJup para c; as massas seguem "poorly constrained". Redação segura: "algumas vezes a massa de Júpiter", ou "o comunicado do SwRI fala em cerca de três e duas vezes Júpiter".
- ALMA: Benisty et al. (2021, arXiv:2108.07123) viram o disco ao redor de c e um disco interno a menos de 18 au, com emissão que "could result from small micron-sized grains transported from the outer disk through the orbits of b and c".
- **Contraponto importante:** Sierra et al. (2025, arXiv:2507.09402), com ALMA banda 9, dizem que os dados "confirm the presence of pebble flux through the disc gap". Ou seja, há interpretação concorrente: parte da poeira interna pode vir de fora, o oposto da premissa de bloqueio. O artigo novo não cita Sierra et al. nem discute essa origem alternativa.
- Água: Perotti et al. (2023, arXiv:2307.12040), com o Webb, acharam vapor d'água no disco interno; planetas terrestres que se formem ali teriam acesso a água. Também cogitam reposição de poeira fina a partir do disco externo.
- Fasano et al. (2025, arXiv:2506.11709): a massa 0.04–0.31 M⊕ vem de dados de arquivo do ALMA de 2019, 2021 e 2023. A medida não é da equipe de Deienno.
- Balsalobre-Ruza et al. (2026, arXiv:2606.26381): dois aglomerados internos de poeira e sinal marginal (3σ) compatível com planeta de ~3 MJup.
- Ligação de Deienno com o Brasil: em artigo de 2014 (arXiv:1405.1880), nota de rodapé o situa "presently at Instituto Nacional de Pesquisas Espaciais, São José dos Campos, SP, Brazil", com coautor da Unesp de Rio Claro. Isso confirma passagem pelo INPE em 2014. Nacionalidade e formação: não confirmadas; não escrever "brasileiro" só com base nisso.

## 6. Lacunas para o leitor leigo

- **Disco protoplanetário.** CONTEXTO: disco de gás e poeira que sobra em volta de uma estrela recém-nascida; dele saem os planetas. Dura poucos milhões de anos.
- **Estrela T Tauri.** CONTEXTO: estrela jovem de massa parecida com a do Sol ou menor, que ainda se contrai e não iniciou de forma estável a fusão do hidrogênio.
- **ALMA e por que vê poeira.** CONTEXTO: rede de 66 antenas no deserto do Atacama que capta ondas milimétricas, faixa em que grãos frios brilham. Vê grãos, não corpos de quilômetros nem planetas rochosos pequenos.
- **Unidade astronômica.** CONTEXTO: distância média Terra-Sol, cerca de 150 milhões de km. Urano fica a cerca de 19 e Netuno a cerca de 30.
- **Planetesimal, embrião, protoplaneta.** FONTE: planetesimais de 100 km ou mais como ponto de partida; protoplaneta acima de 0.01 M⊕. CONTEXTO: 0,01 massa da Terra é pouco menos que a massa da Lua (0,0123).
- **Por que a poeira deveria sumir.** FONTE: grão a 1 au cai na estrela em cerca de 0.1 My. CONTEXTO: o gás gira um pouco mais devagar que os sólidos; o vento contrário freia os grãos, que espiralam para dentro. Logo, poeira visível numa estrela de 5 milhões de anos pede reposição ou barreira.
- **Estado estacionário.** CONTEXTO: entra tanto quanto sai, e a quantidade presente fica estável, como o nível de uma pia com torneira aberta e ralo aberto.
- **Dicotomia NC/CC.** FONTE: dois grupos de meteoritos com isótopos distintos indicam reservatórios isolados. CONTEXTO: isótopos são versões do mesmo elemento com massas diferentes; as proporções funcionam como certidão de origem.
- **Reduzido e oxidado.** CONTEXTO: material reduzido tem mais ferro metálico; oxidado, mais ferro ligado a oxigênio.
- **Simulação de N-corpos e traçadores.** FONTE: cada partícula representa muitos corpos. CONTEXTO: a gravidade de cada corpo é calculada passo a passo; com milhões deles, só amostras representativas cabem no computador.
- **Distribuição de tamanhos (q).** CONTEXTO: diz quantos corpos pequenos há para cada grande; q maior, mais pequenos.
- **CAI.** CONTEXTO: grãos claros em meteoritos, os sólidos mais antigos datados do Sistema Solar, com cerca de 4,567 bilhões de anos; marcam o instante zero.
- **Migração convergente.** CONTEXTO: o gás empurra os protoplanetas; se quem está dentro anda para fora e quem está fora anda para dentro, juntam-se.
- **Imageamento direto e coronógrafo.** CONTEXTO: mascara-se a estrela para enxergar o planeta fraco ao lado.

## 7. Analogias e cenas de abertura

Analogias:
1. A pia com torneira e ralo abertos: o nível constante esconde um fluxo contínuo (estado estacionário).
2. A serragem de uma oficina: não se vê o móvel, mas o pó no chão indica que alguém trabalha. Limite: há outra explicação possível para o pó.
3. O moinho: planetesimais são o grão, os protoplanetas agitam a mó, a poeira é a farinha.

Cenas:
1. Um astrônomo em outra estrela, há mais de 4,5 bilhões de anos, aponta um ALMA imaginário para o Sol: não vê a Terra, vê um borrão tênue de poeira dentro de uma cavidade.
2. A imagem do ALMA de 2021: o anel brilhante, e no meio uma mancha pálida que não deveria durar.
3. O choque entre dois corpos de cem quilômetros perto da órbita atual de Vênus, e os estilhaços moídos até virar pó.

## 8. Inventário visual

Do artigo (quatro figuras; não há apêndice, esquema, tabela nem resumo gráfico):

- **fig01, Figure 1, p. 3.** The initial radial distribution of terrestrial planetesimals in the successful two-source model203 from D. Nesvorný et al. (2025). All of our simulations adopt this same initial planetesimal radial distribution.
- **fig02, Figure 2, p. 3.** Representative case of one of our simulations. The initial distribution of planetesimals (Figure 1) is in blue with labels showing their initial Minner and Mouter masses. At T = 5 My (end of simulation), protoplanets (M > 0.01 M⊕) are represented by black (inner ring) and red (outer ring) symbols. Leftover planetesimal tracers are represented by multicolored symbols with masses scaled as mp = Mtr/np (Section 2), and np shown in the color bar. Point sizes are scaled to the mass of each object. Green squares demarcate the real terrestrial planets. q = 0 and D = 100 km assumed for the initial SFDs of inner and outer rings.
- **fig03, Figure 3, p. 5.** Median of the total mass produced in dust for each Minner (top panels) and each Mouter (bottom panels). Note the differences in the y-axis limits. Error bars are limited by the maximum and minimum values of total mass produced in dust over all simulations for each (Minner, Mouter) disk combination. Different colors are for different initial SFD slopes (see legend). Each panel from left to right represents a different gas-disk decay. Shaded regions in yellow are just to visually separate between cases (different Mdisk, especially for the numerical values not shown in the x-axis). Symbols for the same Mdisk case are offset in M⊕ to avoid overlap, i.e., each group of green and blue symbols represents one Mdisk case.
- **fig04, Figure 4, p. 5.** Median of the total mass produced in dust over all Mdisk = Minner + Mouter runs shown in Figure 3 (top and bottom panels combined) for q = 0 (green; left panel) and q = 4.5 (blue; right panel) in every 1 My time interval. Shaded regions limit the corresponding maximum and minimum values of dust produced for each time interval.

De acervo (legendas originais integrais em figuras.json):

- **fig05**, PDS 70 pelo ALMA, ESO eso2111b, 22/7/2021, https://www.eso.org/public/images/eso2111b/
- **fig06**, PDS 70 b pelo SPHERE, ESO eso1821a, 2/7/2018, https://www.eso.org/public/images/eso1821a/
- **fig07**, HL Tauri pelo ALMA, ESO eso1436a, 6/11/2014, https://www.eso.org/public/images/eso1436a/

A imagem do ALMA é a mesma do post do Universe Today e do comunicado do SwRI, que a creditam à NASA. O crédito correto, confirmado na página do ESO, é ALMA (ESO/NAOJ/NRAO)/Benisty et al. A versão do ESO tem o disco no mesmo tamanho em pixels, sem marca d'água e com licença CC BY 4.0.

## 9. Dúvidas e alertas para a redação

1. **De onde sai 0.01–0.03 M⊕.** Um décimo da taxa **mediana** (0.03–0.14) daria 0.003–0.014 M⊕; 0.01–0.03 corresponde a um décimo dos **limites superiores** (0.13–0.34). Conta da redação, compatível com o "up to" da p. 6 e o "could reach" do resumo. Escrever "até 0,01 a 0,03", nunca como valor típico.
2. **"Closely matching" contra "10 vezes".** O resumo fala em valor próximo do limite inferior de PDS 70 (0.03 contra 0.04); o corpo (p. 5) diz que PDS 70 tem cerca de dez vezes mais poeira. Informar os dois; as faixas não se sobrepõem.
3. **"Limites superiores" das taxas** são os maiores valores entre as simulações, não limites estatísticos.
4. **"Estado estacionário" é aproximado:** com q = 4.5, a mediana cai de cerca de 0.14 para 0.07 entre 2 e 5 My.
5. "Primeira evidência" e "análogo mais próximo" são afirmações dos autores; atribuir. O "arguably" da p. 6 marca argumento, não demonstração. O estudo mostra que o mecanismo **pode** gerar poeira, não que gerou a de PDS 70.
6. **Sentido da escala:** PDS 70 é a versão ampliada; o Sistema Solar jovem, a menor e mais tênue.
7. **Erros do post a não repetir:** a equipe não observou com o ALMA; o ALMA não confirmou b e c; "duas e três vezes o tamanho" está com a ordem trocada em relação ao comunicado (b, cerca de três; c, cerca de duas) e deve ser massa. O texto comum do comunicado também diz "size".
8. **Distância:** 112.39 pc equivalem a cerca de 367 anos-luz (conta da redação); o SwRI arredonda para 370 e o ESO diz "nearly 400".
9. Borda do disco interno varia com a fonte: 11–16 au no artigo; menos de 18 au em Benisty et al. (2021).
10. O artigo escreve "PDS70" no título, "PDS 70" no texto e "PSD 70" duas vezes, por engano, na p. 6. Usar "PDS 70".
11. A frase "extends much farther than 1 au, as in the solar system" (p. 6) é ambígua; o contexto indica que 1 au é a escala do Sistema Solar, e PDS 70 vai bem além.
12. A matéria sobre anéis em exoplanetas desta edição cita PDS 70 c como candidato a ter anéis; não confundir com o disco circumplanetário.
13. **Acréscimo da checagem: terceiro planeta anunciado.** PDS 70 e, do Gaia DR4 (ESA, 2/12/2026; arXiv:2612.06171, aceito na A&A em 27/11/2026): 9.2 +1.4/−1.1 MJup, 1.76 ± 0.04 au, P = 865 ± 26 d. O artigo de Deienno e colegas, aceito em 4/11, não o cita. Escrever "dois gigantes" só como a descrição do artigo; não confundir com o candidato PDS 70 d (13 au), hoje interpretado como aglomerado de poeira.

## 10. Imagens acrescentadas

Total: oito imagens, quatro do artigo e quatro do acervo do ESO. As do ESO saem sob CC BY 4.0, conforme https://www.eso.org/public/outreach/copyright/, com o crédito visível.

- **fig05**, PDS 70 pelo ALMA (Benisty et al. 2021), https://www.eso.org/public/images/eso2111b/ , CC BY 4.0. É a mesma imagem do post do Universe Today, que por isso não entra de novo. Rende mais na abertura ou junto da descrição do disco interno, a mancha tênue no centro.
- **fig06**, PDS 70 b pelo SPHERE (2018), https://www.eso.org/public/images/eso1821a/ , CC BY 4.0. Junto da apresentação dos dois planetas gigantes e da descoberta de b.
- **fig07**, HL Tauri pelo ALMA (2014), https://www.eso.org/public/images/eso1436a/ , CC BY 4.0. Junto da explicação de que discos jovens têm anéis e reservatórios separados. Não é PDS 70: a legenda precisa manter o nome da estrela.
- **fig08**, antenas do ALMA vistas do ar (dezembro de 2012), https://www.eso.org/public/images/eso1312a/ , CC BY 4.0. Junto da explicação de como se mede a poeira e do que o ALMA vê e não vê. Ilustra o instrumento, não as observações de PDS 70.

A fig04 foi trocada pelo arquivo original dos autores, depositado no arXiv (1426 x 790 pixels).
