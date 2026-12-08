# Dossiê — Entrega de cometas em sistemas planetários compactos

Fonte principal: Chambers, J. & Kanodia, S. (2026). "Evidence that Comet Delivery in Compact Planetary Systems Is Stellar-Mass Independent". arXiv:2612.00499v1 [astro-ph.EP], enviado em 30 de novembro de 2026. Aceito para publicação em The Astrophysical Journal, segundo o campo Comments do arXiv ("Accepted for publication in the Astrophysical Journal"). Ainda sem volume, páginas nem DOI da revista: não escrever "publicado". DOI do arXiv: 10.48550/arXiv.2612.00499. Licença da versão do arXiv: CC BY 4.0. PDF de 17 páginas, 6 figuras, 2 tabelas, 28 equações numeradas, sem apêndices.

Fonte secundária: post do Astrobiology.com de 7 de dezembro de 2026 (Keith Cowing), que reproduz o resumo do arXiv e usa como imagem de destaque uma montagem com os mapas de cor do artigo (ver seção 8, "Observação sobre a imagem do post").

Convenção deste dossiê: os números são copiados como estão no PDF. No original, massas de estrelas aparecem com o símbolo de massa solar e massas de planetas com o símbolo de massa terrestre; aqui se escreve "massa(s) solar(es)" e "massa(s) terrestre(s)" (na matéria, nunca o símbolo). "UA" = unidade astronômica (AU no original). Páginas são as do PDF, que coincidem com a numeração impressa.

---

## 1. Fato central em uma frase

Dois pesquisadores do Earth and Planets Laboratory da Carnegie Institution for Science, em Washington, John Chambers e Shubham Kanodia, criaram um modelo matemático rápido (uma cadeia de Markov que trata o caminho de um cometa como um passeio aleatório provocado pelos empurrões gravitacionais dos planetas) e, ao aplicá-lo a estrelas de 0,1 a 1 massa solar e a sistemas como o Solar, TRAPPIST-1, Kepler-90 e Kepler-89, concluíram, em artigo enviado ao arXiv em 30 de novembro de 2026 e aceito pela revista The Astrophysical Journal, que a fração de cometas de um "cinturão de Kuiper" externo que chega a um planeta na zona habitável depende sobretudo de quão compacto é o sistema e de quais planetas ficam no caminho, e não da massa da estrela, o que importa para saber se planetas rochosos em volta de anãs vermelhas, as estrelas mais comuns da Galáxia, podem receber água e outros voláteis trazidos por cometas.

Natureza do resultado: é modelo teórico e simulação numérica simplificada, não observação de cometas em outros sistemas.

---

## 2. Inventário de dados (na ordem das seções do artigo)

### 2.0 Cabeçalho e metadados (p. 1)

- Título: "Evidence that Comet Delivery in Compact Planetary Systems Is Stellar-Mass Independent" (p. 1).
- Autores: John Chambers (1) e Shubham Kanodia (1) (p. 1).
- Afiliação de ambos: "Earth and Planets Laboratory, Carnegie Institution for Science, 5241 Broad Branch Road, NW, Washington, DC 20015, USA" (p. 1).
- Autor de contato: John Chambers (e-mail institucional no rodapé da p. 1; não reproduzir).
- Cabeçalho do PDF: "Draft version December 2, 2026"; "Typeset using LATEX twocolumn style in AASTeX7" (p. 1).
- Carimbo do arXiv na margem: "arXiv:2612.00499v1 [astro-ph.EP] 30 Nov 2026" (p. 1). Página do arXiv: "[v1] Mon, 30 Nov 2026 22:54:10 UTC (278 KB)"; enviado por John Chambers; categoria Earth and Planetary Astrophysics (astro-ph.EP).
- Comments do arXiv: "Accepted for publication in the Astrophysical Journal. The code associated with this paper is available at this https URL" (link para https://github.com/shbhuk/exoComet).
- INCONSISTÊNCIA DE DATAS (registrar, não resolver): o PDF diz "Draft version December 2, 2026", data posterior ao envio ao arXiv (30 de novembro de 2026). Provavelmente a data de compilação do PDF pelo sistema do arXiv, mas a fonte não explica. Na matéria, usar "enviado ao arXiv em 30 de novembro de 2026".

### 2.1 Resumo (Abstract, p. 1)

- Pergunta: entender a entrega de voláteis a exoplanetas a partir de reservatórios externos "remains critical for assessing habitability" (p. 1).
- Método: "general Markov chain framework" que modela a entrega dinâmica de cometas de cinturões exo-Kuiper ao sistema interno em função da massa estelar e da arquitetura planetária (p. 1).
- A evolução orbital do cometa é tratada como "diffusion process driven by gravitational scattering from planets", com probabilidades de colisão e ejeção em cada trajeto (p. 1).
- Comparação com integrações de N corpos: "order-of-magnitude agreement across a range of planetary configurations" (p. 1).
- Faixa de massas estelares: 0,1 a 1 massa solar (p. 1).
- Resultado: eficiência da entrega determinada "primarily" pela compacidade do sistema, "rather than stellar mass alone" (p. 1).
- Sistemas compactos são esperados em volta de anãs M quando se considera a escala com a luminosidade estelar (p. 1).
- Planetas gigantes favorecem a ejeção em vez do espalhamento para dentro (p. 1).
- Aplicado ao Sistema Solar, a TRAPPIST-1 e a arquiteturas do Kepler: se as separações orbitais escalam com as propriedades da estrela ("consistent with observations"), a fração de voláteis cometários entregue fica "largely independent of host star mass" (p. 1).
- Ressalva no próprio resumo: importância de considerar os tempos de entrega em relação à duração da fase de pré-sequência principal ao estimar orçamentos de voláteis (p. 1).
- Implicações: entrega de água a planetas potencialmente habitáveis em volta das estrelas mais comuns da Galáxia; contexto para observações do JWST e para levantamentos futuros de planetas terrestres em volta de anãs M (p. 1).

### 2.2 Introdução (seção 1, p. 1–2)

- A origem dos voláteis (especificamente da água) na Terra é "a long-standing mystery" (Morbidelli et al. 2000; Porcelli & Pepin 2003; Alexander et al. 2018; O'Brien et al. 2018; Meech & Raymond 2020) (p. 1).
- Razão deutério/hidrogênio (D/H) dos reservatórios é o indicador primário, junto com alguns isótopos de gases nobres (Eberhardt et al. 1995; Balsiger et al. 1995; Robert 2001) (p. 1).
- A Terra se formou no Sistema Solar interno (Wetherill 1980; Chambers & Wetherill 1998; Chambers 2001) (p. 1).
- Hipóteses para a água da Terra (p. 1):
  - (i) acreção de água no próprio local (Hallis et al. 2015; Kral et al. 2024), que deve contribuir pouco, porque o Sistema Solar interno e sobretudo os planetesimais diferenciados devem ter sido bem secos (Abe et al. 2000; Newcombe et al. 2023);
  - (ii) água formada pela interação do oceano de magma primordial com o hidrogênio da nebulosa, difícil de conciliar com as razões isotópicas dos voláteis (Ikoma & Genda 2006; Young et al. 2023);
  - (iii) entrega dinâmica a partir do Sistema Solar externo, além da linha de neve, subdividida em asteroides ricos em água (Morbidelli et al. 2000; Alexander et al. 2012; Sarafian et al. 2014; Piani et al. 2023) e cometas gelados (Chyba 1987; Owen & Bar-Nun 1995).
- Nota de rodapé 2 (p. 1): Piani et al. (2020) argumentam que a água veio de blocos de construção semelhantes a condritos enstatíticos do Sistema Solar interno.
- Nota de rodapé 3 (p. 1): estudos recentes sugerem que a razão D/H dos cometas gelados pode ser incompatível com a água terrestre (Altwegg et al. 2015; Paquette et al. 2021).
- A entrega de água por cometas à Terra teria sido influenciada gravitacionalmente pelos gigantes gasosos externos (Wetherill 1994; Lunine 2001; Levison et al. 2001; Walsh et al. 2011; Nesvorný et al. 2024) (p. 1).
- Estudos estendidos a sistemas de estrelas do tipo solar com "cold Jupiters" (Raymond 2006; Quintana & Lissauer 2014; Childs et al. 2019) (p. 2).
- Evidências de reservatórios cometários em outros sistemas: discos de detritos, supostamente reabastecidos por colisões de planetesimais, análogos ao cinturão de Kuiper (Wyatt 2008; Hughes et al. 2018) (p. 2).
- Exocometas: feições de absorção transitórias atribuídas a exocometas rasantes à estrela em beta Pictoris (Kiefer et al. 2014) e em outros sistemas (Rappaport et al. 2018; Zieba et al. 2019; Kiefer et al. 2023); detecções sobretudo em estrelas do tipo solar ou mais massivas (p. 2).
- Anãs M: maioria das estrelas da Galáxia (Henry et al. 1994; Reylé et al. 2021); massas de "∼ 0.08 – 0.60" massa solar; temperaturas efetivas de 2700 a 4000 K (p. 2).
- Anãs M têm fases de pré-sequência principal prolongadas (Adams et al. 2004) e ambientes de radiação de alta energia (Pettersen & Hawley 1989; Hawley et al. 2000; France et al. 2018), o que leva a resultados de formação e evolução planetária muito diferentes dos de estrelas do tipo solar (p. 2).
- Acreção de água no local por planetas rochosos de anãs M depende de vida do disco, evolução térmica e migração (Lissauer 2007; Mulders et al. 2015; Tian & Ida 2015; Alibert & Benz 2017; Kimura & Ikoma 2022); em média, planetas rochosos de anãs M devem ser pobres em água (Lissauer 2007; Luger & Barnes 2015; Lobo et al. 2023; Chen et al. 2025) (p. 2).
- Clement et al. (2022): perturbações de asteroides além da linha do gelo podem ser fonte plausível de muitos voláteis, dependendo de haver Netunos ou Júpiteres (p. 2).
- Wyatt et al. (2017): comparam Sol e TRAPPIST-1 para o influxo de cometas (Gillon et al. 2017) com simulações de N corpos (p. 2).
- Kral et al. (2018): comparam mecanismos (espalhamento por planetas, Kozai-Lidov, marés galácticas) para TRAPPIST-1 (p. 2).
- Lacuna: estudos de N corpos são caros e amostram pouco espaço de parâmetros; "it has not been possible to robustly determine which are primary parameters driving these differences" (p. 2). Perguntas: é a menor massa estelar, os tamanhos menores dos sistemas ou a diferença de arquitetura entre TRAPPIST-1 e o Sistema Solar? (p. 2).
- Foco: sistemas planetários maduros, depois da dissipação do disco de gás (p. 2).
- Relevância: observações do JWST de sistemas como TRAPPIST-1 em torno de estrelas ultrafrias; Hot Rocks Survey (JWST GO 3730; August et al. 2025); Rocky Worlds DDT (Redfield et al. 2024); gigantes em volta de anãs M (JWST GO 3171; Kanodia et al. 2023) (p. 2).
- Observação: na introdução, "TRAPPIST-1 (M. Gillon et al. 2013)" remete a um trabalho de 2013 nos EPJ Web of Conferences (sobre o telescópio TRAPPIST); a descoberta dos sete planetas é a referência Gillon et al. 2017 (Nature 542, 456).

### 2.3 Métodos (seção 2, p. 2–3)

- Modelo simples de entrega de cometas a um planeta-alvo em órbita próxima de uma única estrela (p. 2).
- Cometas vêm de um cinturão estreito análogo ao de Kuiper, logo além do planeta mais externo (p. 2).
- Vários planetas no interior do cinturão, um deles o alvo; não se especifica o número de planetas nem suas órbitas, exceto a do alvo (p. 2).
- Hipóteses: planetas bem compactados ("closely packed", comum em exossistemas multiplanetários; Raymond et al. 2009); órbitas aproximadamente circulares e coplanares (p. 2).
- Arquitetura típica de exossistemas ainda incerta, faltam vínculos sobre planetas a mais de algumas UA (Lagrange et al. 2023) (p. 2–3).
- Arquitetura adotada "akin to the Solar System": planetas pequenos por dentro, gigantes por fora; a fronteira é parâmetro do modelo; admitem-se casos sem um dos dois subsistemas (p. 3).
- Planetas pequenos com massas uniformes (exossistemas costumam ter massas semelhantes; Weiss et al. 2018); gigantes com massas em lei de potência da distância (p. 3).
- Evolução do cometa descrita só pelo semieixo maior a; excentricidade e e inclinação i não são acompanhadas; órbitas moderadamente excêntricas e inclinadas dentro do sistema; para cometas além do planeta mais externo, periastro mantido perto desse planeta, com órbitas muito excêntricas quando a é grande (p. 3).
- O "planeta controlador" tem semieixo igual ao do cometa; exceções: (i) além do planeta mais externo, controla o mais externo; (ii) perto do alvo, controla o alvo (p. 3).
- Só colisões e ejeções com o planeta controlador são consideradas (p. 3).
- Objetivo declarado: "initial, order-of-magnitude assessment" da eficiência de entrega e da vida média dos cometas (p. 3).
- Velocidade: aplicável a muitos sistemas "very quickly (few seconds)"; serve quando só a arquitetura aproximada é conhecida; calcula probabilidades de colisão muito baixas sem simular muitas órbitas (p. 3).
- Casos interessantes podem depois ser examinados com o esquema de Öpik-Arnold (Arnold 1965; Wetherill 1974; Huang et al. 2026a) ou integrações de N corpos (p. 3).

### 2.4 Limitações (seção 2.1, p. 3–4) — ver também a seção 4 deste dossiê

- Não considera explicitamente o espaçamento orbital; resultados de N corpos de Marino et al. (2018) sugerem que o espaçamento não pesa muito na prática (p. 3).
- Órbitas circulares e coplanares; e e i adotados com valores típicos de asteroides que cruzam órbitas planetárias (p. 3).
- "A potentially serious drawback": não inclui ressonâncias orbitais nem evolução dinâmica dos planetas; planetas estáticos; não vale para modelos de formação do Sistema Solar com migração dos gigantes (Tsiganis et al. 2005; Walsh et al. 2011; Raymond & Morbidelli 2014), mas vale "largely" para sistemas maduros (p. 3).
- Não inclui evaporação nem fragmentação dos cometas pela insolação; a massa que chega ao alvo não tem a mesma composição da que sai do cinturão; acoplar uma prescrição de sublimação fica para trabalho futuro (p. 3).
- Vínculos observacionais fracos: ocorrência de discos de detritos em anãs M mal conhecida (Lestrade et al. 2006, 2025), assim como tamanho e massa; levantamentos de velocidade radial começam a ter a linha de base para detectar Júpiteres como o do Sistema Solar (Mayor et al. 2011; Fulton et al. 2021), mas taxas de ocorrência ainda pobres além de ∼ 5 UA (p. 3–4).

### 2.5 Arcabouço (seção 2.2, p. 4–7) — equações

- Difusão em a por perturbações planetárias, seguindo Tremaine (1993) e Brasser & Duncan (2008) (p. 4).
- Eq. 1 (p. 4): ⟨(Δa)²⟩^1/2 ≃ 10 a² Mp / (ap M∗), com Mp e ap massa e semieixo do planeta e M∗ massa da estrela.
- Eq. 2 (p. 4): para a < aout, ⟨(Δa)²⟩^1/2 ≃ 10 a Mp / M∗; para a > aout, ≃ 10 a² Mout / (aout M∗).
- Seção 2.2.1, colisão (p. 4): seção de choque σ = π Rp² [1 + v_esc²/v_rel²] = π Rp² [1 + 2 Mp ap / (M∗ Rp e²)] (Eq. 3); v_rel ∼ e (G M∗ / ap)^1/2 (Eq. 4).
- Excentricidade adotada: e = 0,5, "typical for planet-crossing Centaur asteroids in the Solar System" (p. 4).
- Probabilidade de colisão por órbita: Pcol = 2 × σ/A ∼ Rp²/(ap² e) [1 + 2 Mp ap/(M∗ Rp e²)] (Eq. 5); o fator 2 conta as passagens de ida e volta (p. 4).
- A ∼ 2π ap × 2 i ap (Eq. 6), com i ∼ e/2 (p. 4).
- Eq. 7 (p. 4): Pcol para a < aout e a > aout.
- Seção 2.2.2, ejeção (p. 4): Δv ∼ G Mp/(b v_rel) (Eq. 8); energia orbital E = v²/2 − G M∗/r = −G M∗/(2a) (Eq. 9); ΔE (Eq. 10); ejeção num encontro exige Δa ∼ a, logo b ∼ 2 a Mp/(e M∗) (Eq. 11); Pej = 2 × π b²/A (Eq. 12); Pej ∼ 4 Mp²/(e³ M∗²) para a < aout e ∼ 4 Mout² a²/(e³ M∗² aout²) para a > aout (Eq. 13).
- A difusão da Eq. 1 é mais apropriada para órbitas muito excêntricas (e ∼ 1); por isso a taxa de ejeção da Eq. 13 "might be an overestimate by as much as a factor of 8, given the 1/e³ dependence" (p. 4–5). Os autores argumentam que a dependência com massa e distância importa mais que o valor exato de e (p. 5).
- Seção 2.2.3 (p. 5): quando a distância de encontro satisfaz colisão e ejeção, assume-se colisão; Prip = max[Pcol, Pej]; Pej → Prip − Pcol (Eq. 14). Alguns planetas podem ser incapazes de ejetar cometas.
- Seção 2.2.4, massas (p. 5): Mp = Msmall para ap < atran; Mp = Mout (ap/aout)^c para ap > atran (Eq. 15); c constante; massas não necessariamente contínuas em atran; sem gigantes, Mout = Msmall; sem planetas pequenos, atran = atc,hi. Esquema na Figura 1.
- Seção 2.2.5, cadeia de Markov (p. 5–7): nova variável de distância y, definida por partes (Eq. 16); região controlada pelo alvo atc,lo < a < atc,hi, com atc,lo = atarg − nrh RH e atc,hi = atarg + nrh RH (Eq. 17); raio de Hill RH = atarg (Mtarg / 3M∗)^1/3 (Eq. 18); nrh = 5, com base no espaçamento típico de exossistemas compactos (Millholland & Winn 2021) (p. 5).
- Cometas com a > abound saem do sistema; tipicamente abound = 5 × 10⁴ UA, "comparable to the outer edge of the Oort cloud" (Duncan et al. 1987) (p. 5).
- Passo em y: (Δy)rms = ⟨(Δy)²⟩^1/2 = 10 Mout / M∗ (Eq. 19), independente de y (p. 5).
- Passeio aleatório em y com passo fixo; cada passo = uma órbita do cometa; chance igual de ir para y maior ou menor; a cada passo há chance de colisão ou ejeção (p. 5–6).
- Cadeia de Markov (Esposito & House 1978): grade 1D de estados discretos; 4 estados extras absorventes: (1) colisão com o alvo; (2) chegada à borda externa (cometa desligado da estrela); (3) colisão com outro planeta; (4) ejeção por encontro próximo com qualquer planeta (p. 6).
- Nota de rodapé 4 (p. 6): trabalhos anteriores usaram cadeias de Markov numa grade 2D de distâncias de periélio e afélio para cometas de curto período e objetos do cinturão de Kuiper no Sistema Solar (Rickman & Froeschle 1979; Levison 1991).
- n estados não absorventes; yj = y(ain) + jΔy (Eq. 20); todos os cometas partem de logo além do planeta mais externo, com y(aout) = 0; borda interna em y(ain), distância do planeta mais interno; cometas que dariam passo para dentro de ain ficam no mesmo estado; suposição implícita: colisões com a estrela são desprezíveis, "plausible unless resonances are involved" (p. 6).
- Matriz de transição (Eqs. 21–25), Fj = (1 − Prip(j))/2 (Eq. 26); probabilidade de terminar em cada estado absorvente = linha k de EA (Eq. 27); E = matriz inversa da Eq. 28; matriz tridiagonal, inversão rápida mesmo com n grande (Press et al. 1986) (p. 6–7).
- Número esperado de órbitas até um estado absorvente = soma da linha k de E; vida média tbar = soma ponderada pelos períodos orbitais de cada estado; é a vida média para todos os destinos; testes com cometas individuais indicam que tbar também aproxima a vida média dos cometas que atingem o alvo (p. 7).
- Código: "We publicly release our framework called exoComet as a Python script on GitHub" (p. 7). Endereço (nota 6, p. 13): https://github.com/shbhuk/exoComet; versão estática arquivada em https://zenodo.org/records/24323636. (Ficha: só citar o endereço, sem descrever o código.)

### 2.6 Tabela 1 (p. 6)

Lista de variáveis: ain (semieixo do planeta mais interno), atarg (do alvo), ap (de um planeta), atc,lo e atc,hi (bordas da região controlada pelo alvo), atran (transição entre planetas pequenos e gigantes), aout (semieixo do planeta mais externo), abound (distância máxima de órbita ligada), Mtarg (massa do alvo), Msmall (massa dos planetas pequenos internos), Mout (massa do gigante mais externo), c (expoente radial das massas dos gigantes), RH (raio de Hill), vesc (velocidade de escape), vrel (velocidade relativa cometa-planeta), vkep (velocidade orbital kepleriana), σ (seção de choque), Pcol, Pej, Prip, A, y (nova variável adimensional de distância), n (número de estados não absorventes).

### 2.7 Comparação com integrações de N corpos (seção 2.3, p. 7–8; Tabela 2, p. 8)

- Comparação com Marino et al. (2018): cinturão a 50 UA de uma estrela de 1 massa solar; fração que evolui para periastro de 0,5 UA ou menos; região 0,5 < a < 50 UA ocupada por planetas em órbitas circulares e coplanares; massas uniformes ou em lei de potência; órbitas espaçadas por número fixo de raios de Hill; 20.000 cometas por sistema, integrados por até 1 bilhão de anos ("up to 1 Gy") (p. 7).
- Para o teste, o alvo é trocado por uma fronteira interna absorvente a 0,5 UA (p. 7–8).
- Tabela 2 (p. 8), modelos 7, 1, 6, 2 e 3 de Marino et al. (2018), nesta ordem. Mout em massas terrestres; tbar em anos. Ftarg = fração que chega a 0,5 UA; Fcol = colide com planeta; Fej = ejetada.

| Mout | c | Ftarg (N corpos) | Fcol (N corpos) | Fej (N corpos) | Ftarg (Markov) | Fcol (Markov) | Fej (Markov) | tbar (Markov) |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | .045 | .058 | .897 | .029 | .059 | .881 | 5.2e9 |
| 30 | 0 | .037 | .036 | .927 | .031 | .028 | .941 | 5.8e8 |
| 90 | 0 | .019 | .033 | .948 | .031 | .013 | .956 | 6.4e7 |
| 150 | 1 | .029 | .020 | .951 | .002 | .012 | .985 | 3.9e7 |
| 6 | -1 | .031 | .046 | .923 | .118 | .038 | .819 | 9.8e9 |

- Texto: "While the results differ in detail between the two models, they typically agree to within a factor of a few." Ejeção é o destino dominante em todos os casos, nos dois modelos (p. 8).
- Observação do dossiê (leitura da tabela, não afirmação da fonte): as maiores diferenças estão em Ftarg na linha Mout = 150, c = 1 (0,029 contra 0,002, cerca de 15 vezes) e na linha Mout = 6, c = −1 (0,031 contra 0,118, cerca de 4 vezes). Isso é coerente com o "order-of-magnitude agreement" do resumo, mas a frase "within a factor of a few" vale para a maioria dos casos, não para todos. Nas colunas do modelo de Markov, as três frações nem sempre somam 1 (ex.: primeira linha, 0,969; última, 0,975); o restante deve corresponder a cometas que ficam desligados da estrela, mas a tabela não diz.
- Comparação adicional com TRAPPIST-1 na seção 4, com resultados "consistent with detailed studies from Q. Kral et al. (2018); S. N. Raymond et al. (2022)" (p. 8).

### 2.8 Exemplo de aplicação (seção 2.4, p. 8; Figura 2)

- Sistema: alvo de 5 massas terrestres a 1 UA, que é também o planeta mais interno; região de planetas pequenos até 3 UA, cada um com 2 massas terrestres; gigantes entre 3 e 30 UA, com massas em lei de potência de 300 massas terrestres ("∼ MJupiter") a 3 UA a 15 massas terrestres ("∼ MNeptune") a 30 UA; cinturão logo além do planeta mais externo (p. 8).
- Cerca de 20000 estados não absorventes (p. 8).
- Resultados (Eq. 27): cerca de 0,1% dos cometas atinge o alvo; aproximadamente 4% colidem com outro planeta; os 96% restantes são ejetados ou difundem até a borda externa e ficam desligados (p. 8). (Soma 100,1%, arredondamento.)
- Probabilidades de ejeção altas na região externa por causa das massas planetárias maiores e do poço de potencial gravitacional estelar mais raso (p. 8).
- O grande número de estados dentro de atran vem da pequena massa dos planetas ali; eles não têm massa suficiente (vesc/vkep < 1) para ejetar, embora possam colidir; equivalente a um pequeno número de Safronov (Torres et al. 2008) (p. 8).
- Os planetas internos espalham os cometas muito fracamente; leva muitas órbitas para atravessar essa região, e uma fração significativa difunde de volta para fora antes de alcançar o alvo (p. 8).

### 2.9 Entrega à zona habitável sem gigantes (seção 3.1, p. 8–9; Figura 3)

- Três fatores principais: massa da estrela, distância do alvo à estrela, planetas gigantes (p. 8).
- Arquétipo "peas-in-a-pod" do Kepler: super-Terras igualmente espaçadas (Weiss et al. 2018), estendido ao sistema externo (p. 8).
- Grade de massas estelares e distâncias do alvo; alvo e todos os planetas com 5 massas terrestres; planeta mais externo a 10 UA; sem atran (sem gigantes) (p. 8–9).
- Curvas pretas: bordas interna e externa da zona habitável (Fig. 7 de Kopparapu et al. 2013) (p. 9).
- Escala de cor da Figura 3: de 1,0e-06 a 6,3e-02 (p. 9). Eixos: massa estelar 0,1 a ∼1,1 massa solar; distância do alvo ∼0,05 a ∼1,2 UA (leitura do gráfico).
- Alvos a menos de cerca de 0,5 UA: a probabilidade de colisão cai rapidamente com a diminuição de atarg e com o aumento de M∗; com M∗ grande ou atarg pequeno, são necessários muitos passos, aumentando a chance de ejeção ou colisão com outro planeta (p. 9).
- Alvos além de cerca de 0,5 UA: fração muito menos sensível à massa estelar, podendo até aumentar com ela em alguns casos (p. 9).
- Com o alvo trocado por barreira absorvente (Figura 3, direita), a fração que chega à barreira não aumenta com a massa estelar para atarg grande (p. 9).
- Explicação: com atarg grande, alguns cometas chegam à distância do alvo mas são espalhados para fora antes de atingi-lo, e muitos acabam ejetados ou colidindo com outro planeta (p. 9).

### 2.10 Com gigantes externos (seção 3.2, p. 9–10; Figura 4)

- atran = 1,5 UA; planeta mais externo sempre a 10 UA (p. 9–10).
- Painel 1: gigantes de 300 massas terrestres ("∼ MJ") a 1,5 UA a 15 massas terrestres a 10 UA (massa decrescente); painel 2: tendência invertida (crescente, 15 a 300); painel 3: todos com 300 massas terrestres (p. 10).
- Comportamento semelhante ao da Figura 3, mas "the maximum collision probability declines by a factor of a few" (p. 10).
- "Delivery of comets to an inner planet is most efficient when no giant planets are present"; com gigantes, a configuração do tipo solar, com massas decrescentes com a distância, é a mais eficaz (p. 10).

### 2.11 Síntese dos efeitos (p. 10; Figura 5)

1. A entrega a um hipotético planeta de 1 massa terrestre na zona habitável é controlada em boa parte pelos planetas externos, que espalham material para dentro e para fora; massas maiores favorecem cada vez mais a ejeção por encontro próximo (p. 10).
2. A dependência com a massa estelar está ligada sobretudo à escala física do sistema; se os sistemas de anãs M (posições do cinturão de Kuiper e da linha do gelo) encolhem conforme a luminosidade estelar, a dependência "mostly vanishes" (supondo arquiteturas semelhantes; Figura 5, direita); "the compactness of a hypothetical M-dwarf planetary system should make up for the lower stellar mass" (p. 10).
3. Em primeira aproximação, a razão massa do planeta/massa da estrela determina o tamanho da mudança na órbita por volta (Eq. 1); a vida média varia com o quadrado do número de passos necessários, pois é um passeio aleatório; por isso as curvas vermelha, verde e ciano do painel inferior esquerdo estão separadas por cerca de duas ordens de grandeza; no painel inferior direito, as vidas médias para as duas massas estelares diferem por mais duas ordens de grandeza porque o tamanho do sistema é escalado pelo da zona habitável, "which scales roughly with the stellar luminosity" (p. 10).
- IMPRECISÃO A REGISTRAR: no item 3 o texto diz que a zona habitável escala "roughly with the stellar luminosity"; a legenda da Figura 5 diz que a distância do cinturão escala "with the square root of the stellar luminosity". Fisicamente, a distância da zona habitável escala com a raiz quadrada da luminosidade (CONTEXTO). Na matéria, falar em "acompanha o brilho da estrela" ou "raiz quadrada da luminosidade", sem afirmar proporcionalidade direta à luminosidade.
- Parâmetros da Figura 5 (p. 11): esquerda, alvo de 1 massa terrestre no meio da zona habitável, atarg = ain = aHZ, Mtarg = Msmall = 1 massa terrestre, atran = 3 UA; vermelho, verde e ciano: planetas externos de 300, 15 e 1 massa terrestre de atran a aout, com aout = 30 UA; azul-marinho: 1 massa terrestre em todo o sistema, com aout = 30 (L/Lsun)^1/2 UA; rosa: fonte na linha do gelo, aout = 2,5 (L/Lsun)^1/2 UA. Direita: estrela de 1 massa solar e anã M tardia de 0,11 massa solar, alvo de 10 massas terrestres, aout = 20 aHZ, eixo horizontal = massa do planeta intermediário (0,1 a 1000 massas terrestres).
- Leituras APROXIMADAS do gráfico (não estão no texto; usar só com "cerca de" ou não usar): painel superior esquerdo, entre 0,11 e ∼1,1 massa solar, rosa ∼3–4 × 10⁻² quase constante; azul-marinho de ∼2,5 × 10⁻⁴ a ∼3,5 × 10⁻³; ciano de ∼1,6 × 10⁻⁵ a ∼4 × 10⁻³; verde de ∼2 × 10⁻⁶ a ∼1,5 × 10⁻³; vermelho de ∼1 × 10⁻⁷ a ∼8 × 10⁻⁵. Painel superior direito: para o Sol, pico de ∼10⁻² perto de 3 massas terrestres; para a anã de 0,11 massa solar, pico de ∼2 × 10⁻² perto de 10–20 massas terrestres, com queda abaixo de 10⁻⁸ para planetas de ∼0,2 massa terrestre. Painel inferior esquerdo: vidas médias de ∼10⁵ a ∼10¹¹ anos conforme a configuração. Painel inferior direito: vidas médias que caem com a massa dos planetas intermediários; para a anã de 0,11 massa solar, de ∼2 × 10⁹ anos (0,1 massa terrestre) a ∼10⁴ anos (∼80 massas terrestres). O texto não explica o pico do painel superior direito.

### 2.12 Sistema Solar (seção 4.1, p. 10–11; Figura 6)

- Coluna esquerda da Figura 6: massas adotadas (linha preta) acompanham as massas reais (azul), alvo em vermelho; colunas da direita: fração que atinge o alvo, outros planetas, ejetada e vida média (p. 10).
- Kuiper belt → Terra: a grande maioria é ejetada, só uma fração ínfima chega ao alvo, por causa do grande número de passos para atravessar a região dos planetas terrestres e das grandes distâncias dos gigantes (alta probabilidade de ejeção) (p. 10).
- Figura 6, Sistema Solar: atinge o alvo 2.9e-5; atinge outro planeta 3.5e-2; ejetado 9.6e-1; vida média 5.5e+8 anos (p. 12).
- Massa atual do cinturão de Kuiper ∼ 10⁻² massa terrestre (Pitjeva & Pitjev 2018) → massa total entregue à Terra por esse mecanismo ≈ 10⁻⁷ massa terrestre; "we emphasize that this is a conservative floor" (p. 10).
- Modelos de formação exigem cinturão primordial de pelo menos ∼ 10 massas terrestres (Stern 1996; Kenyon & Luu 1998; Nesvorný 2018) → ∼ 10⁻⁴ massa terrestre entregue, comparado a ∼ 2 × 10⁻⁴ massa terrestre dos oceanos atuais da Terra (p. 10). Nota 5: Joiret et al. (2024) estudam em detalhe as fontes do orçamento de voláteis da Terra.
- Vida média tbar ∼ 0,55 bilhão de anos ("∼ 0.55 Gyr"): a entrega não é estacionária, é dominada pela época inicial, quando o cinturão era muito mais massivo (p. 10).
- O modelo só dá o tempo para cometas que já cruzam a órbita de Netuno; essa região já foi em grande parte esvaziada no cinturão atual; dependendo do caminho para virar cruzador de Netuno, o modelo "can significantly underestimate the time required for Kuiper-belt objects to reach Earth" (p. 10–11).

### 2.13 TRAPPIST-1 (seção 4.2, p. 11–12; Figura 6)

- Versão reescalada: distâncias orbitais aumentadas por fator 1,6, para que pequenos corpos logo além do planeta externo sejam frios o bastante para composição gelada (p. 11).
- Num sistema compacto como TRAPPIST-1, só com planetas de baixa massa, "the majority of the exo-comets tend to hit one of the planets", com ∼ 1% do fluxo colidindo com o alvo, TRAPPIST-1e (p. 11–12).
- Figura 6, TRAPPIST-1 reescalado: atinge o alvo 1.1e-2; outro planeta 9.8e-1; ejetado 1.4e-2; vida média 1.8e+5 anos (p. 12). (Soma 1,005, arredondamento.)
- Especulação dos autores: se houvesse um cinturão exo-Kuiper com 10% da massa do cinturão de Kuiper primordial (escala linear com a massa estelar; ∼ 10% de 10 massas terrestres ∼ 1 massa terrestre), a massa entregue a TRAPPIST-1e ao longo da idade do sistema seria 10⁻² massa terrestre; "likely an over-estimation" por causa da versão ampliada (p. 12).
- TRAPPIST-1 original (sem reescala): mesmas massas, distâncias 1,6 vez menores; fração que atinge o alvo cai por cerca de uma ordem de grandeza; a maioria dos cometas ainda colide com outros planetas (p. 12).
- Comparação: a estimativa fica no limite superior do limite independente de 10⁻⁴ a 10⁻² massa terrestre de acreção tardia por planeta após a dispersão do disco de gás, de Raymond et al. (2022) (p. 12).
- Kral et al. (2018), que incluem Kozai-Lidov e marés galácticas além do espalhamento: dados os tempos de vida colisionais, o cinturão compacto suposto aqui para TRAPPIST-1 "is unlikely to exist"; eles invocam planeta(s) adicional(is) ainda não descoberto(s); dos cometas que chegam ao sistema interno (perto de 0,1 UA), 10⁻² podem ser acretados pelos planetas, semelhante ao ∼ 1% deste trabalho (p. 12).
- Vida média para TRAPPIST-1: menos de 1 milhão de anos ("< 1 Myr") (p. 12).
- Pré-sequência principal das anãs M: ∼ 10⁸ a 10⁹ anos (Laughlin et al. 1997), período em que planetas rochosos podem perder atmosfera pela radiação de alta energia (Luger & Barnes 2015; Tian & Ida 2015) (p. 12).
- Se voláteis de exocometas chegam a sistemas como TRAPPIST-1 em menos de 1 milhão de anos, ficam vulneráveis aos mesmos processos que removem o inventário primordial "and cannot meaningfully replenish the system"; os autores sugerem tbar relativo à pré-sequência principal como métrica importante de eficiência de entrega e de sobrevivência dos voláteis (p. 12).

### 2.14 Kepler-89 e Kepler-90 (seção 4.3, p. 13; Figura 6)

- Kepler 90: "seven (potentially eight) planets", internos de baixa massa e gigante externo (Cabrera et al. 2014). Kepler 89: quatro planetas (Weiss et al. 2013) (p. 13).
- Reescala: semieixos multiplicados por 5 (Kepler 90) e 15 (Kepler 89), para pôr o planeta mais externo perto da linha do gelo, de modo que um cinturão logo além contenha material gelado (p. 13).
- Fração que atinge o alvo: ∼ 2 × 10⁻⁴ (Kepler 90 reescalado) e ∼ 2 × 10⁻² (Kepler 89 reescalado), cerca de duas ordens de grandeza de diferença (p. 13).
- Figura 6: Kepler 90 reescalado — alvo 2.0e-4; outro planeta 3.3e-2; ejetado 9.7e-1; vida média 5.5e+6 anos. Kepler 89 reescalado — alvo 2.3e-2; outro planeta 1.6e-1; ejetado 8.1e-1; vida média 1.5e+7 anos (p. 12).
- Kepler 90 reescalado se parece com o Sistema Solar: maioria ejetada, alguns por cento atingem outros planetas, fração ínfima no alvo. Kepler 89 reescalado tem eficiência parecida com TRAPPIST-1 reescalado, mas destinos dominantes diferentes (ejeção no Kepler 89, colisão com outro planeta no TRAPPIST-1) (p. 13).
- Duas razões plausíveis: (1) gigantes com massas decrescentes com a distância (como Kepler 89) deixam mais cometas atingirem o alvo, porque cresce o número de passos para difundir a grandes distâncias (e ser ejetado) quando os planetas mais externos são menos massivos; ao contrário, quando os gigantes internos são menos massivos (como Kepler 90), cresce o número de passos para chegar ao alvo, favorecendo a ejeção; (2) o alvo do Kepler 90 reescalado está duas vezes mais perto da estrela, exigindo mais passos (p. 13).
- Teste: trocar as massas dos dois planetas mais externos do Kepler 90 reescalado (invertendo a tendência) e mover o alvo para distância semelhante à do Kepler 89 → fração de 1,7 × 10⁻², quase igual à do Kepler 89 reescalado (p. 13).
- Sem reescala: queda grande — 2 × 10⁻⁵ (Kepler 89) e 2 × 10⁻¹⁰ (Kepler 90); no Kepler 90 a maioria foi ejetada; no Kepler 89 sem reescala, o destino principal foi colisão com planeta que não o alvo (p. 13).
- Contagem na Figura 6 (leitura do gráfico, não do texto): Kepler 90 aparece com 8 pontos (7 azuis + alvo vermelho), embora o texto fale em "seven (potentially eight) planets"; Kepler 89 com 4; TRAPPIST-1 com 7 (alvo em vermelho); Sistema Solar com 8 pontos, aparentemente os oito planetas (Terra em vermelho; Mercúrio, perto de 0,4 UA, e Marte, perto de 1,5 UA, aparecem bem mais baixos por terem massa pequena, visualmente perto do rótulo de TRAPPIST-1). A linha preta do Sistema Solar começa perto de 0,4 UA. O texto não lista os planetas usados; não afirmar na matéria quais entraram.

### 2.15 Discussão e conclusão (seção 5, p. 13–14)

- Arcabouço numérico geral para quantificar a entrega de material ("presumably volatiles") de sistemas externos por objetos do tipo cometa de cinturões exo-Kuiper; dividir o sistema em estados, quantificar as probabilidades de transição numa matriz e invertê-la numericamente (p. 13).
- "This framework is extremely fast and generalizable compared to N-body simulations, but does have its limitations" (p. 13).
- A entrega fracionária "is is most efficient with a chain of small planets" (erro de digitação "is is" no original), com a ressalva de que ressonâncias não foram consideradas; planetas mais massivos tipicamente levam à ejeção; consistente com Marino et al. (2018) e Wyatt et al. (2017) (p. 13).
- Há dependência com a massa estelar se, entre 0,1 e 1 massa solar, a transição interno/externo (tipicamente na linha do gelo) e o cinturão exo-Kuiper ficarem a distâncias semelhantes, independentes da massa estelar; se, ao contrário, aHZ, atran e aout escalarem com a luminosidade (sistemas mais compactos em estrelas de baixa massa), a entrega fracionária é "largely independent of the host star mass" (p. 13).
- Resultados comparáveis a estudos anteriores para TRAPPIST-1; importância do tempo de entrega em relação à pré-sequência principal, sobretudo para anãs M (p. 14).
- Simplicidade permite exploração de espaço de parâmetros, acoplamento a modelos de Monte Carlo com incertezas observacionais e a sínteses populacionais; "This is currently not feasible for N-body methods at comparable coverage of parameter space" (p. 14).
- Gigantes: enriquecimento atmosférico pós-formação por poluição cometária poderia ser detectável (Sainsbury-Martinez & Walsh 2024), como a colisão do cometa Shoemaker-Levy 9 com Júpiter em 1994 (Levy 1998; Flagg et al. 2016) (p. 14).
- Planetas rochosos: impactos poderiam produzir atmosfera secundária detectável com o JWST e os futuros Extremely Large Telescopes (ELTs) (p. 14).
- Ressalva: por vieses observacionais, os sistemas externos (> 1 UA) que controlam o fluxo de cometas são mal vinculados em ocorrência e arquitetura; incertezas podem ser propagadas por Monte Carlo ou marginalização bayesiana (p. 14).
- Futuro: séries temporais de astrometria do Gaia DR4 e DR5 (Sozzetti et al. 2014; Perryman et al. 2014; Lammers & Winn 2026) devem contribuir com milhares de exoplanetas ("1000s"), junto com detecções por microlente do "recently launched Roman Space Telescope" (Penny et al. 2019); "treasure trove" de observações na próxima década; depois, observações com os ELTs e "potentially the Habitable Worlds Observatory" (p. 14).
- Levantamentos de discos de detritos em estrelas FGK com Spitzer e Herschel sugerem que o cinturão de Kuiper é "somewhat typical, perhaps even on the lower mass end" (Montesinos et al. 2016; Sibthorpe et al. 2018), com amostra limitada; missões futuras no infravermelho distante, como a proposta PRIMA (PRobe far-Infrared Mission for Astrophysics; Moullet et al. 2023), dariam vínculos melhores sobre a massa típica dos cinturões exo-Kuiper e suas correlações com as propriedades estelares (p. 14). (No PDF a sigla aparece como "PRobe for-Infrared Mission for Astrophysics", provável erro de digitação de "far-Infrared".)
- Vínculos de discos de detritos podem ser acoplados ao modelo para estudar também a frequência de colisões, como o impacto que formou a Lua (Cameron & Ward 1976; Canup & Asphaug 2001) (p. 14).

### 2.16 Agradecimentos (seção 6, p. 14)

- Revisor anônimo; Conel M. O'D. Alexander, Ravit Helled, Johanna Teske, Julien Rojas e Alycia Weinberger (leitura do manuscrito).
- "SK acknowledges the use of Claude AI to convert the dynamical model code from Fortran90 to Python, which was subsequently spot checked with multiple examples." (p. 14). Dado declarado pela fonte; se usado na matéria, sem descrever o código além disso (ficha).

---

## 3. Citações possíveis (originais em inglês)

1. "Understanding the delivery of volatiles to exoplanets from outer system reservoirs remains critical for assessing habitability." (p. 1)
2. "Understanding the origin of volatiles (specifically water) on Earth has been a long-standing mystery" (p. 1)
3. "the efficiency of cometary delivery is primarily determined by system compactness rather than stellar mass alone." (p. 1)
4. "Such compact systems may be expected around M-dwarfs when accounting for scaling with stellar luminosity." (p. 1)
5. "the presence of giant planets aids ejection rather than inward scatter." (p. 1)
6. "the fractional delivery of cometary volatiles becomes largely independent of host star mass" (p. 1)
7. "The model is intended to provide an initial, order-of-magnitude assessment of the efficiency of delivery of cometary material to an inner planet" (p. 3)
8. "The model can be applied to a large number of systems very quickly (few seconds)." (p. 3)
9. "A potentially serious drawback is that the scheme doesn't include the effects of orbital resonances or dynamical evolution of planets." (p. 3)
10. "While the results differ in detail between the two models, they typically agree to within a factor of a few." (p. 8)
11. "Both models predict that ejections (Fej) are the dominant end state for all the cases examined." (p. 8)
12. "Delivery of comets to an inner planet is most efficient when no giant planets are present" (p. 10)
13. "the compactness of a hypothetical M-dwarf planetary system should make up for the lower stellar mass as far as the inward delivery of volatiles by comets is concerned." (p. 10)
14. "However we emphasize that this is a conservative floor." (p. 10)
15. "in a compact system like TRAPPIST-1 with only low-mass planets, the majority of the exo-comets tend to hit one of the planets" (p. 11–12)
16. "they would also be vulnerable to the same processes that strip away the primordial inventory and cannot meaningfully replenish the system." (p. 12)
17. "This framework is extremely fast and generalizable compared to N-body simulations, but does have its limitations." (p. 13)
18. "the outer planetary systems (> 1 AU) that are responsible for controlling the inward flux of comets are poorly constrained in terms of planetary occurrence and architecture." (p. 14)
19. "This treasure trove of observations within the next decade will provide unprecedented constraints on the architecture and demographics of outer exoplanetary system" (p. 14)
20. "our Kuiper belt is somewhat typical, perhaps even on the lower mass end of the typical debris disk studied" (p. 14)

Atribuição: não há entrevistas nem comunicado à imprensa; todas as falas são do artigo. Na matéria, atribuir como "escrevem os autores no artigo" ou "segundo o artigo", nunca como declaração dada ao Space Today ou a outro veículo.

---

## 4. Ressalvas e limitações declaradas pela fonte

- É um modelo de ordem de grandeza ("initial, order-of-magnitude assessment"), não uma simulação detalhada (p. 3).
- Não considera explicitamente o espaçamento orbital (p. 3).
- Órbitas circulares e coplanares; excentricidade e inclinação dos cometas não são acompanhadas; e = 0,5 fixo (p. 3–4).
- Taxa de ejeção pode estar superestimada em até 8 vezes (p. 4–5).
- Não inclui ressonâncias orbitais nem evolução dinâmica/migração dos planetas ("potentially serious drawback") (p. 3); vale para sistemas maduros, não para a fase de migração (p. 3).
- Não inclui evaporação nem fragmentação dos cometas pela luz da estrela; o material que chega não tem a mesma composição do que sai (p. 3).
- Colisões com a estrela supostas desprezíveis, salvo com ressonâncias (p. 6).
- Só colisões e ejeções com o planeta controlador (p. 3).
- Concordância com N corpos "within a factor of a few" na maioria dos casos (p. 8); ver na seção 2.7 os casos de maior diferença.
- No Sistema Solar, o modelo só vale a partir do momento em que o cometa cruza a órbita de Netuno, e pode subestimar bastante o tempo para objetos do cinturão de Kuiper chegarem à Terra (p. 10–11).
- A massa entregue à Terra (10⁻⁷ massa terrestre) é "a conservative floor" (p. 10).
- TRAPPIST-1: o cinturão exo-Kuiper é especulativo ("If we speculate on the existence of an exo-Kuiper belt around TRAPPIST-1"); a estimativa de 10⁻² massa terrestre é "likely an over-estimation"; Kral et al. (2018) acham improvável que esse cinturão compacto exista (p. 12).
- Entrega rápida (< 1 milhão de anos) em sistemas de anãs M pode ser inútil, porque ocorre durante a pré-sequência principal, quando a radiação remove voláteis (p. 12).
- Os sistemas externos (> 1 UA), que controlam o fluxo, são mal conhecidos; ocorrência de discos de detritos em anãs M mal vinculada; levantamentos de velocidade radial pobres além de ∼ 5 UA (p. 3–4, 14).
- A eficiência máxima com cadeia de planetas pequenos vem com a ressalva de que ressonâncias não foram consideradas (p. 13).
- Sistemas reais foram reescalados (TRAPPIST-1 × 1,6; Kepler 90 × 5; Kepler 89 × 15): as frações da Figura 6 não são previsões para os sistemas como eles são; sem reescala os números caem muito (p. 11–13).

---

## 5. Mapa de contexto

Antecedentes citados pela fonte (autor e ano, conforme a lista de referências):
- Origem da água da Terra: Morbidelli et al. 2000; Porcelli & Pepin 2003; Alexander et al. 2012, 2018; O'Brien et al. 2018; Meech & Raymond 2020; Joiret et al. 2024.
- Isótopos (D/H): Eberhardt et al. 1995; Balsiger et al. 1995; Robert 2001; Altwegg et al. 2015; Paquette et al. 2021; Piani et al. 2020, 2023.
- Formação da Terra no Sistema Solar interno: Wetherill 1980; Chambers & Wetherill 1998; Chambers 2001 (o primeiro autor do artigo é autor de dois desses trabalhos).
- Cometas como fonte de água: Chyba 1987; Owen & Bar-Nun 1995. Asteroides: Morbidelli et al. 2000; Alexander et al. 2012; Sarafian et al. 2014; Piani et al. 2023.
- Hipóteses alternativas: Hallis et al. 2015; Kral et al. 2024 (água no local); Ikoma & Genda 2006; Young et al. 2023 (oceano de magma + hidrogênio da nebulosa); Abe et al. 2000; Newcombe et al. 2023 (interior seco).
- Papel dos gigantes: Wetherill 1994; Lunine 2001; Levison et al. 2001; Walsh et al. 2011 (Grand Tack); Nesvorný et al. 2024; Tsiganis et al. 2005 (modelo de Nice); Raymond & Morbidelli 2014.
- Júpiteres frios em outros sistemas: Raymond 2006; Quintana & Lissauer 2014; Childs et al. 2019.
- Discos de detritos e exocometas: Wyatt 2008; Hughes et al. 2018; Lebreton et al. 2012; Kiefer et al. 2014, 2023; Rappaport et al. 2018; Zieba et al. 2019; Lestrade et al. 2006, 2025; Montesinos et al. 2016; Sibthorpe et al. 2018.
- Anãs M: Henry et al. 1994; Reylé et al. 2021; Adams et al. 2004; Laughlin et al. 1997; Pettersen & Hawley 1989; Hawley et al. 2000; France et al. 2018; Lissauer 2007; Mulders et al. 2015; Tian & Ida 2015; Alibert & Benz 2017; Kimura & Ikoma 2022; Luger & Barnes 2015; Lobo et al. 2023; Chen et al. 2025; Clement et al. 2022.
- Estudos anteriores de entrega de cometas com N corpos: Wyatt et al. 2017 (Sol × TRAPPIST-1); Kral et al. 2018 (TRAPPIST-1, vários mecanismos); Marino et al. 2018 (cadeias de planetas; base da Tabela 2); Raymond et al. 2022 (acreção tardia em TRAPPIST-1).
- Métodos: Tremaine 1993; Brasser & Duncan 2008 (difusão); Esposito & House 1978 (cadeia de Markov); Rickman & Froeschle 1979; Levison 1991 (cadeias 2D); Arnold 1965; Wetherill 1974; Huang et al. 2026a (Öpik-Arnold); Press et al. 1986 (inversão de matrizes); Duncan et al. 1987 (nuvem de Oort); Millholland & Winn 2021 (espaçamento); Torres et al. 2008 (número de Safronov); Kopparapu et al. 2013 (zona habitável); Weiss et al. 2013, 2018 ("peas in a pod", Kepler 89); Cabrera et al. 2014 (Kepler 90); Gillon et al. 2013, 2017 (TRAPPIST-1); Pitjeva & Pitjev 2018 (massa do cinturão de Kuiper); Stern 1996; Kenyon & Luu 1998; Nesvorný 2018 (cinturão primordial).
- Observações: Hot Rocks Survey (JWST GO 3730; August et al. 2025); Rocky Worlds DDT (Redfield et al. 2024); JWST GO 3171 (Kanodia et al. 2023, "Red Dwarfs and the Seven Giants"); Mayor et al. 2011; Fulton et al. 2021 (velocidade radial); Lagrange et al. 2023.

Implicações e próximos passos apontados pela fonte:
- Água em planetas potencialmente habitáveis de anãs M; contexto para JWST e levantamentos de planetas terrestres em anãs M (p. 1).
- Acoplar uma prescrição de sublimação ao modelo (trabalho futuro) (p. 3).
- Uso em exploração de parâmetros, Monte Carlo, marginalização bayesiana e sínteses populacionais (p. 14).
- Poluição cometária em atmosferas de gigantes e atmosferas secundárias de rochosos detectáveis com JWST e ELTs (p. 14).
- Gaia DR4 e DR5, Roman, ELTs, Habitable Worlds Observatory, PRIMA (p. 14).
- Estudo da frequência de colisões gigantes, como a que formou a Lua (p. 14).
- Métrica: tbar relativo à pré-sequência principal (p. 12).

---

## 6. Lacunas para o leitor leigo

Legenda: FONTE = está no artigo; CONTEXTO = conhecimento científico consolidado, de fora do artigo.

- Cinturão de Kuiper. CONTEXTO: região do Sistema Solar além da órbita de Netuno, aproximadamente entre 30 e 50 UA do Sol, povoada por corpos gelados; Plutão é o mais conhecido. O primeiro objeto do cinturão depois de Plutão e Caronte, 1992 QB1, foi descoberto em 1992 por David Jewitt e Jane Luu. FONTE: massa atual ∼ 10⁻² massa terrestre (Pitjeva & Pitjev 2018); primordial de pelo menos ∼ 10 massas terrestres (p. 10).
- Cinturão "exo-Kuiper". FONTE: análogo ao cinturão de Kuiper em outros sistemas; no modelo, um cinturão estreito logo além do planeta mais externo (p. 2). CONTEXTO: é inferido pelos discos de detritos, poeira produzida por colisões entre corpos sólidos, vista pelo brilho no infravermelho; o excesso infravermelho em torno de Vega, detectado pelo satélite IRAS em 1983, foi o primeiro caso.
- Nuvem de Oort. CONTEXTO: reservatório esférico e distante de cometas, proposto por Jan Oort em 1950, fonte dos cometas de longo período; nunca foi observada diretamente. FONTE: o artigo usa 5 × 10⁴ UA como borda externa (Duncan et al. 1987) (p. 5).
- Voláteis. CONTEXTO: substâncias que evaporam ou condensam a temperaturas baixas, como água, dióxido e monóxido de carbono, amônia, metano e nitrogênio. Em ciência planetária, o termo designa sobretudo água e compostos de carbono e nitrogênio importantes para atmosferas e para a vida.
- Linha do gelo (ou linha de neve). CONTEXTO: distância da estrela, no disco onde se formam os planetas, além da qual a água se condensa como gelo; no Sistema Solar primitivo, a estimativa clássica é de cerca de 2,7 UA (Hayashi, 1981). FONTE: a transição entre planetas pequenos e gigantes fica tipicamente na linha do gelo (p. 13); Kepler 89 e 90 foram ampliados para pôr o último planeta perto dela (p. 13).
- Anã M (anã vermelha). FONTE: maioria das estrelas da Galáxia; massas ∼ 0,08 a 0,60 massa solar; temperaturas efetivas de 2700 a 4000 K; pré-sequência principal longa; radiação de alta energia (p. 2). CONTEXTO: são as estrelas mais comuns, cerca de três quartos das estrelas da vizinhança solar; brilham muito menos que o Sol, então a zona habitável fica muito mais perto; são ativas, com fulgurações frequentes. Usar os mesmos termos da matéria 09 (anã vermelha; zona habitável).
- Zona habitável. CONTEXTO: faixa de distâncias em que um planeta rochoso com atmosfera poderia ter água líquida na superfície; não garante habitabilidade. A distância escala com a raiz quadrada da luminosidade da estrela. Para o Sol, os limites conservadores de Kopparapu et al. (2013) ficam por volta de 0,99 e 1,67 UA (valores de memória, conferir antes de publicar; se não houver conferência, não usar os números). FONTE: as curvas pretas das Figuras 3 e 4 são os limites de Kopparapu et al. 2013 (p. 9).
- TRAPPIST-1. CONTEXTO: anã vermelha ultrafria a cerca de 40 anos-luz, na constelação de Aquário, com cerca de 9% da massa do Sol; sete planetas rochosos (b a h) anunciados em 2017 (Gillon et al., Nature), todos mais perto da estrela do que Mercúrio está do Sol, com períodos de cerca de 1,5 a cerca de 19 dias, em cadeia de ressonâncias; e, f e g ficam na zona habitável. O nome vem do telescópio TRAPPIST, no Chile. O JWST observou TRAPPIST-1 b e c em 2023 sem sinal de atmosfera espessa de dióxido de carbono. FONTE: ultrafria (p. 2); alvo usado é TRAPPIST-1e (p. 12); ressonâncias não entram no modelo (p. 3, 13).
- Kepler-90 e Kepler-89. CONTEXTO: Kepler-90 é uma estrela parecida com o Sol com oito planetas conhecidos, o oitavo (Kepler-90i) anunciado em dezembro de 2017 com ajuda de aprendizado de máquina (Shallue & Vanderburg); os dois mais externos são gigantes. Kepler-89 (também chamado KOI-94) tem quatro planetas, um deles do tamanho de Saturno (não confirmado em detalhe; evitar números). FONTE: "seven (potentially eight) planets" para Kepler 90 (Cabrera et al. 2014) e quatro para Kepler 89 (Weiss et al. 2013) (p. 13). Na matéria, seguir a formulação da fonte ou dizer "sete planetas, talvez oito, segundo a referência usada pelos autores".
- "Peas in a pod" (ervilhas na vagem). FONTE: arquétipo de sistema Kepler com super-Terras igualmente espaçadas (Weiss et al. 2018) (p. 8). CONTEXTO: Weiss et al. (2018), com dados do California-Kepler Survey, notaram que planetas vizinhos de um mesmo sistema tendem a ter tamanhos parecidos e espaçamento regular.
- Super-Terra. CONTEXTO: planeta com massa entre a da Terra e cerca de dez vezes maior, sem equivalente no Sistema Solar. FONTE: 5 massas terrestres, "similar to super Earths" (p. 9).
- Cadeia de Markov. CONTEXTO: processo aleatório em que a chance do próximo passo depende só do estado atual, não do caminho até ali; nome do matemático russo Andrei Markov (1856–1922). Uma cadeia "absorvente" tem estados dos quais não se sai; a probabilidade de terminar em cada um e o tempo médio até lá saem de uma inversão de matriz (a chamada matriz fundamental). FONTE: 4 estados absorventes; matriz tridiagonal; inversão rápida (p. 6–7). Analogia: jogo de tabuleiro "Escadas e Serpentes" (seção 7).
- Passeio aleatório e difusão. CONTEXTO: num passeio aleatório, a distância típica percorrida cresce com a raiz quadrada do número de passos; para atravessar N casas são necessários cerca de N² passos. FONTE: vida média varia com o quadrado do número de passos (p. 10); passo em y fixo, (Δy)rms = 10 Mout/M∗ (p. 5).
- Espalhamento gravitacional e ejeção. CONTEXTO: quando um corpo pequeno passa perto de um planeta, a gravidade do planeta muda sua velocidade e sua órbita; encontros próximos com planetas grandes podem dar velocidade suficiente para escapar da estrela. FONTE: tamanho da mudança por volta é proporcional à razão massa do planeta/massa da estrela (Eq. 1; p. 10).
- Número de Safronov. CONTEXTO: compara a velocidade de escape de um planeta com sua velocidade orbital; quando é pequeno, o planeta tende a acumular colisões; quando é grande, tende a lançar os corpos para longe. FONTE: planetas internos com vesc/vkep < 1 não conseguem ejetar (p. 8).
- Raio de Hill. CONTEXTO: raio da região em volta de um planeta em que a gravidade dele domina sobre a força de maré da estrela. FONTE: RH = atarg (Mtarg/3M∗)^1/3; região controlada pelo alvo = 5 raios de Hill para cada lado (p. 5).
- Integração de N corpos. CONTEXTO: simulação que calcula, passo a passo, a atração gravitacional entre todos os corpos e integra suas órbitas; é precisa mas cara. John Chambers é autor do integrador Mercury (1999), muito usado em dinâmica planetária (CONTEXTO; não está no artigo). FONTE: Marino et al. (2018) integraram 20.000 cometas por até 1 bilhão de anos por sistema (p. 7); o modelo de Markov roda em segundos (p. 3).
- Esquema de Öpik-Arnold. CONTEXTO: método de Monte Carlo que estima probabilidades de encontros e colisões a partir das fórmulas de Ernst Öpik, aplicado por James Arnold (1965). FONTE: citado como alternativa mais rigorosa (p. 3).
- Pré-sequência principal. CONTEXTO: fase em que a estrela jovem ainda se contrai e não funde hidrogênio no núcleo de forma estável; em anãs M é longa e a estrela é mais luminosa e ativa do que será depois, o que pode evaporar água de planetas próximos (Luger & Barnes 2015). FONTE: ∼ 10⁸ a 10⁹ anos para anãs M (Laughlin et al. 1997) (p. 12).
- Razão D/H. CONTEXTO: proporção entre deutério (hidrogênio com um nêutron) e hidrogênio comum; funciona como impressão digital da origem da água. A sonda Rosetta mediu no cometa 67P/Churyumov-Gerasimenko uma razão cerca de três vezes maior que a dos oceanos terrestres (Altwegg et al. 2015), enquanto medidas em alguns cometas da família de Júpiter, como 103P/Hartley 2, deram valores próximos aos da Terra. FONTE: D/H é o indicador primário; razões D/H dos cometas podem ser incompatíveis com a água terrestre (p. 1).
- Centauros. CONTEXTO: pequenos corpos com órbitas entre Júpiter e Netuno, instáveis, vistos como transição entre objetos do cinturão de Kuiper e cometas da família de Júpiter. FONTE: e = 0,5 é típico de centauros que cruzam órbitas planetárias (p. 4).
- Massa dos oceanos. CONTEXTO: cerca de 1,4 × 10²¹ kg, ou seja ∼ 2,3 × 10⁻⁴ da massa da Terra (5,97 × 10²⁴ kg). FONTE: ∼ 2 × 10⁻⁴ massa terrestre (p. 10).
- Shoemaker-Levy 9. CONTEXTO: cometa fragmentado que caiu em Júpiter em julho de 1994, deixando manchas escuras visíveis por semanas. FONTE: citado como exemplo de poluição cometária de atmosfera de gigante (p. 14).
- JWST. CONTEXTO: Telescópio Espacial James Webb, lançado em 25 de dezembro de 2021, da NASA com ESA e CSA. FONTE: Hot Rocks Survey (GO 3730), Rocky Worlds DDT, GO 3171 (p. 2). CONTEXTO não confirmado: tamanho exato desses programas; não usar números.
- Gaia DR4, Roman, ELTs, Habitable Worlds Observatory, PRIMA. FONTE: Gaia DR4 e DR5 devem contribuir com milhares de exoplanetas; Roman "recently launched"; PRIMA "proposed" (p. 14). CONTEXTO: o Habitable Worlds Observatory é o grande telescópio espacial proposto pela NASA para buscar sinais de vida em planetas parecidos com a Terra em estrelas próximas. Data de lançamento do Roman: não confirmado por este dossiê (seguir a formulação da fonte e, se for o caso, a da matéria 03 desta edição).
- Instituição. CONTEXTO: o Earth and Planets Laboratory resultou, em 2020, da fusão do Department of Terrestrial Magnetism com o Geophysical Laboratory da Carnegie (não confirmado com fonte primária nesta sessão; usar só "laboratório da Carnegie Institution for Science, em Washington").

---

## 7. Analogias e cenas de abertura

Analogias:
1. Escadas e Serpentes. O jogo de tabuleiro em que cada jogada depende só da casa onde o peão está é o exemplo clássico de cadeia de Markov. No modelo, cada casa é uma distância orbital, cada jogada é uma volta do cometa em torno da estrela, e há quatro "casas finais" das quais não se sai: o planeta-alvo, outro planeta, a ejeção e a fuga para além do limite do sistema. Em vez de jogar milhões de partidas, os autores calculam a chance de cada final de uma vez, com uma conta de matriz.
2. O passeio do bêbado entre dois bueiros. Uma pessoa dá passos aleatórios numa calçada estreita, com um bueiro em cada ponta: um é o planeta-alvo, o outro é a saída do sistema. O tamanho do passo é dado pela razão entre a massa do planeta mais próximo e a massa da estrela; se os passos são curtos e a calçada é longa, o número de passos cresce com o quadrado da distância, e quase sempre algo acontece antes (um gigante ejeta o cometa ou outro planeta o captura).
3. A maquete em escala. Um sistema de anã vermelha cuja zona habitável, linha do gelo e cinturão de cometas encolhem na mesma proporção é como uma cidade reproduzida em maquete: o caminho do reservatório até a casa tem o mesmo número de quarteirões, só que menores. Como o passeio do cometa conta passos e não quilômetros, a fração que chega é parecida; o que muda é o tempo, muito mais curto.
4. (Extra) O goleiro gigante e os zagueiros miúdos. Planetas gigantes funcionam como goleiros que rebatem a bola para longe do campo (ejeção); planetas pequenos só desviam de leve, deixando a bola rolar devagar até o gol (o alvo) ou de volta ao meio-campo.

Cenas de abertura:
1. O copo d'água. Cada copo d'água bebido hoje carrega uma pergunta sem resposta definitiva: de onde veio essa água, se a Terra se formou perto demais do Sol para guardar gelo? Parte dela pode ter vindo de cometas empurrados de muito longe pela gravidade dos planetas gigantes, e a fração que acertou a Terra é minúscula (o modelo dá 0,003% dos cometas que partem logo além de Netuno). Ponte para outros sistemas.
2. O céu de TRAPPIST-1e. Uma anã vermelha fraca e avermelhada, os planetas vizinhos grandes no céu, e um cometa riscando o firmamento. No sistema compacto de sete planetas, quase todo cometa que entra acaba batendo em algum planeta, e cerca de 1% deles acerta o planeta e (no modelo, na versão ampliada do sistema). Cuidado: o cinturão de cometas de TRAPPIST-1 é hipotético.
3. Julho de 1994, Júpiter. Os fragmentos do Shoemaker-Levy 9 deixam cicatrizes escuras em Júpiter, a prova mais visível de que cometas entregam material a planetas. O próprio artigo cita o caso como exemplo de poluição cometária detectável. Ponte para a pergunta: com que frequência isso acontece em sistemas de outras estrelas?
4. (Extra) A loteria cósmica: 20 mil cometas soltos de um cinturão a 50 UA, integrados por até um bilhão de anos (Marino et al. 2018), e a maioria acaba arremessada para fora; um modelo que faz a mesma conta em segundos.

---

## 8. Inventário visual

Todas as figuras do PDF (6), extraídas do próprio PDF a 300 dpi. Tabelas (2) não entram como figuras. Não há apêndices, esquemas separados nem resumo gráfico.

- fig01 — Figure 1, p. 6. Legenda original: "Figure 1. Schematic of the Markov chain model for the delivery of comets to a planet located close to a single star. The square boxes in the figure represent different orbital distances for a comet. The horizontal arrows represent transitions between these boxes (changes in the orbit) due to weak planetary perturbations. The other arrows indicate removal of comets by collisions with a planet or ejection following a close encounter with a planet. The different variables used are defined in Table 1."
- fig02 — Figure 2, p. 8. Legenda original: "Figure 2. Illustrative example of the Markov chain model showing the probability of planetary collision (blue) and ejection (red), and the mass of the controlling planet (green), for each non-absorbing state. The y-axis is absolute probability for the blue and red curves, and planet mass (M⊕) for green."
- fig03 — Figure 3, p. 9. Legenda original: "Figure 3. Left: Fraction of comets that collide with a target planet as a function of the stellar mass and the distance of the target from the star. All the planets here have masses of 5M⊕, similar to super Earths. The system contains no giant planets. The black curves show the inner and outer edges of the habitable zone (R. K. Kopparapu et al. 2013). The row of circles at the top of the figure show a schematic representation of the planetary system. Right: Same as the one on the left, but the target planet is replaced by an absorbing barrier."
- fig04 — Figure 4, p. 9. Legenda original: "Figure 4. Similar to Figure 3, but now with giant planets in the outer system to show their impact on the resultant comet fraction that collides with the target planet. In each case, the outer planet is at 10 AU. Left: The region beyond 1.5 AU contains giant planets with masses decreasing from 300 to 15 M⊕. Middle: The region beyond 1.5 AU contains giant planets with masses increasing from 15 to 300 M⊕. Right: The region beyond 1.5 AU contains giant planets with masses of 300 M⊕."
- fig05 — Figure 5, p. 11. Legenda original: "Figure 5. We probe the effect of different outer planet configurations here, where the top row shows the comet fraction that hit the target, and the bottom row shows the mean comet lifetime. Left: We show the fraction of comets that collide with a 1 M⊕ planet in the middle of the habitable zone as a function of stellar mass, with a transition (atran) between the inner and outer systems at 3 AU. The red, green and cyan lines depict scenarios with 300 M⊕, 15 M⊕, and 1 M⊕ outer planets from atran to aout. In navy blue we show a similar configuration with 1 M⊕ planets throughout, but now where the hypothetical exo-Kuiper belt (aout) is not fixed at 30 AU, but its distance scales with the square root of the stellar luminosity so that the temperature here is fixed). Lastly, pink shows a different scenario where instead of comets from the exo-Kuiper belt we show the approximate equivalent when the system ice line is the source of material. Right: The effect of changing the outer planet mass for a 1 M⊙ star and 0.11 M⊙ late M-dwarf, now assuming a 10 M⊕ target planet, with the habitable zone (HZ) and location of the exo-Kuiper belt (aout) scaling with stellar luminosity. Takeaway: The fractional delivery of cometary material from the outer stellar system to a hypothetical planet in the habitable zone depends on the relative target and outer planet masses, and is generally favoured in more compact planetary systems (regardless of host stellar mass; comparing pink vs blue vs cyan line in the left column)."
- fig06 — Figure 6, p. 12. Legenda original: "Figure 6. Illustrative example of specific multi-planet systems to show the impact of system configurations and masses on the probability of cometary impact and ejection. This also serves as an example application of this framework. The solid black line depicts the adopted planetary mass function, whereas the dots are the actual planet masses at their actual semi-major axes (unless otherwise specified). The numbers in the columns on the right are fractions of comets that hit the target, other planets in the system, or get ejected; as well as the mean cometary lifetime."

Tabelas (não extraídas como figura): Table 1 (p. 6, lista de variáveis) e Table 2 (p. 8, comparação com N corpos; dados copiados na seção 2.7).

Observação sobre a imagem do post do Astrobiology.com (Evidence-1.jpg, 1280 × 716 px): é uma montagem dos mapas de cor do artigo, com a Figura 3 no alto e a Figura 4 abaixo, como diz a legenda do post ("[TOP] ... [BOTTOM] ..."). Mas a montagem traz uma terceira fileira de três painéis que não existe no PDF arXiv v1: mapas do mesmo tipo, com escalas de cor que terminam em 1.0e-02, 1.0e-02 e 1.3e-02, e sem legenda própria. A origem dessa fileira não pôde ser verificada. Não usar a imagem do post nem descrever esses painéis extras; as figuras da matéria são as extraídas do PDF.

Crédito das figuras: "Crédito: Chambers e Kanodia (2026), The Astrophysical Journal (aceito), arXiv:2612.00499 · CC BY 4.0".
