# Dossiê: matéria escura escondida na história da reionização

Fontes: [A] artigo, Wang e Shan (2026), ApJL 1012, L3 (página do PDF entre parênteses); [C] comunicado da Academia Chinesa de Ciências, 1º/12/2026; [U] post do Universe Today, 22/12/2026; [X] resumos no arXiv de trabalhos anteriores dos autores. "CONTA" é cálculo da redação.

## 1. Fato central

Zihan Wang (Universidade de Oxford) e Huanyuan Shan (Observatório Astronômico de Xangai), em artigo publicado em 19 de novembro de 2026 na The Astrophysical Journal Letters, mostram com equações e 230 simulações que as medidas usuais da reionização quase não distinguem a matéria escura padrão de uma versão cujas partículas colidem entre si, porque o efeito delas pode ser compensado ajustando a eficiência de formação de estrelas e a fração de luz ionizante que escapa das galáxias; a saída que propõem é medir a forma das regiões ionizadas com a linha de 21 cm do hidrogênio neutro, no futuro SKA-Low.

Natureza: trabalho teórico e de simulação, com reanálise de medidas já publicadas. Resultado principal negativo. **Nenhum sinal de matéria escura foi detectado e nenhuma observação nova foi feita.** O trecho sobre o SKA é previsão.

O que há de novo, segundo os autores: o produto fesc × f⋆,0 já era conhecido (Wyithe et al. 2010); o artigo acrescenta que, deixando a matéria escura variar, nem somar várias medidas resolve (p. 2).

## 2. Inventário de dados

### Registro (p. 1)
- Recebido em 14/5/2026; revisado em 23/7; aceito em 5/8; publicado em 19/11/2026. O cabeçalho das páginas traz "2026 November 20": usar 19 de novembro (texto do artigo, Crossref e [C]).
- Wang: Departamento de Física, Oxford. Shan: Observatório Astronômico de Xangai, Academia Chinesa de Ciências. Dois autores. Financiamento: NSFC da China, 12533008 (p. 6).
- [C] fala em estudo "led by the Shanghai Astronomical Observatory" e chama Wang de primeiro autor; no artigo, ele assina por Oxford. Registrar as duas coisas.
- CC BY 4.0. Preprint: arXiv:2605.01380, de 2/5/2026.

### Resumo e introdução (p. 1-2)
- Discordâncias persistentes de "factor-of-2-to-5" na última década em fesc (fração de escape) e f⋆,0 (eficiência máxima de formação estelar), agravadas pelas galáxias inesperadamente brilhantes do JWST em z > 10.
- A introdução diz que análises dos "identical Planck and JWST datasets" chegam a fesc que diferem "by a factor of 5".
- Exemplos: fesc ∼ 20% em z > 6 (Naidu et al. 2022); fesc tão baixa quanto 5% (Finkelstein et al. 2019). (A razão entre esses dois é 4. CONTA.)
- Profundidade óptica de Thomson do Planck: τ = 0.054 ± 0.007.
- UVLF (contagem de galáxias por brilho ultravioleta) medida pelo JWST até z > 14. Lyα em z ∼ 6–8. Contínuo de Lyman direto em z ∼ 3–6.
- Equação 1: ṅion(z) = fesc × ξion × ρUV(z); ξion ≈ 10^25.2 Hz erg⁻¹; ρUV ∝ f⋆,0. Logo, a taxa de fótons ionizantes depende do produto.
- Papel de cada medida: τ, fração neutra e Lyα só veem o produto; a UVLF fixa f⋆,0 sozinha, **mas apenas se a matéria escura estiver fixada de antemão**. A degenerescência é exata com os parâmetros da matéria escura fixos e *quase* exata quando eles variam.

### Degenerescência com matéria escura autointeragente, SIDM (p. 2-3)
- σ/m ∼ 1–10 cm² g⁻¹ produz núcleos de densidade que suprimem a formação de estrelas.
- f⋆,0 precisa ficar 6%–81% acima do valor do modelo padrão (CDM). **O 81% é o caso extremo: σ/m = 10 cm² g⁻¹ e η = 0.5** (Figura 1b).
- Comparação com τ e oito medidas de fração neutra em z = 6.5–9.9: Δχ² ≲ 0.6 em todos os pontos, "far below any exclusion threshold".
- fesc absorve o resíduo (≲8%, Figura 1b).
- Tabela 1 (σ/m; η; f⋆,0; fesc; razão do produto; Δχ²):
  1; 0.10; 0.021; 0.067; 1.06; +0.09 | 1; 0.25; 0.023; 0.064; 1.13; +0.26 | 1; 0.50; 0.027; 0.064; 1.32; +0.62
  5; 0.10; 0.021; 0.067; 1.10; +0.08 | 5; 0.25; 0.025; 0.064; 1.23; +0.22 | 5; 0.50; 0.034; 0.059; 1.57; +0.62
  10; 0.10; 0.021; 0.067; 1.10; +0.07 | 10; 0.25; 0.025; 0.064; 1.24; +0.18 | 10; 0.50; 0.035; 0.062; 1.68; +0.53
  Referência CDM: χ² = 3.7, τ = 0.055, fesc = 0.067.
- Os fatores de supressão ponderados pela UVLF e pela emissão ionizante concordam em 1%–5%.
- Massa média dos halos que dominam a emissão: 10^10.75 M⊙ em z = 7 (CONTA: cerca de 56 bilhões de sóis); 77% dos fótons vêm de halos com M > 10^10.5 M⊙ (cerca de 32 bilhões).

### Simulações (p. 3, 4, 6, 7, 8)
- 230 simulações de N corpos com o código GIZMO, só de matéria escura: 140 com seção de choque constante (5 massas × 7 seções × 4 redshifts: M = 10^9 a 10^11 M⊙; σ/m = 0–20 cm² g⁻¹; z = 0, 4, 7, 10) + 90 com seção dependente da velocidade (nove combinações, z = 4 e 7). **O total é 230, não 230 + 90.**
- São halos isolados, com 5 × 10⁵ partículas cada, evoluídos por 0.5 bilhão de anos. Não são simulações do cosmo inteiro. Teste com 2 × 10⁶ partículas: diferenças <1% em Δbind.
- 210 pares SIDM-CDM; cinco raios (0.3, 0.5, 1.0, 2.0, 5.0 kpc).
- Δbind = quanto a energia de ligação gravitacional do gás no centro diminui. Halo de 10^10 M⊙, z = 7, R < 0.5 kpc: 0.24, 0.62 e 0.72 para σ/m = 1, 5 e 10 ("24%–72%").
- Com a massa (σ/m = 10, z = 7): 0.16 em 10^9 M⊙ e 0.94 em 10^11 M⊙ (Tabela 2). Inclinação ≈ +0.37.
- Acima de cerca de 2 kpc a ligação aumenta ligeiramente (−0.06 em r < 2.0 kpc, σ/m = 10, z = 7; Tabela 3).
- Saturação acima de σ/m ∼ 5 cm² g⁻¹; A ≈ 0.73, σcrit ≈ 3.2 cm² g⁻¹.
- Velocidade circular do halo ≈ 70 km s⁻¹ em z = 7.

### As sondas usuais (p. 4-5)
- UVLF sozinha: Δχ² = 0.002–0.21 em 252 pontos. τ e fração neutra: ≲ 0.6. Lyα: herda a dependência, mas **não foi ajustada separadamente** (quadro ilustrativo).
- Zero de nove modelos excluídos em todas as configurações com fesc medida diretamente (Tabela 5).
- Deriva residual de 2%–23% na razão de emissividade entre z = 6 e z = 12, abaixo da precisão atual.

### A saída pela linha de 21 cm (p. 4-5, 9-10)
- Mecanismo: na CDM, p ≈ 0.10, cerca de 10% dos halos "acesos" por vez, cada um a ∼10 × a taxa média; na SIDM com σ/m = 10, p ≈ 0.30, cerca de 3 × mais fontes ativas, cada uma moderadamente brilhante. Com a mesma quantidade de hidrogênio ionizado, muda a distribuição das regiões.
- β₀ (número de Betti zero): número de regiões ionizadas distintas.
- **Característica de Euler, V₂: +18% ± 1%** para σ/m = 10, com metade do hidrogênio neutro, em 256³; +23% em 128³. Três realizações. Cinco variantes da receita de emissão: +15% a +18% (256³).
- **Os 18% são da característica de Euler, não de β₀.** β₀ na Figura 1c, com fração neutra 0.5, difere cerca de 10%–12% (leitura do gráfico, aproximada).

| Previsão, SKA1-Low, z = 7 | σ/m = 1 | 5 | 10 |
|---|---|---|---|
| Espectro de potência, 1000 h por apontamento | 3.9σ | 14.8σ | 18.3σ |
| Espectro de potência, 5000 h | 4.3σ | 16.0σ | 19.8σ |
| Topologia β₀, 1000 h | 0.5σ | 1.5σ | 2.0σ |
| Topologia β₀, 5000 h | 1.0σ | 2.9σ | 4.1σ |

- Tudo isso no cenário **otimista** de subtração de primeiros planos. No moderado, o espectro de potência fica abaixo de 2.6σ mesmo com 5000 h, e a topologia abaixo de 0.8σ.
- Limiar de 5σ do espectro de potência: σ/m ≈ 2 cm² g⁻¹ com 1000 h.
- Levantamento suposto: 10 graus quadrados em dois apontamentos (CONTA: umas 50 luas cheias de área); 1000 h por apontamento = 2000 h no total (CONTA: 83 dias corridos); 5000 h = 10,000 h. Frequência 177.6 MHz, banda de 8 MHz.
- P21 aumenta ∼2–2.6 × em k ≈ 0.05 h Mpc⁻¹ para σ/m = 5–10; a diferença some em k ≈ 0.4–0.5.

### Implicações (p. 5-6)
- O argumento vale para outras hipóteses que suprimam a UVLF de modo suave: matéria escura morna, difusa (*fuzzy*) e partículas de decaimento tardio.
- fesc = 0.05 num grupo e 0.20 em outro não seria erro sistemático, e sim direção mal determinada pelos dados.
- Calibração a partir de simulações FIRE-2: η = 0.11 ± 0.03; αesc = 0.37 ± 0.05.

### Do comunicado [C]
- O estudo anterior, "reported in July 2026", tratou da mesma degenerescência diante das galáxias brilhantes do JWST. Pelo tema, corresponde a "The JWST early galaxy crisis resolved by a reionization degeneracy" (arXiv:2605.03635, DOI 10.3847/2041-8213/ae88f1); a correspondência é inferência, não está dita em [C].
- Confere com [A]: 81%, 1%–5%, 18%, 1.000 h, 5σ, 2 cm² g⁻¹.

### Inconsistências e pontos a tratar com cuidado
1. **O exemplo dos 81% parece já descartado.** Na Figura 4, a área azul (UVLF + massas estelares, trabalho anterior dos autores, 95%) cobre σ/m = 10 com η = 0.5. Lidos no gráfico, cinco dos nove modelos testados caem nessa área: (5; 0.25), (5; 0.5) e os três com σ/m = 10. O artigo não comenta. Não contradiz a tese (a exclusão usa também massas estelares), mas impede escrever que "nada hoje limita esses modelos". Os 81% devem vir como caso extremo.
2. η calibrado é 0.11 ± 0.03, bem abaixo do 0.5 do exemplo; a faixa lilás da Figura 4 vai de cerca de 0.08 a 0.20, mais larga que esse valor.
3. **Legenda interna da Figura 2(b) com cores trocadas**: rotula de "σ/m = 1" a curva vermelha, que tem os valores de σ/m = 10 nas Tabelas 2 e 3. As da Figura B1 estão certas.
4. fesc de referência da CDM: 0.13 (calibração, p. 8) e 0.067 (Tabela 1), quase o dobro; o produto da linha tracejada (2.5 × 10⁻³) também é cerca do dobro do que sai da Tabela 1. O artigo não explica. Não comparar esses valores no texto.
5. Figura 3(f): a linha é rotulada "95% CL", e o texto fala em >5σ para os seis pontos.
6. "Fator de 2 a 5" no resumo, "fator de 5" na introdução.
7. O modelo analítico põe o sinal dominante em escalas intermediárias; as simulações, em escalas grandes. Os autores usam só as simulações nas previsões (p. 9).
8. O resumo do preprint 2604.10726 dava aumento de ∼60–70% na característica de Euler (128³); este artigo dá 23% (128³) e 18% (256³). A previsão encolheu.
9. O resumo do preprint 2605.01380 punha a UVLF entre as medidas sensíveis só ao produto; a versão publicada corrige: ela fixa f⋆,0. Usar só a versão publicada.

## 3. Citações possíveis

1. "Among the reionization-history probes, only observables sensitive to the spatial morphology of ionized regions are structurally orthogonal to the global emissivity normalisation" (p. 1)
2. "Dark matter freedom therefore opens a degenerate direction in the joint space" (p. 1-2)
3. "This degeneracy reframes the long-standing disagreement in fesc as a structural limitation rather than a failure of individual analyses" (p. 2)
4. "They are different projections of the same scalar quantity" (p. 4, sobre τ, fração neutra e Lyα)
5. "this is the product degeneracy manifesting as an underconstrained direction in parameter space, not a systematic error" (p. 5)
6. "The product degeneracy is a generic property of reionization-era dark matter constraints." (p. 5)
7. "Claims of dark matter constraints from τ or x̄HI(z) that do not marginalize over fesc with physically motivated priors should be interpreted with caution." (p. 5)
8. "The definitive test requires 21 cm spatial statistics from SKA1-Low" (p. 6)
9. "constitutes a fundamental barrier to dark matter constraints" (p. 6)
10. "The immunity is therefore structural, not a property of a particular statistic." (p. 9)
11. Zihan Wang, no comunicado [C] (não é entrevista ao Universe Today): "This work extends our degeneracy framework into dark matter physics and confirms that spatial structure, not global history, holds the key to detecting dark matter with reionization." / "We found that even when dark matter signatures are concealed in the global reionization history, they may survive in the spatial structure of ionized regions." / "This provides new physical insight and an observational direction for probing dark matter through cosmic reionization." O "confirms" é do autor; o artigo sustenta por simulação.

## 4. Ressalvas declaradas pela fonte

- Os 5σ dependem de remoção otimista de primeiros planos; no cenário moderado nada chega a 2.6σ (p. 5, 9). As seções de choque mais baixas exigem desempenho "at the optimistic end" (p. 6).
- A independência do sinal de 21 cm vale "within the adopted source and reionization framework" (p. 2).
- Medidas independentes e precisas das galáxias também poderiam quebrar a degenerescência (p. 1, 4): o 21 cm não é a única saída em princípio.
- O elo entre halo e estrelas (η) vem de simulações em z = 0, extrapolado para z ≥ 6; faltam simulações hidrodinâmicas de SIDM em z > 6 (p. 8-9).
- Supõe-se que o gás acompanha a matéria escura (p. 6); as 230 simulações não têm gás nem estrelas.
- αesc é calibrado numa sequência de halos CDM, por falta de simulações de transporte radiativo com SIDM (p. 9).
- fesc do modelo não equivale à medida em galáxias individuais (p. 1).
- A previsão de topologia é "conservative, supplementary" (p. 10).
- Observação da redação: a exclusão por UVLF + massas e parte do mecanismo se apoiam em dois preprints, um da dupla (arXiv:2604.19726) e outro só de Wang (arXiv:2604.10726), citados na lista como arXiv.

## 5. Mapa de contexto

- Spergel e Steinhardt (2000): referência citada para a matéria escura autointeragente. Kaplinghat et al. (2016), Bullock e Boylan-Kolchin (2017), Tulin e Yu (2018): núcleos de halos e problemas de pequena escala.
- Wyithe et al. (2010): degenerescência entre escape e eficiência.
- Navarro, Frenk e White (1997): perfil com pico central (NFW).
- Planck Collaboration (2020): τ. Greig et al. (2017): quasar ULAS J1120+0641, z = 7.08. Umeda et al. (2024) e Mason et al. (2019, 2026): fração neutra. Donnan et al. (2024), Harikane et al. (2025): UVLF do JWST.
- Simulações SPHINX (Rosdahl et al. 2022), THESAN (Yeh et al. 2023), FIRE-2 (Gutcke et al. 2026).
- Koopmans et al. (2015), Mellema et al. (2013): ciência de 21 cm com o SKA.
- Próximos passos: medir fesc e f⋆,0 separadamente; largura equivalente de Lyα; aglomeração de galáxias (BEACON, Kreilgaard et al. 2026); simulações com gás; levantamentos profundos do SKA1-Low.

### Erros do post [U] que não devem passar
- A linha de 21 cm **não** é radiação liberada pela reionização: vem do hidrogênio neutro e some onde ele é ionizado.
- As marcas ficam nas regiões ionizadas do meio intergaláctico, não "within early galaxies".
- Os fatores de 2 a 5 estão nas interpretações, não nos dados do Planck e do JWST.
- SKA em operação "next year": **não confirmado**; omitir a data.
- As 230 simulações cobrem halos de matéria escura, não galáxias.

## 6. Conceitos para o leitor leigo

- **Reionização.** CONTEXTO: cerca de 380 mil anos após o Big Bang, elétrons e prótons formaram hidrogênio neutro. A luz ultravioleta das primeiras galáxias voltou a arrancar os elétrons, em bolhas que cresceram e se fundiram até cerca de 1 bilhão de anos. FONTE [C]: ocorreu no primeiro bilhão de anos.
- **Redshift (z).** CONTEXTO: a expansão estica a luz; z maior é época mais antiga. Idades aproximadas (CONTA, cosmologia padrão): z = 14, 300 milhões de anos; z = 10, 470 milhões; z = 7, 760 milhões; z = 6, 930 milhões; z = 4, 1,5 bilhão.
- **Fração de escape.** FONTE: fração dos fótons ionizantes que deixa a galáxia. CONTEXTO: o resto é absorvido por gás e poeira internos.
- **Eficiência de formação estelar.** CONTEXTO: parcela do gás disponível que vira estrela. FONTE: f⋆,0 é o valor de pico.
- **Degenerescência.** CONTEXTO: combinações diferentes de parâmetros que dão a mesma observação. Se só se conhece a área de um retângulo, há infinitos pares de base e altura. Não tem relação com degradação.
- **Profundidade óptica de Thomson.** CONTEXTO: mede quanto da radiação cósmica de fundo foi espalhada por elétrons livres. 0.054 equivale a uns 5% dos fótons (CONTA: 1 − e^−0.054 = 5.3%). É um número só, somado ao longo da história.
- **Função de luminosidade ultravioleta.** CONTEXTO: censo de quantas galáxias há em cada faixa de brilho.
- **Matéria escura fria e autointeragente.** CONTEXTO: a fria só age pela gravidade, na prática, e forma halos com pico central. Na autointeragente, as partículas também colidem entre si, trocam energia e achatam o centro. Ambas são hipóteses sobre a natureza da matéria escura; nenhuma partícula foi detectada.
- **Seção de choque por massa (cm²/g).** CONTEXTO: mede a chance de colisão; é a área efetiva de alvo oferecida por grama. 1 cm² por grama é cerca da área de uma unha por grama de matéria.
- **Linha de 21 cm.** CONTEXTO: o elétron e o próton do átomo neutro têm spins; quando a orientação relativa muda, o átomo emite ou absorve em 21 cm, 1.420 MHz. Vinda de z = 7, chega esticada oito vezes, a 1,69 m. FONTE: 177.6 MHz.
- **Topologia, número de Betti, característica de Euler.** FONTE: β₀ conta regiões ionizadas distintas. CONTEXTO: a característica de Euler combina peças separadas, túneis e cavidades; descreve conexão, não tamanho.
- **Espectro de potência.** CONTEXTO: diz quanta variação há em cada escala, como a análise de graves e agudos de um som; não é imagem.
- **Primeiros planos.** CONTEXTO: a Via Láctea e outras galáxias emitem em rádio com intensidade milhares de vezes maior que a do sinal buscado. FONTE: o céu nessa frequência tem cerca de 229 K.
- **Sigma.** CONTEXTO: distância entre resultado e acaso; 5σ é a convenção usual de descoberta em física de partículas. Aqui são sigmas *previstos*, não medidos.
- **SKA-Low.** CONTEXTO: parte de baixa frequência do Square Kilometre Array, em construção na Austrália Ocidental, com antenas fixas em forma de árvore; a parte de frequência média fica na África do Sul. O artigo trata só do SKA-Low.

## 7. Analogias e aberturas

Analogias:
1. A conta do restaurante: sabendo só o total, não dá para saber se foram muitos pratos baratos ou poucos caros. O total é a ionização; pratos e preços, estrelas e escape.
2. A cidade à noite: a mesma luz total pode vir de poucos holofotes (CDM) ou de muitos postes (SIDM). Um medidor de luz não distingue; uma foto aérea, sim.
3. O queijo suíço: dois queijos com o mesmo volume de buracos, um com muitos furos e outro com poucos; a balança não separa, a fatia separa. (Limite: as bolhas reais se fundem.)

Aberturas:
1. O nevoeiro de hidrogênio furado por bolhas de luz há mais de 12,8 bilhões de anos, e a pergunta: o que o desenho das bolhas guarda?
2. Dois grupos, os mesmos dados do Planck e do JWST, respostas de 5% e 20%, e ninguém errou a conta.
3. Dois universos simulados com a mesma quantidade de gás ionizado e mapas diferentes.
A vizinha `06-galaxia-materia-escura-leda` abre com noite de telescópio no Havaí e luz de 58 milhões de anos, e usa a analogia do poço: evitar as duas.

## 8. Inventário visual

O artigo tem 7 figuras (nenhuma nos apêndices C a F) e 6 tabelas. Legendas originais integrais em `figuras.json`.

| Arquivo | Rótulo | Página | Conteúdo | Onde rende |
|---|---|---|---|---|
| fig01 | Figure 1 | 2 | dados publicados ao longo da curva; troca entre fatores; β₀ | tese central |
| fig02 | Figure 2 | 3 | halos simulados: densidade e perda de ligação | o que a SIDM faz; avisar da legenda trocada em (b) |
| fig03 | Figure 3 | 5 | seis sondas, nove modelos | cegueira das medidas e exceção |
| fig04 | Figure 4 | 5 | área já excluída e limiares do SKA-Low | previsões e limites |
| fig05 | Figure B1 | 7 | efeito por raio, z = 4 e 7 | simulações |
| fig06 | Figure B2 | 7 | saturação | simulações |
| fig07 | Figure B3 | 7 | colisões dependentes da velocidade | robustez |

Na fig05, as curvas finas de fundo não são explicadas no artigo; não interpretá-las.

Imagens do post, para a etapa de imagens:
- ut01 (1024 × 576): linha do tempo do cosmo, crédito "Big Think/Ben Gibson/NASA/Pablo Carlos Budassi". Origem e licença não confirmadas; não é imagem da NASA apenas. Os rótulos são discutíveis: "Ionization" sobre as primeiras estrelas e "Re-ionization" estendida quase até hoje, embora a reionização tenha terminado por volta de 1 bilhão de anos. Se entrar, a legenda precisa dizer isso.
- ut02 (985 × 382): quadro de quatro etapas das bolhas de reionização, NASA, ESA, CSA, Joyce Kang (STScI). A melhor para explicar o assunto. É ilustração do processo, não cena "just after" a reionização, como diz o post.
- ut03 (1050 × 1050): simulação da teia cósmica, crédito NASA; não é do artigo.

## 9. Imagens acrescentadas

Total: 12 imagens (7 do artigo, 3 do post do Universe Today, 2 de acervo).

| Arquivo | Origem | Licença | Onde rende |
|---|---|---|---|
| fig08 | post do Universe Today, imagem 1 | não informada no post; só o crédito da legenda (Big Think/Ben Gibson/NASA/Pablo Carlos Budassi) | linha do tempo: quando ocorreu a reionização. O rótulo "Re-ionization" é enganoso; a legenda avisa |
| fig09 | post, imagem 2; cópia maior da página da NASA | NASA, ESA, CSA, STScI: uso livre com crédito | explicação das bolhas; boa candidata à abertura |
| fig10 | post, imagem 3 | crédito NASA na legenda do post; página original não localizada | o que é matéria escura e halo |
| fig11 | NASA, campo do quasar J0100+2802, James Webb, 2023 | uso livre com crédito (NASA) | galáxias que ionizaram o gás; medidas do James Webb |
| fig12 | ESA, mapa da radiação cósmica de fundo, Planck, 2013 | CC BY-SA 3.0 IGO | profundidade óptica medida pelo Planck |

- fig11: a página informa 117 galáxias, 59 delas à frente do quasar, e bolhas ionizadas de 2 milhões de anos-luz de raio em torno das galáxias. É trabalho da equipe EIGER, não de Wang e Shan.
- fig12: é o mapa de temperatura de 2013; o valor τ = 0.054 citado no artigo é de análise posterior (Planck Collaboration, 2020).
- Nenhuma imagem de acervo mostra o SKA-Low: não escrever que há foto do radiotelescópio.
