# VERIFICAÇÃO — matéria 06 (agrupamento estelar e exoplanetas) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o texto integral e as 20 figuras do preprint arXiv:2612.21199v1 (Royle et al., 26 páginas, enviado em 13 de dezembro de 2026), a página do resumo no arXiv e a postagem do Astrobiology.com em arquivo; "p. N" é a página do PDF do artigo e "§N" é o N-ésimo parágrafo de texto da matéria (os marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações conferidas (cerca de 380 números, 17 trechos entre aspas, nomes, instituições, datas, relações de causa e efeito e atribuições), nos 46 parágrafos.
- figuras.json: 20 legendas, 20 textos alternativos e 20 créditos, cerca de 95 afirmações, cada uma comparada com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 25 afirmações (título, linha fina, chamada, autoria, afiliações, estágio, identificadores e licença).
- Total aproximado: 460 afirmações.
- Saldo: 11 erros ou imprecisões corrigidos (9 no texto e 2 em legendas), 5 suavizações, 6 acréscimos de completude, nenhum contexto externo novo e 2 ajustes de metadados (texto alternativo da fig04 e contagem de palavras).
- Validadores, depois das correções: materia APROVADO (5.798 palavras, 46 parágrafos, 20 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (20 figuras); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §16. Estava: "A temperatura efetiva [...] é a variável que mais pesa nos controles, porque anda junto com a massa na sequência principal." Ficou: "[...] é a primeira variável do pareamento, porque anda junto com a massa na sequência principal e é mais bem medida que ela." Motivo: no teste deixa-um-de-fora, quem mais pesa no excesso de Júpiteres quentes é a metalicidade, seguida da temperatura e da distância (pp. 6 e 21, Tabela B.1 na p. 22); a temperatura é a primeira do pareamento por ser "linked with stellar mass, but better constrained" (p. 6).
2. §32. Estava: "o teste de Anderson-Darling apontou raios indistinguíveis em cerca de 40% das versões e o de Kolmogorov-Smirnov, em mais de 60%". Ficou: "o raio dividiu as rodadas: um dos testes apontou diferença em cerca de 40% das versões e o outro, em cerca de 60%". Motivo: o texto da p. 9 diz que pAD "exceeds" 0,05 em ~40% e pKS em mais de 60%, mas a Fig. D.13 (p. 25) e a frase seguinte do próprio artigo ("a rejection of the null hypothesis in e.g. 60% of cases") indicam o contrário (o KS rejeita em ~60%). A nova redação vale para as duas leituras (ver pendência 3).
3. §32. Estava: "a gravidade superficial voltava a diferir". Ficou: "a gravidade superficial diferia". Motivo: na amostra bruta a gravidade não diferia (Tabela 1, p. 4: pKS = 0,0801; pAD = 0,0564); não havia o que "voltar" (p. 8).
4. §22. Estava: "de 25,24 quilômetros por segundo nas sobredensidades, pouco menos que a velocidade da Terra em torno do Sol, e de 78,83 no campo, mais de três vezes isso". Ficou: "[...] e de 78,83 no campo, mais de três vezes a das sobredensidades". Motivo: "isso" podia remeter à velocidade orbital da Terra (cerca de 29,8 km/s), e 78,83 não chega a três vezes esse valor (2,65 vezes); em relação às sobredensidades a conta fecha (3,12 vezes) (p. 5).
5. §26. Estava: "e o resto por velocidade radial (21,1% e 16,6%)". Ficou: "e quase todo o resto por velocidade radial (21,1% e 16,6%)". Motivo: 78,5% + 21,1% = 99,6% e 81,0% + 16,6% = 97,6%; sobram outros métodos (p. 6).
6. §1. Estava: "Com os bilhões de anos, a caravana se desfaz". Ficou: "Com o tempo, a caravana se desfaz". Motivo: o artigo cita que a marca do aglomerado de nascimento no espaço de fases deve se dissipar em menos de 1 bilhão de anos (p. 1, Kamdar et al. 2019, 2021); "bilhões de anos" exagerava a escala.
7. §5. Estava: "O 'campo', nome dado às estrelas que não pertencem a grupo algum". Ficou: "O 'campo', nome dado às estrelas em regiões de baixa densidade, que não parecem pertencer a grupo algum". Motivo: o artigo define o campo como regiões de baixa densidade no espaço de fases ("field-like", p. 1), não como ausência comprovada de grupo.
8. §39. Estava: "Com temperatura, metalicidade e distância igualadas, 12,1% contra 13,0%." Ficou: "Com temperatura, metalicidade e distância igualadas e a gravidade superficial deixada diferente de propósito, 12,1% contra 13,0%." Motivo: essa linha da Tabela B.1 (p. 22) é o teste em que a gravidade foi forçada a diferir (256 hospedeiras, p. 20); sem a ressalva, o número parecia contradizer a amostra principal (8,7% contra 13,9%, §33). Para caber no limite do parágrafo, "nas suas subamostras de estrelas" passou a "nas suas subamostras" (a citação original diz "in their host star subsamples", p. 12).
9. §27. Estava: "o de Kolmogorov-Smirnov subiu de zero para 0,0629". Ficou: "subiu de praticamente zero para 0,0629". Motivo: a Tabela 1 (p. 4) traz o valor arredondado como 0; um valor-p não é exatamente zero.
10. Legenda da fig07 (Fig. D.1). Estava: "Em todos, a maioria das estrelas cai na sequência principal, a faixa diagonal; as gigantes formam o braço que sobe para luminosidades altas." Ficou: "[...] nos dois painéis com luminosidade do arquivo da NASA, as gigantes formam o braço que sobe para luminosidades altas, quase ausente nos painéis com luminosidade do Gaia." Motivo: nos dois painéis com luminosidade FLAME o ramo das gigantes praticamente não aparece (há só um ponto), porque as gigantes com mais de 2 massas solares foram tiradas da FLAME (pp. 16–17; imagem na p. 21).
11. Legenda da fig10 (Fig. D.4). Estava: "as medianas, segundo o artigo, são 3,6 e 4,9 bilhões de anos." Ficou: "[...] são de 3,6 bilhões de anos nas sobredensidades e 4,9 bilhões no campo." Motivo: a frase anterior cita primeiro o campo; a ordem "3,6 e 4,9" deixava o leitor atribuir 3,6 ao campo (p. 13).

### Suavização

1. §4. Estava: "terão mais planetas gigantes antes de qualquer efeito da vizinhança". Ficou: "tenderão a ter mais planetas gigantes [...]". Motivo: a correlação gigantes–metalicidade é estatística (p. 2).
2. §9. Estava: "e evita gradientes ligados a estruturas como os braços espirais". Ficou: "e reduz gradientes [...]". Motivo: "small enough to reduce the presence of phase-space density gradients" (p. 2).
3. §12. Estava: "Inverter a paralaxe produz valores enviesados". Ficou: "Inverter a paralaxe pode produzir valores enviesados". Motivo: "can produce biased distances with high variance" (p. 3).
4. §37. Estava: "viés que nenhum pareamento corrige". Ficou: "viés que, segundo os autores, o pareamento pode não conseguir corrigir". Motivo: "we may be highlighting observational biases that cannot be controlled via multi-variate bin matching" (p. 11).
5. §41. Estava: "Essas redes só flagram gigantes de órbita curta". Ficou: "Essas redes, com raras exceções, só flagram gigantes de órbita curta". Motivo: o artigo registra a exceção de um planeta do HATNet com período de 446,27 dias (p. 19).

### Completude

1. §9. Acrescentado: "Kontiainen e colegas limitaram a 600 o número de vizinhas por estrela, e os autores consideram plausível que isso explique parte das divergências nos casos ambíguos." Fonte: p. 4.
2. §22. Acrescentado o movimento do Sol descontado no cálculo da velocidade peculiar: "de 11,1, 12,24 e 7,25 quilômetros por segundo nas três direções". Fonte: p. 5 (Schönrich et al. 2010).
3. §33. Acrescentado: "nem os netunos quentes e mornos e os Júpiteres mornos e frios". Fonte: p. 9 e Tabela D.1 (p. 22).
4. §38. Acrescentado: "um excesso de 26,5% ± 6,8% na métrica do artigo" para a amostra original com a definição de Júpiter quente do estudo de 2020. Fonte: p. 12.
5. §39. Acrescentado: no estudo de 2020, os planetas do campo vinham sobretudo do espectrógrafo HIRES, do Observatório Keck (26,7%), com distância mediana de 104 parsecs, e os das sobredensidades, do Kepler (34,8%), com mediana de 347. Fonte: p. 19.
6. §41. Acrescentado: SuperWASP e HATNet somavam 9,3% e 4,8% das detecções nas sobredensidades do estudo de 2020, contra 3,3% cada no campo. Fonte: p. 19.

### Contexto externo acrescentado

Nenhum. Todo o contexto externo já estava no texto e foi conferido (seção 3).

### Metadados

1. figuras.json, texto alternativo da fig04. Estava: "cinco gráficos de curvas cumulativas [...] quase sobrepostas". Ficou: "[...] quase sobrepostas, exceto no primeiro, em que se afastam". Motivo: no painel de raio as curvas se separam visivelmente (Fig. 4b, p. 8).
2. editorial.json: estimativa_palavras regravada de 5.666 para 5.798, a contagem do validador depois das correções.
3. fonte.json e o restante de editorial.json (título, linha fina, chamada, tags, autoria, afiliações, estágio "submetido à A&A, em avaliação", DOI, arXiv, licença CC BY 4.0) foram conferidos contra a p. 1 e a página do arXiv e não precisaram de correção.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pela redação):
- A maioria das estrelas nasce em grupos de dezenas a milhares de estrelas; com o tempo, os grupos se dispersam pela Galáxia (§1).
- ESO como organização intergovernamental com telescópios no Chile (§3).
- Paralaxe como vaivém aparente causado pela órbita da Terra; 1 parsec = 3,26 anos-luz (§6, §13).
- Distância de Mahalanobis proposta pelo estatístico indiano Prasanta Chandra Mahalanobis em 1936; o artigo cita a reedição de 2018 (§7).
- 11 Com fica na constelação da Cabeleira de Berenice (§9).
- Kepler, da NASA, lançado em 2009; K2 como missão estendida do Kepler; TESS, da NASA, lançado em 2018, quase todo o céu (§10, §26).
- Gaia DR3 divulgado pela ESA em junho de 2022 (§11).
- APOGEE como levantamento espectroscópico no infravermelho do Sloan Digital Sky Survey; espectros do California Kepler Survey feitos com o HIRES do Observatório Keck, no Havaí (§11, §14). A operação do SIMBAD no CDS de Estrasburgo e a do arquivo da NASA pelo Caltech estão nos agradecimentos do artigo (p. 14).
- Papéis das rotinas GSP-Phot, GSP-Spec e FLAME do Gaia DR3 (§14), coerentes com o Apêndice A (pp. 16–17).
- Diagrama de Hertzsprung-Russell criado no começo do século XX por Ejnar Hertzsprung e Henry Norris Russell (§15).
- Sol: temperatura efetiva de cerca de 5.770 K, log g de cerca de 4,44, idade de cerca de 4,6 bilhões de anos e cerca de 10 bilhões de anos na sequência principal (§16, §17, §29).
- Prenomes de Debra Fischer e Jeff Valenti (referência Fischer & Valenti 2005, p. 14); +0,3 dex equivale a cerca do dobro (§18).
- Júpiter com cerca de 11,2 raios e 318 massas terrestres; unidade astronômica de cerca de 150 milhões de km; órbita de Mercúrio a 0,39 UA (§21).
- Velocidade orbital da Terra de cerca de 29,8 km/s (§22).
- Aquecimento dinâmico por nuvens moleculares e braços espirais (§23); o artigo cita o aquecimento dinâmico (p. 1).
- Descrição dos testes de Kolmogorov-Smirnov e Anderson-Darling e do valor-p; Jacob Cohen como autor dos limiares de tamanho de efeito (§20, §30).
- RUWE como indicador da qualidade do ajuste astrométrico (§37).
- SuperWASP e HATNet como redes de câmeras robóticas em solo, com estações nas Canárias e na África do Sul (SuperWASP) e no Arizona e no Havaí (HATNet) (§40).
- Oscilações de von Zeipel-Kozai-Lidov: von Zeipel em 1910, Lidov em 1961, Kozai em 1962; troca de inclinação por excentricidade e encurtamento da órbita pelas marés (§42).
- Anã marrom como objeto intermediário entre planeta e estrela (§34).

Confiança média:
- "o quarto [catálogo], o DR4, saiu no começo de dezembro de 2026" (§11). É coerente com a matéria sobre o Gaia DR4 da edição de 14 de dezembro e foi confirmado por busca na web (resumo de resultados: ESA marcou o DR4 para 2 de dezembro de 2026 e o CNES publicou comunicado com essa data). As páginas da ESA não foram abertas diretamente (ver pendência 2).

## 4. Pendências para o editor humano

1. Estágio de publicação. O arXiv diz "Submitted to A&A (under review)", e a matéria diz isso. O PDF, porém, traz o cabeçalho "A&A proofs", "Received 5 June 2026 / Accepted dd October 2026" (data de aceite em branco, molde da revista), e os agradecimentos citam um "anonymous referee" (p. 14), sinal de que já houve ao menos uma rodada de parecer. O estágio pode mudar em breve; nada na matéria diz "aceito". Versão conferida: v1, de 13 de dezembro de 2026.
2. Data do Gaia DR4 (§11) confirmada só pelo resumo de uma busca na web e pela matéria irmã de 14 de dezembro; a página da ESA não foi aberta.
3. Inconsistência da fonte sobre os testes nas 98 rodadas (§32): o texto da p. 9 diz que pAD passa de 0,05 em ~40% das rodadas e pKS em mais de 60%; a leitura aproximada da Fig. D.13 (p. 25) mostra o inverso (cerca de 60–65% das rodadas com pKS abaixo de 0,05 e cerca de 40% com pAD abaixo de 0,05), coerente com a explicação dada na mesma página. A matéria passou a dizer só que um teste apontou diferença em ~40% e o outro em ~60%.
4. Fig. D.14 (fig20, p. 26): a legenda original diz que HAT-P-57 é de alta densidade, mas o painel f mostra plow = 0,907 e phigh = 0,093, o que pelo critério de 0,84 a classificaria como de baixa densidade. Os rótulos do painel podem estar trocados. A matéria e a legenda dizem só que a estrela é "apresentada pelos autores" como exemplo de alta densidade.
5. Semieixo maior na amostra principal: o texto da p. 8 diz "64%, 472", mas a Fig. 4e mostra 208 + 219 = 427 planetas (427/668 = 64%). A matéria usa só os 64%.
6. Desvio padrão das luminosidades NASA × FLAME: 1,464 L☉ no texto (p. 18) e na Fig. D.2, mas 1,427 na Tabela A.1 (p. 20). A matéria e a legenda usam 1,464.
7. Distâncias do estudo de 2020: as pp. 2 e 12 dizem que as hospedeiras de alta densidade estavam mais distantes; a p. 19 diz que as de baixa densidade "tended to be further away", mas dá medianas de 104 pc (HIRES, campo) e 347 pc (Kepler, sobredensidades). A matéria mantém "distâncias diferentes" e cita as medianas.
8. Distâncias na amostra deste estudo: as conclusões (p. 13) dizem que as hospedeiras em sobredensidades estão a "smaller system distances", mas a Tabela 1 (p. 4) não mostra diferença na distância antes dos controles. A matéria segue a Tabela 1 (§20).
9. Calibração da metalicidade do GSP-Phot: a p. 3 diz que os valores são "overestimated" e a p. 16 diz que o pipeline "underestimates" a metalicidade antes da calibração. A matéria só usa a comparação depois da calibração (superestima em relação ao APOGEE, p. 18).
10. Contagens da classificação: o texto (p. 4) dá 401 hospedeiras no campo, 1.722 em sobredensidades e 1.020 ambíguas; as Figs. 1 a 3 mostram 400, 1.689–1.690 e 1.010. A matéria usa o texto.
11. Discussão (p. 12): "younger members of the thick disk" para as sobredensidades contradiz as pp. 5, 6 e 13 (disco fino); provável lapso do artigo. A matéria usa o disco fino.
12. Tabela 2 × texto (p. 7): o texto diz que os limiares extremos correspondem a diferenças de 10%, mas a Tabela 2 dá 11% para massa e período. A matéria usa a tabela.
13. Valores lidos em gráficos ou escritos só nas figuras: valores-p de 0,026 (período) e 0,042 (semieixo) antes dos controles (Fig. D.12, só na figura; a matéria diz "diferiam pouco, com efeito mínimo"); o tamanho das amostras por grupo (183 a 2.146, Fig. D.12); 400 e 1.689 estrelas (Fig. 2); 228 e 243 planetas (Fig. 5); 1.565, 717 e 516 estrelas (Fig. D.5); diferenças de idade acima de 10 bilhões de anos (Fig. D.11). Todos aparecem impressos nas imagens, menos as proporções da Fig. D.13 (pendência 3), que são leitura aproximada da reportagem.
14. Licença e direitos: as 20 figuras vêm da versão do arXiv sob CC BY 4.0 (página do resumo), com o crédito "Royle et al. (2026), arXiv:2612.21199 (preprint) · CC BY 4.0". Se a versão da revista sair sob outra licença, a reprodução das figuras deve seguir a do arXiv.
15. Inferências da redação, marcadas ou evidentes no texto: as analogias (caravana, escolas, rodovia, notas de prova, despensa, ensaio clínico, estrada esburacada, rede de pesca, resumo de filme); as contas "pelas contas da reportagem" (3,5%, cerca do dobro, cerca de 1,6 vez, fator de 1,36); "olham estrelas mais próximas" (§41), inferido das medianas de distância das detecções; "pouco menos que a velocidade da Terra" (§22).
16. Referência de Motylinski (2021): na lista do artigo é uma tese (consta como "PhD thesis, Liverpool John Moores University, masters Thesis", p. 14); a matéria diz "um trabalho de Motylinski de 2021".
17. Endereços: por instrução da produção, nenhuma página do astrobiology.com foi aberta (a postagem estava em arquivo). As páginas da ESA sobre o DR4 também não foram abertas. Nenhum endereço foi recusado.
18. Fig. D.1: o rótulo da coluna da direita na imagem diz "FLAME log g", mas a legenda original diz GSP-Phot. A legenda em português diz só "segundo o Gaia".
19. Linha da revista da postagem curta (acrescentada nas rodadas finais): a ficha da matéria pede "O trabalho foi submetido à revista Astronomy & Astrophysics e está disponível no arXiv, ainda sem revisão por pares.", mas o validador só reconhece a linha da revista quando ela começa por "O estudo foi", "O estudo está" ou "O estudo será". A postagem usa "O estudo foi submetido [...]", com o resto igual ao da ficha. Se a linha passar a começar por "O trabalho", ela conta como parágrafo do corpo e o validador acusa a falta da linha da revista.
20. Margem da postagem curta (acrescentada nas rodadas finais): são 848 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"), 2 abaixo do teto de 850. Qualquer acréscimo pede um corte do mesmo tamanho.

## 5. Contas refeitas

- 40 pc × 3,26 anos-luz/pc = 130,4 anos-luz → "cerca de 130 anos-luz" (§6). Certo.
- 1.000 pc × 3,26 = 3.260 anos-luz (§13). Certo.
- 326 pc ÷ 40 pc = 8,15 → "oito vezes o raio" (§13). Certo.
- Carros em sentidos opostos: 100 + 100 = 200 km/h; 200 km ÷ 60 min = 3,33 km por minuto → "mais de 3 quilômetros" (§5). Certo.
- 200 K ÷ 5.772 K = 0,0347 → "cerca de 3,5%" (§16). Certo.
- 10^0,3 = 1,995 → "+0,3 dex equivale a cerca do dobro" (§18). Certo.
- 10^0,133 = 1,358 → "fator de 1,36" (§25). Certo.
- 17,3% ÷ 8,3% = 2,08 → "cerca do dobro" (§20). Certo.
- 13,9% ÷ 8,7% = 1,598 → "cerca de 1,6 vez" (§33). Certo.
- Métrica do artigo (x − y)/(x + y), definida na nota da Tabela B.1 (p. 22): (13,9 − 8,7) ÷ (13,9 + 8,7) = 5,2 ÷ 22,6 = 0,230 → 23% (§33). Certo. Com a definição de 2020: (20,2 − 11,7) ÷ (20,2 + 11,7) = 8,5 ÷ 31,9 = 0,266, coerente com os 26,5% do artigo (§38).
- 25,24 km/s ÷ 29,8 km/s = 0,85 → "pouco menos que a velocidade da Terra" (§22). 78,83 ÷ 25,24 = 3,12 → "mais de três vezes a das sobredensidades". 78,83 ÷ 29,8 = 2,65 (por isso a forma anterior estava errada).
- 4,90 − 3,60 = 1,30 bilhão de anos → "cerca de 1,3 bilhão de diferença" (§29). Certo.
- 0,08 UA ÷ 0,387 UA (Mercúrio) = 0,207 → "um quinto" (§21). Certo.
- Júpiter: 11,2 R⊕ > 9 R⊕ e 318 M⊕ > 90 M⊕, portanto acima dos limiares de gigante (§21). Coerente.
- log g do Sol: g = 274 m/s² = 27.400 cm/s²; log₁₀ 27.400 = 4,44 (§17). Certo.
- 10^0,047 = 1,11 → "raios cerca de 1,1 vez maiores" (§31). Certo.
- 0,193 desvio padrão ≈ 1/5 (§29; o artigo diz "∼1/5", p. 13). Certo.
- 401 + 1.722 + 1.020 = 3.143, igual ao número de vizinhanças bimodais (§8). Coerente.
- 3.222 − 3.176 = 46 hospedeiras removidas por terem menos de 400 vizinhas (§6).
- 3 × 237 = 711 estrelas; 331 + 337 = 668 planetas no campo e nas sobredensidades (§26, §31). Certo.
- 497 ÷ 668 = 74,4%; 287 ÷ 668 = 43,0%; 594 ÷ 668 = 88,9%; 212 ÷ 668 = 31,7%; 427 ÷ 668 = 63,9% (o "472" do texto daria 70,7%) (§31). Certo, com a ressalva da pendência 5.
- Fig. 4: 244 + 253 = 497; 141 + 146 = 287; 293 + 301 = 594; 208 + 219 = 427; 102 + 110 = 212. Coerente com o texto.
- 3.051 + 160 + 296 + 4 = 3.511 distâncias (§13; o artigo dá o total de 3.511, p. 18). Certo.
- 849 + 983 + 1.886 = 3.718 massas (§19). Certo.
- 78,5% + 21,1% = 99,6% e 81,0% + 16,6% = 97,6% → "quase todo o resto" (§26).
- 64% de 98 rodadas ≈ 63 rodadas (§33).

## 6. Figuras

As 20 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Os créditos estão no formato da ficha, as legendas não citam outras figuras pelo número do artigo e todos os marcadores ficam junto do parágrafo que trata do assunto.

- fig01 (Fig. 1): legenda correta (luminosidade também difere antes dos controles, como na imagem e na Tabela 1). Marcador depois do §26 e antes do §27, que descreve as curvas depois do pareamento.
- fig02 (Fig. 2): correta (400 e 1.689 estrelas; 237 e 237). Depois do §27, que cita os diagramas H-R das duas amostras.
- fig03 (Fig. 3): correta. Depois do §22 (velocidade peculiar antes do pareamento).
- fig04 (Fig. 4): legenda correta; texto alternativo corrigido (Metadados 1). Depois do §30 (estatística de energia, painel a) e antes do §31 (resultados dos painéis b a f).
- fig05 (Fig. 5): correta (228 e 243 planetas). Antes do §34, que descreve o diagrama raio-período.
- fig06 (Fig. 6): correta. Depois do §35 e antes do §36 (massas e excentricidades); cobre também §34 e §38.
- fig07 (Fig. D.1): corrigida (Erros 10). Antes do §15 (diagramas H-R dos catálogos).
- fig08 (Fig. D.2): correta (2.065 estrelas, média de 0,037, 1σ = 1,464, como na imagem; ver pendência 6). Depois do §15.
- fig09 (Fig. D.3): correta. Depois do §28 (movimento depois do pareamento).
- fig10 (Fig. D.4): corrigida (Erros 11). Depois do §29 (idades).
- fig11 (Fig. D.5): correta (1.565, 717 e 516 estrelas). Entre o §11 e o §12 (velocidades radiais).
- fig12 (Fig. D.6): correta. Depois do §13 (distâncias).
- fig13 (Fig. D.7): correta (médias de 88 a 110 K; dispersões de 116 a 216 K nos três pares mostrados). Depois do §16.
- fig14 (Fig. D.8): correta. Depois do §17.
- fig15 (Fig. D.9): correta (78, 624 e 161 estrelas; média de 0,085 dex entre GSP-Phot e APOGEE). Depois do §18.
- fig16 (Fig. D.10): correta (médias de −0,024 a 0,037; dispersões de 0,080 a 0,112). Depois do §19.
- fig17 (Fig. D.11): correta (1.341, 880 e 529 estrelas). Depois do §24 (idades discordantes).
- fig18 (Fig. D.12): correta (183 a 2.146 planetas por grupo; p < 0,001 em raio e massa). Entre o §20 e o §21, que trata dos planetas antes dos controles.
- fig19 (Fig. D.13): correta (descreve a curva como proporção de rodadas abaixo de cada valor-p, coerente com a imagem). Entre o §31 e o §32 (as 98 rodadas).
- fig20 (Fig. D.14): correta e cautelosa sobre HAT-P-57 (ver pendência 4). Antes do §9, que apresenta 11 Com e HAT-P-57.

## 7. Rodadas finais

Auditoria final feita em 18 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, contra o texto integral do preprint.

### Numeração e contagens

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.798 palavras em 46 parágrafos). A revisão de texto dividiu dois parágrafos, e a versão final tem 48: os §1 a §36 mantêm o número; o §37 da checagem virou o §37 e o começo do §38 (sistemas de estrela única); o §38 virou o fim do §38 e o §39 (definição de Júpiter quente de 2020); o §39 virou os §40 e §41 (vieses do estudo de 2020 e teste deixa-um-de-fora); os §40 a §46 são agora os §42 a §48. Pela numeração final, por exemplo, a correção 8 da lista de erros está no §41, as de completude 4 e 5 nos §39 e §40, a de completude 6 e a suavização 5 no §43, e o contexto externo atribuído na seção 3 aos §37, §40 e §42 está nos §38, §42 e §44. As posições das figuras na seção 6 continuam valendo.

### O que a revisão de texto mudou e o resultado da conferência

A comparação, parágrafo a parágrafo e palavra a palavra, da cópia guardada antes da revisão com a versão final mostra mudanças de estilo em todos os parágrafos (ordem das frases, verbos, pontuação, "pipeline" trocado por "rotina", "a equipe" e "os autores" alternados com "os pesquisadores" e "Royle e colegas"), a divisão de dois parágrafos e 335 palavras a mais (de 5.798 para 6.133), quase todas em explicações para o leigo: o que são histograma, curva cumulativa, espectro, DR3, semieixo maior, velocidade radial, completeza e viés de seleção; o que é a cinemática galáctica; o disco fino como "a camada achatada e relativamente jovem onde está o Sol"; os elementos alfa "(como oxigênio, magnésio e silício)"; e a analogia da gangorra para as oscilações de von Zeipel-Kozai-Lidov. Nenhum número, unidade, data ou trecho entre aspas mudou: a contagem automática de números e de citações das duas versões só difere no §33, onde "13,9% equivale a cerca de 1,6 vez 8,7%" virou "a fração das sobredensidades é perto de 1,6 vez a do campo" (mesma conta). Nenhum nome de pessoa ou instituição foi trocado.

Cada frase reescrita com número, nome, data, citação, relação de causa ou grau de certeza foi conferida contra o artigo. Todas conferem, menos uma, que foi corrigida:

1. §2. A checagem deixou "Teriam também um excesso de Júpiteres quentes", atribuído ao estudo de 2020; a revisão escreveu "Neles havia também um excesso", que vira afirmação da reportagem sobre os ambientes densos em geral. Ficou: "Segundo esse trabalho, neles havia também um excesso [...]" (p. 1: "reported that systems in over-dense phase-space environments host [...] an excess of hot Jupiters").

Conferidas e mantidas, entre outras: §16, temperatura "medida com mais precisão que a massa" ("linked with stellar mass, but better constrained", p. 6); §20, "pouco mais que o dobro" (17,3 ÷ 8,3 = 2,08); §23, "há menos de 1 bilhão de anos" passou a qualificar só as passagens de galáxias satélites, como no artigo ("recent (sub-Gyr) satellite galaxy passages", p. 1); §35, buscas que "deixam escapar poucos planetas de órbita curta" ("good completeness at short periods", p. 10); §37, marés que arredondam as órbitas ("enhanced tidal circularisation", p. 11); §40, "a maior fatia" no lugar de "sobretudo" para os 26,7% do HIRES e os 34,8% do Kepler, mais fiel ("dominated", p. 19); §41, os placares do teste deixa-um-de-fora iguais aos da Tabela B.1 (p. 22); §42, a relação entre metalicidade e distância de nascimento ao centro da Galáxia ("stellar Galactic birth radius", p. 2); §43, "impor simples limites mínimos e máximos [...] pode não bastar" ("applying lower and upper thresholds on AP ranges alone [...] may not be sufficient", p. 21); §44, "em tese" ("it is theorised", p. 12); §47, agradecimentos e apoio do ISSI (p. 14). Os acréscimos de contexto da revisão (o Sol no disco fino; oxigênio, magnésio e silício como elementos alfa) são fatos consolidados, de confiança alta.

Também na matéria, fora das frases mexidas pela revisão: §11, "paralaxe pelo menos dez vezes maior que o erro" passou a "paralaxe mais de dez vezes maior que o erro" (o critério é ϖ/σϖ > 10, p. 3).

Em figuras.json, a revisão (depois da checagem) só mudou a redação: "pipeline" por "rotina" (fig08, fig15, fig16, fig17), "da reamostragem" por "do pareamento" (fig01), "com força" por "de forma marcada" (fig18), "feitas" por "montadas" (fig06) e a pontuação dos textos alternativos de fig02 e fig06. Nenhum número nem sentido mudou. Créditos no formato da ficha, com autor, ano, estágio e licença; nenhuma legenda em português cita figura pelo número do artigo.

### Auditoria da postagem curta e do kit

A postagem e o kit foram escritos depois da checagem. Cada número, nome, data e citação foi conferido contra a matéria e o artigo: 3.176 hospedeiras; 401, 1.722 e 1.020; 8,3% e 17,3%; 1.000 sorteios e 98 versões; 237 hospedeiras por grupo; raios cerca de 1,1 vez maiores; 8,7% e 13,9%; 170 hospedeiras e 12,9% e 12,4%; SuperWASP (22,3%), HATNet (10,6%) e TESS (19,1%) entre os Júpiteres quentes; 3,60 e 4,90 bilhões de anos; sensibilidade de uns 10%; 40 parsecs, uns 130 anos-luz. A citação "elimina a maior parte dos vieses de seleção da amostra" é fiel ao resumo ("eliminates most sample selection biases"). Estágio certo (submetido, sem revisão por pares; nada diz "aceito"), "Saiba mais" igual ao DOI do arXiv de fonte.json, aspas curvas, tags_blog e tags_maiusculas idênticas (30, em maiúsculas), palavra-chave e as quatro secundárias presentes no texto, briefing com posições iguais às reais (antes dos parágrafos 1, 11 e 16). veiculo_curto e licenca_curta de fonte.json estão presentes e publicáveis.

Corrigido na postagem:

1. Parágrafo 2. Estava: "Pelo novo trabalho, boa parte dessa ligação vinha das próprias estrelas." Ficou: "Pelo novo trabalho, boa parte dessa ligação provavelmente refletia diferenças entre as estrelas comparadas." Motivo: os autores "postulam" que o sinal "provavelmente" vinha de vieses (p. 12), e parte deles é de distância e de busca, não das estrelas em si.
2. Parágrafo 7. Estava: "e pela base SIMBAD". Ficou: "e pela base de dados SIMBAD". Motivo: sigla sem explicação.
3. Parágrafo 9. Estava: "Estrelas ricas em metais formam mais planetas gigantes". Ficou: "Estrelas ricas em metais têm mais planetas gigantes". Motivo: é correlação ("giant planet occurrence scales with host star metallicity", p. 4), como na matéria.
4. Parágrafo 17. Estava: "A própria régua tem pontos cegos". Ficou: "A própria régua pode ter pontos cegos". Motivo: "It is also possible that our phase-space density metric itself is an inaccurate representation" (p. 12).
5. Parágrafo 18. Estava: "como a velocidade das estrelas e sua altura acima do plano da Galáxia". Ficou: "como a velocidade das estrelas e sua posição na Galáxia". Motivo: as "more direct metrics" das conclusões são "peculiar velocities, and Galactocentric coordinates" (p. 13); a altura acima do plano aparece só entre os indicadores usados por outros estudos (p. 12).

Corrigido no kit:

6. meta_texto, parágrafo 1. Estava: "uma equipe do ESO [...] usando o Gaia DR3". Ficou: "uma equipe do Observatório Europeu do Sul (ESO) [...] com dados do satélite Gaia, da ESA". Motivo: siglas sem explicação.
7. meta_texto, parágrafo 2. Estava: "de 8,3% no campo contra 17,3% nas regiões agrupadas". Ficou: "de 8,3% nas regiões de vizinhança rala contra 17,3% nas agrupadas". Motivo: "campo" é jargão sem explicação no meta-texto.
8. seo.meta_descricao. Estava: "Ao comparar estrelas parecidas, estudo com 3.176 hospedeiras vê sumir [...]". Ficou: "Comparando astros parecidos, estudo com 3.176 estrelas com planetas vê sumir [...]". Motivo: jargão "hospedeiras"; 154 caracteres, dentro do limite de 155.

Conferidos e mantidos: título SEO ("pouco dependem", coerente com "effects due to phase-space density of the order ∼10% or greater are unlikely", p. 12), títulos alternativos, linha fina, manchete, chamada e cenas do briefing. Linha da revista: ver pendência 19.

### Alterado por último

Nada ficou sem conferência. As últimas mudanças de conteúdo foram as desta rodada, todas conferidas contra o artigo; depois delas só se regravaram as contagens (estimativa_palavras de 6.133 para 6.136 em editorial.json; seo.contagem_palavras de 819 para 822 em kit.json) e se rodaram os validadores.

Estado final: reportagem com 6.136 palavras, 48 parágrafos e 20 figuras; postagem curta com 822 palavras em 18 parágrafos no corpo e 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, 0 erro e 0 aviso.

Revisão final da edição: oito achados confirmados, aplicados em sete mudanças (dois deles pediam a mesma troca no meta-texto do kit). (1) post-blog.md, parágrafo 7: "Os dados das estrelas saíram do Gaia DR3 [...], completado pelos levantamentos APOGEE [...] e pela base de dados SIMBAD" → "Os dados das estrelas saíram dele, do Gaia DR3 [...], dos levantamentos APOGEE [...] e da base de dados SIMBAD". Motivo: o arquivo da NASA também forneceu dados das estrelas (resumo, p. 1; §2.2.3, p. 3; Apêndice A.9, p. 18: 3.711 das 3.712 luminosidades e 1.886 massas). (2) post-blog.md, parágrafo 8: "17,3% dos das sobredensidades, pouco mais que o dobro" → "17,3% nas sobredensidades, o dobro, pelas contas da reportagem". Motivo: a razão 17,3 ÷ 8,3 = 2,08 é conta da redação; o artigo só dá as duas porcentagens (p. 4). (3) post-blog.md, parágrafo 16: "as hospedeiras agrupadas se movem como as do disco fino [...], e têm idade mediana" → "as hospedeiras agrupadas, quase 90% com movimento típico do disco fino [...], têm idade mediana". Motivo: o artigo fala da maioria, 89,0% na amostra principal (p. 6) e 87,5% antes do pareamento (p. 5). (4) kit.json, meta_texto, parágrafo 2: "de 8,3% nas regiões de vizinhança rala" → "de 8,3% dos planetas nas regiões de vizinhança rala". Motivo: porcentagem com a base, a fração dos planetas de cada subamostra (p. 4; nota da Tabela 3, p. 10). (5) figuras.json, fig17: "mostram por que a equipe não conseguiu usar a idade como controle" → "ilustram um dos dois motivos de a equipe ter deixado a idade fora dos controles". Motivo: foi escolha da equipe, e a discordância entre as idades vem como segundo motivo ("Furthermore", §3.4, pp. 5-6), como no parágrafo da matéria que antecede a figura. (6) figuras.json, fig15: ", o que levou a equipe a dar prioridade ao APOGEE" → " e ficou em último lugar na ordem de preferência. A equipe deu prioridade ao APOGEE pela homogeneidade, pela precisão e pela boa concordância com os catálogos maiores". Motivo: o artigo não liga a escolha do APOGEE à superestimativa do GSP-Phot (Apêndice A.9, pp. 18-19; p. 3, "most precise and homogeneous catalogues"); a frase foi dividida em duas para não passar de 50 palavras. (7) figuras.json, fig06: "Azul indica o campo; magenta, as sobredensidades" → "Azul-escuro indica o campo; vermelho-escuro, as sobredensidades". Motivo: as curvas da imagem são azul-marinho e bordô, como dizem o texto alternativo do mesmo item e as legendas das fig04, fig10 e fig18 (legenda da Fig. 4 do artigo, p. 8: "dark blue" e "dark red"). Nenhum achado confirmado ficou sem aplicar. As contagens não mudaram, e os JSON da matéria já estavam com recuo de 2 espaços.

Estado final: reportagem com 6.136 palavras, 48 parágrafos e 20 figuras; postagem curta com 822 palavras em 18 parágrafos no corpo e 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, 0 erro e 0 aviso.
