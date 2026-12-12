# Dossiê — Por que a vida é quente

Fonte principal: Schilling, T., Warren, P. & Poon, W. C. K. (2026). "Why life is hot". Journal of the Royal Society Interface, volume 23, número 245, artigo 20260171. DOI 10.1098/rsif.2026.0171. PubMed Central PMC13847680 (PMID 43154572). Acesso aberto, licença CC BY 4.0. PDF de 12 páginas, com 6 figuras e 1 tabela. As páginas citadas abaixo são as do PDF publicado.

Fonte secundária: post do Astrobiology.com "Why Life Is Hot" (11 de dezembro de 2026, 18h15 UTC, assinado por Keith Cowing), que reproduz o comunicado da Universidade de Freiburg. O texto do post está truncado: termina na palavra cortada "Themal". Etiquetas do post: biochemistry, biosignature, imaging, Metabolism, thermal, thermodynamics, University of Freiburg. O site da universidade não foi consultado (não liberado nesta sessão).

Versão anterior (não usar como fonte): manuscrito no arXiv, 2512.04725, categorias cond-mat.soft e physics.bio-ph, licença CC BY-NC-ND 4.0, com três versões: v1 de 4 de dezembro de 2025, v2 de 13 de fevereiro de 2026 e v3 de 18 de setembro de 2026. No arXiv, o segundo autor aparece como "Patrick B. Warren" e o terceiro como "Wilson Poon"; no artigo publicado, "Patrick Warren" e "Wilson C. K. Poon".

---

## 1. Fato central

A física Tanja Schilling (Universidade de Freiburg, Alemanha), com Patrick Warren (Hartree Centre, Sci-Tech Daresbury, Reino Unido) e Wilson C. K. Poon (Universidade de Edimburgo, Reino Unido), propôs num trabalho teórico publicado em dezembro de 2026 no Journal of the Royal Society Interface que boa parte do calor que todos os seres vivos dissipam é o preço de um mecanismo químico genérico, o acoplamento de redes de reações a "moedas de energia" como ATP e GTP mantidas muito longe do equilíbrio, que permite às células otimizar precisão, robustez e sensibilidade; calcularam que só a revisão cinética da síntese de proteínas na bactéria Escherichia coli responde por cerca de 0,2 pW por célula na fase de crescimento, uma fração significativa dos 1 a 4 pW medidos por calorimetria, e mostraram num modelo que o ganho de precisão satura num grau de desequilíbrio que coincide com o observado nos organismos, o que explicaria por que a vida "esquenta" e por que as taxas metabólicas por quilo variam tão pouco entre os domínios da vida.

---

## 2. Inventário de dados

### 2.1 Identificação e dados editoriais (p. 1 e p. 9)

- Título: "Why life is hot" (p. 1).
- Autores, como no PDF (p. 1): Tanja Schilling (1), Patrick Warren (2) e Wilson C. K. Poon (3).
- Afiliações (p. 1; conferidas no artigo.xml): (1) Faculty of Mathematics and Physics, University of Freiburg, Freiburg, Germany; (2) Hartree Centre, Sci-Tech Daresbury, Daresbury, UK; (3) University of Edinburgh, Edinburgh, UK.
- ORCID (p. 1): TS, 0000-0001-8586-6601; PW, 0000-0002-0189-2704.
- Autora para correspondência: Tanja Schilling (p. 1).
- Tipo: Research. Subject Category: Life Sciences–Physics interface. Subject Areas: biophysics, bioenergetics. Keywords: stochastic thermodynamics, metabolism, heat dissipation (p. 1).
- Citação sugerida pela revista: "Schilling T, Warren P, Poon WCK. 2026 Why life is hot. J. R. Soc. Interface 23: 20260171. https://doi.org/10.1098/rsif.2026.0171" (p. 1).
- Datas: Received 13 February 2026; Accepted 7 October 2026 (p. 1). O artigo.xml acrescenta revisão recebida em 17 de setembro de 2026 ("rev-recd"), data de publicação eletrônica ("pub") 9 de dezembro de 2026 e data do fascículo ("collection") 1º de dezembro de 2026. O registro do PubMed Central (meta.json) dá "2026 Dec 9". A data "1º de dezembro" que aparece no resumo do PubMed é a do fascículo, não a da publicação do artigo. Conclusão: publicado em 9 de dezembro de 2026, no fascículo de dezembro de 2026 (volume 23, número 245).
- Licença (p. 1): "© 2026 The Authors. Published by the Royal Society under the terms of the Creative Commons Attribution License http://creativecommons.org/licenses/by/4.0/, which permits unrestricted use, provided the original author and source are credited."
- Contribuições (p. 9): T.S.: concepção, análise formal, metodologia, visualização, redação do original, revisão e edição; P.W.: análise formal, metodologia, software, validação, visualização, revisão e edição; W.C.K.P.: concepção, curadoria de dados, validação, revisão e edição.
- Dados (p. 9): "We have not generated any new data, but analysed existing data. All data we used have already been published elsewhere and are publicly accessible." É trabalho teórico e numérico sobre dados publicados por outros.
- Uso de IA (p. 9): os autores declaram não ter usado tecnologias de IA na criação do artigo.
- Ética (p. 9): não exigiu aprovação de comitê de ética.
- Conflito de interesses (p. 9): nenhum declarado.
- Financiamento e origem (p. 9): Poon agradece ao Isaac Newton Institute for Mathematical Sciences (Cambridge) pelo programa de 2023 "New statistical physics in living matter" (apoiado pela bolsa EPSRC EP/Z000580/1), onde as perguntas que levaram ao trabalho "were first conceived"; Schilling agradece ao Higgs Centre for Theoretical Physics da Universidade de Edimburgo, que financiou em parte uma visita sabática a Edimburgo, "where the research was initiated and substantially completed".
- Agradecimentos (p. 9): Anja Seegebrecht, Thorsten Friedrich, Thorsten Hugel, Daan Frenkel, Andreas Härtel e Stefan Miller, pelos comentários ao manuscrito.
- Scripts (p. 10 e p. 11): o script em Python que implementa o modelo de revisão cinética e gera a figura do fluxo e da taxa de erro, e os scripts da análise de balanço de fluxos, estão "available on request" (disponíveis mediante pedido, não publicados).

### 2.2 Resumo (p. 1)

- A evolução por seleção natural leva a fenótipos de aptidão crescente; para redes de reações químicas celulares, isso significa otimizar várias "funções de aptidão" (fitness functions), como robustez, precisão ou sensibilidade a estímulos externos.
- Tese: esses objetivos diversos podem ser alcançados por um mecanismo versátil e genérico, o acoplamento das redes de reações a reservatórios "strongly out of equilibrium".
- Com teoria e cálculos numéricos ("Using theory and numerics"), mostram que esse mecanismo de otimização tem como preço uma dissipação de calor significativa.
- Calculam o fluxo de calor causado pela revisão cinética (kinetic proofreading) em Escherichia coli e mostram que ele é "a significant fraction" do fluxo de calor total medido experimentalmente nesse organismo-modelo.
- Demonstram que o grau de otimalidade alcançável satura e que a natureza "appears to operate near saturation despite high energetic costs".
- Conclusão: "life is hot" em grande parte por causa da necessidade de um mecanismo versátil para otimizar várias funções de aptidão.

### 2.3 Introdução (p. 1–2)

- Duas características da vida tidas como evidentes: é um fenômeno fora do equilíbrio e gera calor de forma ubíqua. A primeira é muito discutida na física [1, Fang et al. 2019]; a segunda é considerada "so banal" que quase só aparece em livros-texto (p. 1).
- A explicação mais comum nos livros-texto, por exemplo nas sucessivas edições de Alberts et al. [2] (Molecular Biology of the Cell, 7ª edição, 2022), é, segundo os autores, incorreta: o metabolismo gera "ordem", que reduz a entropia; para cumprir a segunda lei, a célula exportaria calor suficiente para aumentar a entropia do ambiente (p. 1).
- O artigo atribui a Schrödinger o termo "negentropy" [3] (p. 1). Ver ressalva de contexto na seção 6.
- Estimativas numéricas da redução total de entropia pelos processos de ordenação na célula (polimerização, compartimentalização etc.) mostram que esse argumento subestima a produção de calor em cerca de duas ordens de grandeza [4, Davies, Rieper e Tuszynski 2013]. "Cells reject much more heat than is needed to compensate for their 'negentropy'." (p. 1).
- Taxas metabólicas quase universais: ficam numa faixa estreita de 1 a 100 W/kg para organismos que abrangem 20 ordens de grandeza de massa corporal [5, Makarieva et al. 2008] (p. 1).
- O fluxo de calor corresponde a 60% a 90% do balanço de energia [6–8] (p. 1); o restante vai para trabalho químico e mecânico.
- Dois aspectos a explicar: o comportamento quase universal entre todos os domínios e o aparente "desperdício" de energia como calor (p. 1).
- Só uma pequena fração dos organismos é endotérmica (regula a própria temperatura); a maioria dissipa calor sem aumentar a temperatura, e o meio ao redor funciona como banho térmico. Regular a temperatura é vital para alguns animais, mas não pode ser a explicação geral (p. 2).
- Nota de rodapé 1 (p. 2): a condutividade térmica dentro das células é parecida com a da água, k ≈ 0,6 W m⁻¹ K⁻¹ [9, 10]. Para uma esfera de diâmetro 2R que emite calor com densidade de potência q, ΔT ≃ R²q/k. Uma fonte de 1 pW na água, por exemplo uma única E. coli na fase exponencial, eleva a temperatura a 1 µm de distância em apenas cerca de ΔT = 10⁻⁷ K. Com 1 pW por célula, seria preciso um aglomerado de 10⁹ a 10¹² células (milímetros de diâmetro, no caso de E. coli) para chegar a ΔT > 1 K no centro. A densidade de potência da maioria dos organismos é 10⁻³ a 10⁻² vezes menor que a de E. coli; eles precisariam ter pelo menos alguns centímetros de diâmetro para chegar a ΔT > 1 K.
- Tese (p. 2): a causa da dissipação de calor está na pressão evolutiva para otimizar redes de reações químicas para várias funções: às vezes ser preciso (traduzir mRNA em proteínas), às vezes produzir superestruturas de propriedades bem definidas (filamentos longos de actina com distribuição estreita de comprimentos), às vezes responder depressa a estímulos externos (choque térmico). Acrescentar ciclos de fosforilação e desfosforilação às redes é um modo versátil de otimizá-las, mas dissipa necessariamente muito calor.
- Roteiro do artigo (p. 2): papel dos ciclos; fluxo de calor em dois processos conhecidos; comparação da revisão cinética em E. coli com calorimetria; saturação; explicação para a quase universalidade das taxas metabólicas.

### 2.4 Seção 2 — O papel dos ciclos de fosforilação e desfosforilação (p. 2–3)

- Exemplo de partida: para o citoesqueleto funcionar, os filamentos de actina precisam de comprimento bem definido [11]. Em equilíbrio, haveria grande dispersão de comprimentos. Para reduzi-la, as células acoplam a polimerização à desfosforilação do ATP [12] (p. 2; primeira figura).
- Dois tipos de actina "monomérica": ligada a ATP (esferas amarelas) e ligada a ADP (esferas laranja). As pontas do filamento têm estruturas diferentes (+ e −), e as taxas de entrada e saída diferem entre pontas e entre tipos de monômero (p. 2).
- Sem a desfosforilação, a distribuição de comprimentos seria uma Poisson larga. Com ela, fortemente fora do equilíbrio, no regime de "treadmilling" a distribuição vira a convolução de uma Poisson estreita com uma gaussiana estreita [12–16] (p. 2).
- Outros exemplos de ciclos (p. 2–3): na síntese de proteínas, o erro é reduzido em relação ao valor de equilíbrio pelo ciclo de revisão cinética de Hopfield [17–19], e a grandeza otimizada é a razão entre duas correntes; proteínas de choque térmico, ao se ligarem às proteínas que redobram, mostram "ultra-afinidade", com um ciclo de desfosforilação que aumenta a afinidade acima do valor de equilíbrio [20, 21]; na quimiotaxia, a sensibilidade é otimizada por um ciclo de estrutura equivalente ao de Hopfield [22].
- Lei de ação das massas (equação 2.1, p. 3): dcᵢ/dt = Σⱼ (kᵢⱼcⱼ − kⱼᵢcᵢ) = Σ Jᵢⱼ, com as correntes Jᵢⱼ ≡ kᵢⱼcⱼ − kⱼᵢcᵢ; interesse nas soluções estacionárias cᵢ = constante ≡ cᵢˢ.
- Redes como grafos ponderados: concentrações são vértices; constantes de velocidade, arestas; "ciclo" é um conjunto de arestas que liga um vértice a si mesmo (p. 3; segunda figura).
- Exemplos de funções de aptidão (p. 3): dispersão dos valores cᵢˢ (filamentos de actina); velocidade de produção de uma espécie; tempo médio que duas espécies ficam num complexo; resposta de uma concentração a uma pequena mudança numa corrente, ∂cᵢˢ/∂Jⱼₖˢ.
- Rede em árvore (p. 3): as razões estacionárias são fixadas pelo balanço detalhado (Jᵢⱼˢ = 0 para todos os pares) [23]. Para mudá-las, é preciso alterar constantes de velocidade (mutações pontuais em proteínas existentes) ou acrescentar espécies (um inibidor "novo"); ambos exigem uma inovação química específica para cada desafio, e nenhum é um "design principle" genérico. Nota 2: "novel" significa espécie ainda ausente da rede; pode ser um composto existente cooptado.
- Com ciclos, as correntes estacionárias podem ser diferentes de zero e as sensibilidades ∂ ln cᵢˢ/∂ ln Jⱼₖˢ podem ser otimizadas (p. 3).
- Ciclos "fúteis": uma espécie é desmontada e remontada sem propósito aparente; mas, se ligado à rede no nó certo, o ciclo desloca as concentrações e ajusta a resposta da rede; "the cycle is not at all futile" [24–26] (p. 3).
- Os ciclos mais versáteis envolvem a desfosforilação de metabólitos "moeda de energia" como o ATP, mantidos ("chemiostatted") em concentrações muito longe do equilíbrio [28] (p. 3). Nota 3: na termodinâmica estocástica, fixar concentrações por reservatórios chama-se "chemiostatting" [27].
- Usos do ATP nos livros-texto [2]: viabilizar reações energeticamente desfavoráveis, transportar substâncias através de membranas e realizar trabalho químico ou mecânico. Os autores propõem uma quarta tarefa, "at least equally important": otimizar as propriedades emergentes das redes, levando-as para longe do equilíbrio (p. 3).
- NTPases (enzimas que catalisam a desfosforilação de trifosfatos de nucleosídeo como o ATP) acoplam os ciclos às reações; a vantagem tem um custo: "a significant amount of heat is produced" (p. 3).

### 2.5 Seção 3.1 — Dissipação em redes quimiostatadas (p. 4–5)

- Modelo mínimo (p. 4; terceira figura): rede ligada a três reservatórios de partículas e imersa num banho térmico à temperatura T. O sistema passa pelos estados E, ET e ED, transportando moléculas do reservatório de NTP para os de NDP e P; E funciona como catalisador da reação NTP ⇌ NDP + P (equação 3.1).
- Três reações de E: A + E ⇌ ET (k⁰₂₁, k₁₂); ET ⇌ ED + P (k₃₂, k⁰₂₃); ED ⇌ E + D (k₁₃, k⁰₃₁). kᵢⱼ são coeficientes de primeira ordem; k⁰ᵢⱼ, de segunda ordem, com k₂₁ = k⁰₂₁c_NTP etc. (p. 4). Observação: a primeira reação está escrita "A + E" e a terceira "E + D" no PDF, quando o texto fala de NTP e NDP; parece notação abreviada, não interpretar.
- Condição para o ciclo ser possível em equilíbrio (equação 3.2): k⁰₂₁k₃₂k₁₃/(k₁₂k⁰₂₃k⁰₃₁) = c_NDPᵉᑫ c_Pᵉᑫ / c_NTPᵉᑫ (p. 4; nota 5).
- Fora das concentrações de equilíbrio, o sistema entra num estado estacionário fora do equilíbrio (NESS, non-equilibrium steady state). A variação de energia livre por mol de reação depende só de NTP, NDP e P: ΔG/k_BT = ln(Q/K) (equação 3.3), com Q = c_NDP c_P / c_NTP (quociente de reação) e K = constante de equilíbrio (p. 4). O artigo usa Q caligráfico para o quociente e Q para o calor.
- Produção de entropia no NESS (equação 3.4) [26, 29]; simplificada para dS_sys/dt = JˢΔG/T, em que Jˢ é a corrente líquida no ciclo (diferença entre as correntes anti-horária e horária) (p. 4). Nota 6: notação dS_sys/dt, que na literatura bioquímica, seguindo Prigogine, aparece como dᵢS/dt [30].
- Fluxo de calor do sistema para o banho (equação 3.5) [31]: dQ/dt = T dS_sys/dt = JˢΔG (p. 5). Nota 7: supõe reservatórios perfeitos (concentrações estritamente constantes); se o número de partículas flutuasse, parte da entropia iria para os reservatórios e não seria detectada num calorímetro [27, 32]; como o interesse é em ordens de grandeza, usa-se o caso idealizado.
- Valores (p. 5): conforme a moeda de energia, temperatura, pH etc., K ≃ 10⁵ a 10⁶ M [33–35]. Nas células, as fontes de energia com ATP ou GTP e o fosfato inorgânico (Pi) estão na faixa milimolar, e as formas hidrolisadas (ADP etc.) na faixa micromolar [36]. Assim, Q é da ordem de 10⁻⁵ a 10⁻⁶ M, o que corresponde a K/Q ∼ 10⁹ a 10¹², ou ΔG ≃ 21 a 28 k_BT ≃ 50 a 70 kJ/mol.
- Comparação (p. 5; apêndice A.1): para 24 reações do metabolismo central de carbono de E. coli, 15 têm 10⁰ < K/Q < 10¹, e todas menos uma têm K/Q ≲ 10⁴.
- Nota 4 (p. 4): na bioquímica real a rede faz parte de uma via maior; é tratada isoladamente só como modelo mínimo; "NTP" não é uma molécula específica, mas um marcador para ATP, GTP, outros trifosfatos de nucleosídeo ou complexos com eles.

### 2.6 Seção 3.2 — Primeiro exemplo: a esteira rolante da actina (p. 5–6)

- A cadeia de F-actina corresponde à espécie E. Monômeros de G-actina são ativados ao se ligarem a ATP; entram na ponta "farpada" (barbed) do filamento (E ⇌ ET); dentro do filamento são hidrolisados (ET ⇌ ED); saem pela ponta "afilada" (pointed) (ED ⇌ E). Como a hidrólise é fortemente irreversível, o sistema entra no NESS chamado "treadmilling" [12] (p. 5–6; quarta figura) [12, 13, 15, 16, 37].
- Fluxos estacionários da ordem de 10 subunidades por segundo adicionadas e removidas por filamento [13, 14, 38] (p. 6).
- Calor por filamento (p. 6): (dQ/dt)_filamento ≃ 10 s⁻¹ × 60 kJ/mol ÷ 6 × 10²³ mol⁻¹ ≃ 10⁻¹⁸ W.
- Concentração de actina filamentosa varia muito no espaço e no tempo; é particularmente alta, cerca de 1 mM, nos lamelipódios de fibroblastos em migração [11, 39]. Supondo filamentos de cerca de 10² subunidades [40], o calor esperado é (dQ/dt)_lamelipódios ≃ 5 W/kg (equação 3.6), dentro da faixa de taxas metabólicas medidas em diversos organismos [5, 41] (p. 6).
- Teste proposto (p. 6): medidas calorimétricas de fragmentos que se soltam de queratócitos de peixe, "essentially pieces of 'pure cytoskeleton'" em movimento semelhante ao de lamelipódios [42]. (O PDF grafa "karatocytes" e "lamellopodia-like"; são erros de digitação.)

### 2.7 Seção 3.3 — Segundo exemplo: revisão cinética (p. 6–7)

- O ciclo de revisão cinética regula o erro na tradução de mRNA em proteínas "in all organisms" [17, 18] (p. 6; quinta figura).
- Em E. coli: a espécie E é o ribossomo; NTP é o complexo do fator de elongação (EF) formado por aminoacil-tRNA e GTP (p. 6).
- Número de ribossomos [43] (p. 6): fase estacionária (sem crescimento), 5.000 a 10.000 por célula (cerca de 10⁻²⁰ mol); fase de crescimento exponencial, até 55.000 (cerca de 10⁻¹⁹ mol).
- O passo ET ⇌ ED inclui a ativação do GTP e a hidrólise; constantes medidas para a combinação desses processos variam entre k₃₂ ≃ 25 s⁻¹ [44] e 54 s⁻¹ [45] (p. 6).
- Não há valor medido de k₁₃; seguindo Zuckerman [46, 47], usam o valor medido de k₁₂ como estimativa: k₁₃ ≃ k₁₂ ≃ 100 s⁻¹ [45] (p. 6).
- Resultado: kˢ ≃ 20 a 35 s⁻¹ (p. 6).
- Calor por bactéria (equação 3.7, p. 6): (dQ/dt)_revisão ≃ 0,2 pW na fase exponencial e 0,02 pW na fase estacionária.
- Massa de uma E. coli: cerca de 1 pg [48]; logo, cerca de 200 W/kg na fase exponencial e 20 W/kg na estacionária, "which again lies in the range of measured values given in [5] and [41]" (p. 6). Ver inconsistência na seção 4.
- Calorimetria direta (p. 6): na fase exponencial, E. coli em diversos caldos nutritivos dissipa ≃ 1 a 4 pW por célula [49]; a revisão cinética é "apparently responsible for a significant fraction of this dissipation".
- Plausibilidade (p. 7): a síntese de proteínas, da qual a revisão cinética é parte-chave, consumiria até dois terços do orçamento de energia de uma E. coli em crescimento ativo [50].
- Origem do restante (p. 7): os ≳1 pW restantes; calor de manter o reservatório de ATP ("chemiostatting"), estimado com dois modelos metabólicos de E. coli bem curados, usados em análise de balanço de fluxos (FBA, flux balance analysis) [51, 52] (apêndice A.4).
- Condições: E. coli de crescimento rápido (tempo de duplicação de 40 a 50 min), meio mínimo com glicose, aeróbio (p. 7).
- Resultados: demanda total de manutenção de ATP de 60 a 80 mmol por grama de peso seco (gDW) de biomassa, dos quais 6% a 10% são de manutenção não associada ao crescimento (NGAM). Supondo que todo esse ATP seja hidrolisado em ciclos "fúteis", o calor é de 0,3 a 0,4 pW por bactéria. O componente NGAM, de 0,02 a 0,04 pW por bactéria, pode ser lido como o calor de manter os reservatórios de ATP na fase estacionária (p. 7).
- Nota 8 (p. 7): estimativas "admittedly rather crude": usam a demanda de manutenção de ATP como substituta de outras moedas (como GTP) e ignoram o metabolismo de transbordamento (overflow) e outros "sumidouros" de ATP.
- Conclusão da seção (p. 7): o calor dissipado pelo NESS do ciclo de revisão e pelo reabastecimento dos reservatórios dá contribuição "significant or even dominant" para a produção total de calor nas fases exponencial e estacionária.

### 2.8 Seção 3.4 — A corrente estacionária e a saturação (p. 7–8)

- Pergunta: por que a natureza mantém os trifosfatos tão longe do equilíbrio, isto é, −ΔG tão alto (p. 7).
- Corrente estacionária: Jˢ = kˢc_E^tot, com c_E^tot = c_Eˢ + c_ETˢ + c_EDˢ; kˢ = (k₂₁k₃₂k₁₃ − k₁₂k₂₃k₃₁)/d (equação 3.8), com d igual à soma de nove produtos de pares de constantes (p. 7).
- Se o fluxo for predominantemente anti-horário (k₂₁k₃₂k₁₃ ≫ k₁₂k₂₃k₃₁), a refosforilação for desprezível (k⁰₂₃c_P ≪ k⁰₂₁c_NTP) e a religação do complexo hidrolisado for pequena (k⁰₃₁c_NDP ≪ k⁰₂₁c_NTP), a corrente tende a J_limˢ = k₃₂k₁₃ c_E^tot/(k₃₂ + k₁₃ + k⁰₂₃c_P) (equação 3.9): satura num valor independente de c_NTP e c_NDP (p. 7).
- Consequência: levar os reservatórios ainda mais longe do equilíbrio não mudaria mais nenhuma função de aptidão. O efeito de saturação já foi observado no erro de tradução da revisão cinética, que não cai abaixo de certo limite por ciclo [24, 53], e na ultrassensibilidade [22]. Em geral, há um quociente de reação a partir do qual "nothing is gained anymore by converting even more chemical energy into heat" (p. 7).
- Modelo numérico (p. 7; apêndice A.3): versão quimiostatada de um modelo de revisão já descrito [46, 54], com um ciclo para a ligação do aminoácido correto à cadeia polipeptídica e um ciclo protótipo para a ligação errada, em que as taxas de saída do complexo EF são aumentadas.
- Resultados (p. 7; sexta figura): fluxo somado dos dois ciclos e taxa de erro (razão entre a ligação do aminoácido errado e a do correto) em função de K/Q para GTP ⇌ GDP + Pi. A faixa sombreada indica os valores de K/Q observados nos seres vivos. A queda da taxa de erro (linha azul) aparece para K/Q ≳ 10⁷. O fluxo somado (linha vermelha), dominado pelos aminoácidos corretos, satura antes do efeito de revisão, por causa da saturação mais tardia do ciclo "errado". "Optimal proofreading requires K/Q ≳ 10¹⁰." A região sombreada começa "at around this value". O modelo explica a exigência fisiológica de ΔG tão alto para o GTP, com a grande produção de calor que acompanha seu consumo contínuo.
- Leitura do gráfico (redação, aproximada): a taxa de erro parte de cerca de 10⁻² com K/Q baixo e se estabiliza pouco acima de 10⁻⁴; o fluxo somado satura em cerca de 3,7 unidades de 10 µM/s; o GTP sobe de quase zero a 1 mM e o GDP cai de 1 mM a quase zero entre 10⁷ e 10¹⁰; a faixa cinza começa perto de 10⁹ e vai até 10¹².
- Legenda da sexta figura (p. 8): a taxa de erro satura em K/Q ≃ 10¹⁰; no cálculo, varia-se a razão GTP:GDP mantendo c_GTP + c_GDP e c_Pi em 1 mM; complexos EF a 0,1 mM para os tipos "C" (correto) e "D" (errado); 5.000 ribossomos num volume celular de 2 µm³ (≃ 4,2 µM); taxas de saída aumentadas por um fator f = 100 para o tipo errado; para o fluxo total saturado, Jˢ/[R]_tot = kˢ ≃ 10 s⁻¹, "similar to the range quoted in the main text above equation (3.7)".
- Quase universalidade das taxas metabólicas (p. 7–8): como o Pi estaria "usually in the micromolar range", o termo k⁰₂₃c_P em J_limˢ é desprezível, e kˢ_lim ≃ k₃₂k₁₃/(k₃₂ + k₁₃) (equação 3.10), descrito como "the harmonic mean" da constante de desfosforilação e da constante de saída do complexo hidrolisado. Essas constantes variam entre NTPases, "but not by many orders of magnitude"; logo, o calor (equação 3.5) fica numa faixa limitada. Ver ressalvas na seção 4.

### 2.9 Seção 4 — Resumo e conclusão (p. 8)

- Três hipóteses: (1) acoplar ciclos quimiostatados de fosforilação e desfosforilação a redes de reações é um mecanismo versátil para otimizar funções de aptidão; (2) boa parte ("much") do calor produzido pelos organismos é subproduto necessário desse mecanismo; (3) as taxas metabólicas são quase universais entre todos os domínios porque o mecanismo opera na saturação.
- Analisaram a dissipação da revisão cinética em E. coli e argumentam que ela é parte significativa do calor medido por calorimetria; mostraram que o efeito satura "and that Nature operates at saturation" (na conclusão a formulação é mais forte que no resumo, que diz "appears to operate near saturation").
- Citam a palestra Nobel de Hopfield [55]: "'Free energy' is the key. High-energy molecules like glucose or adenosine triphosphate are expensive for a cell to make, and a biochemical process using unexpectedly large numbers of high-energy molecules in a simple process must be paying that cost for a purpose." (O artigo diz "In his 2025 Nobel Prize lecture"; a referência é Rev. Mod. Phys. 97, 030501, 2025. Ver seção 6.)
- Argumento final: a maior parte da energia das moedas metabólicas não vira trabalho químico, mas calor; parece desperdício, mas dá aos organismos uma ferramenta flexível de otimização; ter levado o mecanismo à saturação significa que os organismos não fazem um meio-termo entre economia de recursos e melhora moderada das redes, mas absorvem toda a energia necessária para operar o mecanismo de forma ótima, mesmo que a maior parte seja "desperdiçada" como calor; do ponto de vista evolutivo, adaptar-se com flexibilidade seria mais vantajoso que economizar energia. "If so, life is hot, because it is versatile and adaptive."

### 2.10 Apêndice A (p. 9–11)

- A.1 (p. 9; Tabela 1, p. 10): K/Q de 24 reações do núcleo do metabolismo central de carbono de E. coli (glicólise, via das pentoses fosfato, ciclo do ácido cítrico, mais uma reação anaplerótica e a oxidação do piruvato), calculados a partir dos dados de energia livre de Gibbs da tabela suplementar 4 de Park et al. 2016 [56], com as siglas desses autores; os intervalos refletem as barras de erro originais. Do menor ao maior: RPI 1,0016 [1,0012; 1,130]; FUM 1,0039 [1,0039; 1,0078]; RPE 1,0315 [1,0235; 1,0355]; TKT1 1,168 [1,163; 1,177]; MDH 1,223 [1,191; 1,277]; TPI 1,358 [1,332; 1,385]; GAPD 1,668 [1,000; 2,773]; PGK 1,734 [1,000; 2,773]; PGI 1,860 [1,681; 2,249]; TKT2 1,867 [1,748; 2,002]; FBA 2,155 [2,089; 2,240]; ACONTa 2,275 [1,115; 10,24]; ENO 2,905 [1,000; 8,471]; PGM 3,419 [1,000; 8,471]; TALA 8,212 [7,541; 9,893]; ICDHyr 10,01 [1,000; 398,4]; PYK 15,63 [7,198; 34,62]; ME1 43,69 [22,77; 130,4]; AKGDH 96,36 [7,779; 1,379 × 10⁴]; GND 346,5 [30,46; 8,526 × 10³]; SUCOAS 4,177 × 10³ [55,78; 1,676 × 10⁵]; PFK 1,450 × 10⁴ [7,679 × 10³; 2,666 × 10⁴]; PDH 5,276 × 10⁴ [2,371 × 10³; 4,172 × 10⁶]; CS 1,470 × 10⁶ [1,700 × 10⁴; 5,168 × 10⁷]. Os autores admitem incertezas grandes em alguns valores; a tabela serve para mostrar que K/Q ∼ 10⁹ a 10¹² para a hidrólise de ATP é "very large". Conferência da redação: são de fato 15 reações abaixo de 10 (de RPI a TALA); a maior de todas, CS (citrato sintase), fica em 1,47 × 10⁶.
- A.2 (p. 9): solução estacionária do modelo de três estados pelo método de Schnakenberg [29]: equações A1 a A3 para c₁ˢ/c_totˢ, c₂ˢ/c_totˢ e c₃ˢ/c_totˢ; Jˢ = (c_totˢ/d)(k₂₁k₃₂k₁₃ − k₁₂k₂₃k₃₁). O PDF escreve "c_totˢ := c₁ˢ + c₃ˢ + c₃ˢ" (erro de digitação: deveria ser c₁ˢ + c₂ˢ + c₃ˢ).
- A.3 (p. 9–10): modelo de revisão cinética, próximo ao de Zuckerman [46, 47]. Reações: formação do complexo EF, C + GTP ⇌ C.GTP; ligação ao ribossomo, R + C.GTP ⇌ R.C.GTP; hidrólise, R.C.GTP ⇌ R.C.GDP + Pi; saída, R.C.GDP ⇌ R + C.GDP; dissociação, C.GDP ⇌ C + GDP. Todas reversíveis, algumas fortemente impulsionadas para a frente. Constantes: g′_t = k_on ≡ 10⁸ M⁻¹ s⁻¹; g_t = k_off ≡ 100 s⁻¹; k′ = k_on; k = k_off; m′ = 0,1 k_off; l = k_off; l′ = 0,01 k_on; g_d = 10 k_off; g′_d = k_on. Restrição de ciclo: m′/m = K_GTP (l′/l)(k/k′)(g_t/g′_t)(g′_d/g_d), com K_GTP = 5 × 10⁵ M, o que dá m = 0,02 M⁻¹ s⁻¹ (conferido pela redação: o produto dá m′/m = 500 M e m′ = 10 s⁻¹). A restrição garante fluxo nulo quando GTP, GDP e Pi estão no equilíbrio. A elongação do polipeptídeo não é representada explicitamente (taxa muito pequena); é suposta proporcional à concentração estacionária de [R.C.GDP]. Omite a hidrólise direta de GTP e de C.GTP. Um conjunto paralelo de reações com "D" (aminoácido errado) tem as constantes de saída k e l multiplicadas por f = 100. Taxa de erro de tradução = [R.D.GDP]/[R.C.GDP]. Quimiostato: [GTP] = [G][Pi]/([Pi] + Q_GTP) e [GDP] = [G]Q_GTP/([Pi] + Q_GTP), com Q_GTP = [GDP][Pi]/[GTP] e [G] = [GTP] + [GDP] constante. C e D totais de 0,1 mM cada; 5.000 ribossomos em 2 µm³; [G] = [Pi] = 1 mM; Q_GTP variado entre 5 × 10⁻⁷ M e o limite de equilíbrio K_GTP = 5 × 10⁵ M. "Different choices here all result in similar phenomenology." Cálculos com a interface BASICO [57] para a plataforma de simulação COPASI [58].
- A.4 (p. 10–11): análise de balanço de fluxos com duas reconstruções metabólicas em escala genômica de E. coli, iJO1366 [59] e iML1515 [60], baixadas do banco BiGG Models [61] e usadas como estão; cálculos com a plataforma COBRApy [62]. Meio padrão: glicose como única fonte de carbono e energia; amônio, Pi e sulfato para N, P e S; nutrientes traço. Aeróbio, com captação de glicose limitada a 10 mmol gDW⁻¹ h⁻¹; otimiza-se o fluxo para biomassa. Taxas de crescimento de 0,98 e 0,88 h⁻¹ (iJO1366 primeiro, aqui e no texto principal). Combina-se a manutenção de ATP associada ao crescimento (GAM) com a não associada (NGAM, reação ATP + H₂O → ADP + H⁺ + Pi). Para o calor, supõem entalpia de reação ΔH ≃ −30,5 kJ/mol para a hidrólise do ATP, massa seca de uma E. coli ≃ 0,43 pg, e dividem pelo tempo de duplicação.

### 2.11 Comunicado da Universidade de Freiburg, via Astrobiology.com (post truncado)

- Todos os seres vivos (humanos, animais, plantas, bactérias) usam "a surprisingly large portion of their food to generate heat".
- Do ponto de vista biofísico, parece ineficiente: calor é energia "desperdiçada" que não volta; ao contrário dos humanos, a maioria dos organismos não regula a temperatura corporal e não usa o calor para fim fisiológico.
- O comunicado diz que Schilling "can now demonstrate that the majority of the heat produced can be attributed to an omnipresent and versatile chemical mechanism". Atenção: "majority" é mais forte que o artigo (ver seção 4).
- Apresenta os três como "Prof. Dr." Tanja Schilling (Universidade de Freiburg), Wilson Poon (Universidade de Edimburgo) e Patrick Warren (Hartree Centre Daresbury). Cargos e títulos não constam do PDF.
- Métodos: termodinâmica estocástica e teoria de redes de reações químicas, "methods from theoretical physics and physical chemistry".
- Repete o cálculo em E. coli e a saturação.
- Imagem de destaque do post (não usar): composição com uma micrografia de bactérias (com barra de escala de 1 µm) e a foto de um elefante, ambos com manchas vermelhas de calor; legenda no post: "Whether bacteria, plants or animals: all living organisms give off the same amount of heat per kilogram of body mass. Image: Tanja Schilling". Não é figura do artigo; origem das fotos de base não confirmada. A afirmação da legenda ("the same amount of heat per kilogram") simplifica demais o que o artigo diz (faixa de 1 a 100 W/kg).

---

## 3. Citações possíveis

Do artigo (traduzir com fidelidade; atribuir aos autores, "no artigo"):

1. "Cells reject much more heat than is needed to compensate for their 'negentropy'." (p. 1)
2. "Why, then, does life ubiquitously produce heat?" (p. 1)
3. "By contrast, that life dissipates heat is considered so banal that it seldom draws comments except in textbooks." (p. 1)
4. "Regulation of the body temperature is vital for some animals, but it cannot be the general explanation of heat dissipation in all life forms." (p. 2)
5. "As has been previously pointed out, the cycle is not at all futile if it is placed at the right node to tune the network's response to variations in currents or concentrations." (p. 3)
6. "We argue that ATP has a fourth and at least equally important task: to optimize the emergent properties of chemical reaction networks by driving them strongly out of equilibrium." (p. 3)
7. "However, this advantage comes at a cost that is manifested as a ubiquitous characteristic of life: a significant amount of heat is produced." (p. 3)
8. "Optimal proofreading requires K/Q ≳ 10¹⁰." (p. 7)
9. "There is a reaction quotient, beyond which nothing is gained anymore by converting even more chemical energy into heat." (p. 7; trecho da frase que começa com "Generally, when using a cycle of the type shown in figure 3, in order to optimize a fitness function,")
10. "This might seem wasteful at first glance, but it provides living organisms with a flexible tool to optimize their fitness." (p. 8)
11. "Rather, they take up all the energy needed to run the mechanism optimally, even if most of the energy is 'wasted' as heat." (p. 8)
12. "If so, life is hot, because it is versatile and adaptive." (p. 8)
13. "These estimates are admittedly rather crude." (p. 7, nota 8)
14. "We have not generated any new data, but analysed existing data." (p. 9)
15. Hopfield, citado no artigo (p. 8): "'Free energy' is the key. High-energy molecules like glucose or adenosine triphosphate are expensive for a cell to make, and a biochemical process using unexpectedly large numbers of high-energy molecules in a simple process must be paying that cost for a purpose." Atribuir a Hopfield, "na palestra do Nobel", citada pelo artigo.

Do comunicado (atribuir a Schilling, "no comunicado da Universidade de Freiburg"; são as únicas falas disponíveis):

16. "With this study, we answer a fundamental question concerning the energy balance of all life."
17. "Hence, life produces heat because it is adaptable, precise, and flexible."
18. "We were surprised to find that the mechanism is absolutely universal."
19. "It occurs not only in plants, animals, and bacteria but even in archaea, very old unicellular organisms."

---

## 4. Ressalvas, limitações e inconsistências

Declaradas pela própria fonte:

- É um trabalho teórico e numérico; não gera dados novos; usa dados já publicados (p. 9).
- O modelo de três estados é mínimo, tratado isoladamente de vias metabólicas maiores, só para estimar ordens de grandeza (p. 4, nota 4).
- Supõe reservatórios perfeitos (concentrações constantes); com flutuações, parte da entropia iria para os reservatórios e escaparia ao calorímetro (p. 5, nota 7).
- Não há valor medido de k₁₃; usa-se k₁₂ como estimativa, seguindo Zuckerman (p. 6).
- As estimativas de manutenção de ATP são "admittedly rather crude": a demanda de ATP serve de substituta para outras moedas como o GTP e ignoram-se o metabolismo de transbordamento e outros sumidouros (p. 7, nota 8).
- Alguns valores de K/Q da tabela têm incertezas grandes (p. 9).
- O modelo de revisão cinética omite a elongação explícita e a hidrólise direta de GTP; os próprios autores dizem que outras escolhas de parâmetros dão fenomenologia parecida (p. 10).
- O argumento da quase universalidade das taxas metabólicas é apresentado como hipótese ("We have presented three hypotheses", p. 8) e como "it stands to reason" (p. 8), não como demonstração.
- O teste experimental para a actina é só uma sugestão ("could perhaps come from calorimetric measurements", p. 6).

Inconsistências internas e pontos de atenção (registrados, não resolvidos):

- Concentração do fosfato: na seção 3.1 (p. 5) o Pi está "in the millimolar range"; na seção 3.4 (p. 7–8), "the concentration of Pi is usually in the micromolar range", o que justifica desprezar o termo k⁰₂₃c_P. No modelo numérico, [Pi] = 1 mM (p. 8 e p. 10). A matéria não deve afirmar uma faixa única para o fosfato apoiada no artigo.
- Faixa de K/Q: K ≃ 10⁵ a 10⁶ M e Q de 10⁻⁵ a 10⁻⁶ M dariam K/Q de 10¹⁰ a 10¹²; o texto diz 10⁹ a 10¹² (p. 5), e a faixa de ΔG (21 a 28 k_BT) corresponde a 10⁹ a 10¹² (ln 10⁹ ≈ 20,7; ln 10¹² ≈ 27,6). Diferença de uma ordem de grandeza no limite inferior. Usar "da ordem de 10⁹ a 10¹²", como o artigo.
- Início da faixa sombreada: o texto diz que a região sombreada começa "at around" K/Q ≃ 10¹⁰ (p. 7); no gráfico, ela começa perto de 10⁹, coerente com a faixa 10⁹ a 10¹² da seção 3.1. É concordância de ordem de grandeza.
- kˢ: o texto dá kˢ ≃ 20 a 35 s⁻¹ (p. 6); a legenda da sexta figura dá kˢ ≃ 10 s⁻¹ no modelo e diz que é "similar to the range quoted in the main text". Mesma ordem de grandeza, valores diferentes.
- "Harmonic mean" (p. 8): k₃₂k₁₃/(k₃₂ + k₁₃) é metade da média harmônica (que seria 2k₃₂k₁₃/(k₃₂ + k₁₃)). Na matéria, evitar "média harmônica"; dizer que a taxa fica limitada pelos dois passos, dominada pelo mais lento.
- Faixa de 1 a 100 W/kg (p. 1) versus 200 W/kg da revisão cinética em E. coli na fase exponencial, que o artigo diz estar "again" na faixa medida em [5] e [41] (p. 6). Além disso, a calorimetria dá 1 a 4 pW por célula para E. coli em crescimento; dividindo pela massa de cerca de 1 pg dada no próprio artigo, isso equivale a cerca de 1.000 a 4.000 W/kg (cálculo da redação, não está na fonte), muito acima de 100 W/kg. A nota 1 do artigo (p. 2) reconhece que a densidade de potência da maioria dos organismos é 10⁻³ a 10⁻² vezes menor que a de E. coli. A matéria não deve dizer que E. coli em crescimento cabe na faixa de 1 a 100 W/kg.
- Fração do calor de E. coli: o artigo diz "significant fraction" (resumo, p. 1 e p. 6) e "significant or even dominant contribution" quando soma a revisão cinética ao reabastecimento dos reservatórios (p. 7). A revisão cinética sozinha dá 0,2 pW de 1 a 4 pW, isto é, de 5% a 20% (cálculo da redação); somando os 0,3 a 0,4 pW do reabastecimento de ATP, de 0,5 a 0,6 pW, isto é, de cerca de 12% a 60% (cálculo da redação, sem tratar sobreposições entre as duas estimativas). O comunicado afirma que "the majority of the heat produced" se deve ao mecanismo; isso é mais forte que o artigo e deve ficar atribuído ao comunicado, ou ser evitado.
- Saturação: o resumo diz "appears to operate near saturation" (p. 1); a conclusão diz "Nature operates at saturation" (p. 8). Preferir a forma prudente.
- Universalidade e arqueias: o PDF diz que a revisão cinética regula o erro de tradução "in all organisms" (p. 6) e que as taxas metabólicas são quase universais "from all domains" (p. 1), mas não analisa arqueias nem plantas especificamente. A frase "absolutely universal", com a menção às arqueias, é de Schilling no comunicado; não transformar em demonstração experimental em todos os seres vivos.
- Duas grandezas diferentes para a energia do ATP: o cálculo do NESS usa ΔG ≃ 50 a 70 kJ/mol (energia livre nas condições celulares, p. 5–6); a estimativa por FBA usa a entalpia ΔH ≃ −30,5 kJ/mol (p. 11). Não misturar na matéria.
- Massas de E. coli: cerca de 1 pg (massa total, p. 6) e cerca de 0,43 pg (massa seca, p. 11). Não são contraditórias, mas não confundir.
- Volume celular: o modelo numérico supõe 2 µm³ (p. 8 e p. 10).
- Sinal de ΔG: pela equação 3.3, ΔG = k_BT ln(Q/K) é negativo quando Q ≪ K; o artigo dá os valores em módulo (21 a 28 k_BT; 50 a 70 kJ/mol) e fala em "−ΔG at such a high value" (p. 7). Na matéria, falar em "energia liberada por mol" em valor positivo.
- Notação: no PDF, a primeira e a terceira reações do modelo aparecem como "A + E ⇌ ET" e "ED ⇌ E + D" (p. 4), enquanto o texto fala em NTP e NDP; erro de digitação ou notação abreviada.
- Erros de digitação no PDF: "karatocytes" (queratócitos) e "lamellopodia-like" (p. 6); "c₁ˢ + c₃ˢ + c₃ˢ" (p. 9); "barbed end (+)i" na primeira figura (um caractere "i" sobrando no rótulo da imagem original, também no arquivo da editora).
- Nome do segundo autor: "Patrick Warren" no artigo publicado; "Patrick B. Warren" no arXiv. Usar a forma do artigo publicado.
- Ligação com a astrobiologia: o PDF não fala de astrobiologia, exoplanetas nem bioassinaturas. A etiqueta "biosignature" é do post do Astrobiology.com. Qualquer ligação desse tipo só pode entrar como contexto externo curto e sem atribuir ao artigo.

---

## 5. Mapa de contexto

Antecedentes que o artigo cita (autor e ano conforme as referências):

- Física fora do equilíbrio na biologia: Fang, Kruse, Lu e Wang (2019), Rev. Mod. Phys. [1].
- Livro-texto com a explicação "incorreta": Alberts et al. (2022), Molecular Biology of the Cell, 7ª ed. [2].
- Schrödinger e Penrose (2012), What is life? (edição da Cambridge University Press) [3].
- Davies, Rieper e Tuszynski (2013), Biosystems: redução de entropia por auto-organização na célula; base para o déficit de cerca de duas ordens de grandeza [4].
- Makarieva, Gorshkov, Li, Chown, Reich e Gavrilov (2008), PNAS: taxas metabólicas médias por massa "strikingly similar across life's major domains" [5]; Makarieva, Gorshkov e Li (2005), Proc. R. Soc. B: "do bacteria breathe at the same rate as whales?" [41].
- Fração do calor no balanço de energia: Ballesteros et al. (2018), Sci. Rep. [6]; Lamprecht (2003), Thermochim. Acta [7]; Zotin (1990) [8].
- Condutividade térmica de células: Kyoo Park et al. (2013) [9]; Inomata e Suzuki (2026) [10].
- Actina e treadmilling: Pollard, Blanchoin e Mullins (2000) [11]; Erlenkämper e Kruse (2013) [12]; Li, Kierfeld e Lipowsky (2009) [13]; Carlier e Pantaloni (1997) [14]; Neuhaus et al. (1983) [15]; Hadjivasiliou e Kruse (2023) [16]; Pantaloni, Le Clainche e Carlier (2001) [37]; Carlier (1998) [38]; Abraham et al. (1999) [39]; Schaub, Meister e Verkhovsky (2007) [40]; Mogilner, Barnhart e Keren (2020), queratócitos [42].
- Revisão cinética: Hopfield (1974), PNAS [17]; Ninio (1975), Biochimie [18]; Boeger (2022), revisão [19]; Murugan, Huse e Leibler (2012), velocidade, dissipação e erro [53]; Banerjee, Kolomeisky e Igoshin (2017) [54]; Zuckerman (2014) e o livro on-line "Physical lens on the cell" (acesso em 29 de novembro de 2025) [46, 47].
- Ultra-afinidade de chaperonas Hsp70: Nguyen, Hartich, Seifert e De Los Rios (2017) [20]; De Los Rios e Barducci (2014) [21].
- Sensoriamento fora do equilíbrio e analogia com a revisão cinética: Hartich, Barato e Seifert (2015) [22].
- Cinética de ação das massas: Horn e Jackson (1972) [23].
- Ciclos "fúteis" e hipótese da energia de fosforilação: Qian e Beard (2006) [24]; Qian (2007) [25]; Beard e Qian (2008) [26].
- Termodinâmica estocástica: Seifert (2011) [27]; Rao e Esposito (2018) [32]; Schnakenberg (1976) [29].
- Moedas de energia na origem dos genes: Mrnjavac e Martin (2025), "GTP before ATP" [28].
- Termodinâmica clássica: Kondepudi e Prigogine (2014) [30]; Callen (1985) [31]; Rosing e Slater (1972) [33]; Kötting e Gerwert (2004) [34]; Alberty (2003) [35].
- Números celulares: Milo et al. (2010), BioNumbers [36].
- Ribossomos de E. coli: Dai et al. (2016) [43]; tradução e seleção de tRNA: Zaher e Green (2010) [44]; Rodnina et al. (2005) [45].
- Massa de E. coli: Kubitschek e Friske (1986) [48]. Calorimetria de E. coli em microrreator: Higuera-Guisset et al. (2005) [49]. Energia da síntese proteica: Neijssel, de Mattos e Tempest (1996) [50].
- FBA: Orth, Thiele e Palsson (2010) [51]; Palsson (2015) [52]; iJO1366, Orth et al. (2011) [59]; iML1515, Monk et al. (2017) [60]; BiGG, King et al. (2016) [61]; COBRApy, Ebrahim et al. (2013) [62]. Energias livres do metabolismo de E. coli: Park et al. (2016) [56]. Simulação: BASICO, Bergmann (2023) [57]; COPASI, Hoops et al. (2006) [58].
- Palestra Nobel de Hopfield: Hopfield (2025), Rev. Mod. Phys. 97, 030501, "Physics is a point of view" [55].

Implicações e próximos passos apontados pela fonte:

- A ATP teria uma "quarta tarefa", tão importante quanto as clássicas: tirar as redes do equilíbrio para otimizar propriedades emergentes (p. 3).
- A seleção natural teria "ajustado" K/Q da hidrólise de ATP e GTP para valores muito altos (p. 5) e operaria perto da saturação (p. 7–8).
- Do ponto de vista evolutivo, flexibilidade valeria mais que economia de energia (p. 8).
- Teste sugerido: calorimetria de fragmentos de queratócitos de peixe (p. 6).
- As estimativas por FBA poderiam ser refinadas para incluir outras moedas e sumidouros de ATP, o que fica além do escopo (p. 7, nota 8).
- O trabalho nasceu no programa de 2023 do Isaac Newton Institute e foi feito em grande parte durante a sabática de Schilling em Edimburgo (p. 9).

---

## 6. Lacunas para o leitor leigo

- Segunda lei da termodinâmica e entropia. CONTEXTO: em qualquer processo espontâneo, a entropia total do sistema e do ambiente não diminui. Um ser vivo pode manter ordem interna desde que exporte entropia para fora, por exemplo como calor. FONTE: o artigo diz que esse argumento, sozinho, explica cerca de cem vezes menos calor do que as células de fato liberam (p. 1).
- Negentropia. CONTEXTO: Erwin Schrödinger, no livro What Is Life? (1944), baseado em palestras em Dublin em 1943, disse que os organismos se alimentam de "entropia negativa". A forma contraída "negentropia" costuma ser atribuída ao físico Léon Brillouin (1953). FONTE: o artigo diz que Schrödinger "coined the term 'negentropy'" (p. 1). Na matéria, é mais seguro escrever que Schrödinger falou em "entropia negativa".
- Equilíbrio versus estado estacionário fora do equilíbrio (NESS). CONTEXTO: no equilíbrio químico, cada reação ocorre nos dois sentidos com a mesma velocidade e não há fluxo líquido. Num estado estacionário fora do equilíbrio, as concentrações também ficam constantes, mas há um fluxo contínuo de matéria e energia atravessando o sistema, como água num rio de nível estável. FONTE: os ciclos só têm corrente líquida diferente de zero fora do equilíbrio (p. 3–4).
- Rede de reações químicas e grafo. FONTE: as substâncias são os vértices e as velocidades de reação, as arestas; uma rede "em árvore" não tem caminhos que voltem ao ponto de partida, e nela as concentrações finais ficam presas ao equilíbrio (p. 3). Um ciclo permite correntes permanentes e, com elas, ajustar a resposta da rede.
- Termodinâmica estocástica. CONTEXTO: ramo da física estatística que estende conceitos como trabalho, calor e entropia a sistemas pequenos, como moléculas e máquinas moleculares, em que as flutuações térmicas são importantes e o sistema pode estar fora do equilíbrio; consolidou-se a partir dos anos 1990 e 2000 (Udo Seifert, autor de uma referência do artigo, é um dos nomes centrais). FONTE: está entre as palavras-chave e é o arcabouço do cálculo de entropia e calor (p. 1, p. 3–5).
- Energia livre de Gibbs (ΔG), k_BT, K e Q. CONTEXTO: ΔG mede quanta energia uma reação pode liberar para realizar trabalho; k_BT é a energia térmica típica de uma molécula, e à temperatura do corpo corresponde a cerca de 2,5 kJ por mol. A constante de equilíbrio K diz as proporções de reagentes e produtos no equilíbrio; o quociente Q diz as proporções do momento. FONTE: ΔG/k_BT = ln(Q/K) (p. 4); nas células, K/Q ∼ 10⁹ a 10¹², isto é, ΔG ≃ 21 a 28 k_BT ≃ 50 a 70 kJ/mol (p. 5).
- ATP e GTP como moedas de energia. CONTEXTO: o ATP (trifosfato de adenosina) e o GTP (trifosfato de guanosina) carregam três grupos fosfato; quando perdem um (hidrólise), viram ADP ou GDP e liberam fosfato inorgânico e energia. A célula refaz ATP continuamente, sobretudo pela respiração ou fermentação; o valor padrão de energia livre da hidrólise do ATP é de cerca de −30,5 kJ/mol, e nas condições celulares a energia liberada é maior. FONTE: nas células, ATP e GTP ficam na faixa milimolar e ADP na micromolar, muito longe do equilíbrio (p. 5).
- Fosforilação e desfosforilação; NTPases. CONTEXTO: fosforilar é acrescentar um grupo fosfato a uma molécula; desfosforilar é retirá-lo. FONTE: NTPases são enzimas que catalisam a desfosforilação de trifosfatos de nucleosídeo como o ATP (p. 3).
- Quimiostatação (chemiostatting). FONTE: fixar concentrações por meio de reservatórios, no jargão da termodinâmica estocástica (p. 3, nota 3). CONTEXTO: na célula, o "reservatório" de ATP é mantido pelo metabolismo, que regenera ATP o tempo todo; não confundir com o quimiostato, aparelho de cultura contínua de micróbios.
- Revisão cinética (kinetic proofreading). CONTEXTO: mecanismo proposto independentemente por John Hopfield (1974) e Jacques Ninio (1975). Quando o ribossomo precisa escolher o aminoácido certo entre outros parecidos, a diferença de afinidade sozinha não basta; a célula insere um passo irreversível que gasta energia (a quebra de GTP) e dá ao candidato errado uma segunda oportunidade de se soltar antes de ser incorporado. A precisão aumenta à custa de energia. FONTE: em E. coli, o ribossomo é a "máquina" E, e o complexo do fator de elongação com aminoacil-tRNA e GTP é o "combustível" (p. 6); no modelo, o erro cai de cerca de 10⁻² para pouco acima de 10⁻⁴ (leitura do gráfico, p. 8).
- Ribossomo, tRNA, fator de elongação. CONTEXTO: o ribossomo lê o RNA mensageiro e encadeia aminoácidos para formar proteínas; cada aminoácido chega preso a um RNA transportador (tRNA), e nas bactérias esse conjunto é levado ao ribossomo pelo fator de elongação EF-Tu ligado a GTP. FONTE: número de ribossomos por célula de E. coli e constantes do passo de GTP (p. 6).
- Actina, treadmilling e lamelipódios. CONTEXTO: a actina é uma das proteínas mais abundantes das células eucarióticas e forma filamentos do citoesqueleto; nas bordas de células que se deslocam, forma uma lâmina achatada chamada lamelipódio. No treadmilling, subunidades entram por uma ponta e saem pela outra, e o filamento se mantém enquanto o material circula, como uma esteira rolante. FONTE: cerca de 10 subunidades por segundo por filamento; 10⁻¹⁸ W por filamento; ≃ 5 W/kg nos lamelipódios (p. 6).
- Chaperonas e choque térmico. CONTEXTO: proteínas de choque térmico, como a Hsp70, ajudam outras proteínas a se dobrarem ou redobrarem e usam ATP nesse trabalho; sua produção aumenta quando a célula sofre estresse de temperatura. FONTE: mostram "ultra-afinidade" graças a um ciclo de desfosforilação (p. 2).
- Quimiotaxia. CONTEXTO: capacidade de bactérias e outras células de se moverem a favor ou contra gradientes de substâncias químicas. FONTE: a sensibilidade é otimizada por um ciclo de estrutura equivalente à da revisão cinética (p. 3).
- Ciclos "fúteis". CONTEXTO: pares de reações opostas que, juntas, só gastam energia (exemplo clássico: a fosforilação da frutose-6-fosfato pela fosfofrutocinase e a reação inversa pela frutose-1,6-bisfosfatase). FONTE: o artigo diz que esses ciclos não são fúteis se estiverem no nó certo da rede (p. 3).
- Endotermia. CONTEXTO: endotérmicos, como mamíferos e aves, produzem calor para manter a temperatura corporal; a maioria dos seres vivos (bactérias, arqueias, plantas, a maioria dos invertebrados, peixes, anfíbios e répteis) acompanha a temperatura do ambiente. Há exceções pontuais, como algumas plantas que aquecem as flores. FONTE: só uma pequena fração dos organismos é endotérmica (p. 2); uma bactéria aquece a água a 1 µm em 10⁻⁷ K (p. 2, nota 1).
- Arqueias. CONTEXTO: micro-organismos unicelulares sem núcleo, como as bactérias, mas que formam um domínio próprio da vida, reconhecido a partir do trabalho de Carl Woese e George Fox (1977); muitas vivem em ambientes extremos, mas também são comuns em solos, oceanos e no intestino. FONTE: o PDF não fala de arqueias; a menção é de Schilling no comunicado.
- Escherichia coli e fases de crescimento. CONTEXTO: bactéria em forma de bastonete, com cerca de 1 a 2 µm de comprimento, organismo-modelo da biologia molecular. Na fase exponencial, a população dobra em intervalos regulares; na estacionária, os nutrientes escasseiam e o crescimento para. FONTE: massa de cerca de 1 pg (p. 6); duplicação de 40 a 50 min no meio mínimo com glicose (p. 7).
- Calorimetria e unidades. CONTEXTO: calorímetros medem o calor liberado por um sistema; 1 picowatt (pW) é um trilionésimo de watt. Um ser humano adulto em repouso dissipa da ordem de 80 a 100 W, isto é, pouco mais de 1 W/kg. FONTE: E. coli em crescimento dissipa ≃ 1 a 4 pW por célula (p. 6).
- Análise de balanço de fluxos (FBA). CONTEXTO: técnica de modelagem que usa o mapa completo das reações metabólicas de um organismo, montado a partir do genoma, e calcula por otimização os fluxos compatíveis com um objetivo, em geral o crescimento máximo. FONTE: modelos iJO1366 e iML1515, COBRApy (p. 7, p. 10–11).
- Saturação. FONTE: a partir de certo grau de desequilíbrio, a corrente do ciclo deixa de depender das concentrações de NTP e NDP, e mais desequilíbrio não melhora a função otimizada (p. 7). Analogia possível: pisar mais fundo no acelerador quando o carro já está no limitador de velocidade.
- Hopfield e o Nobel. CONTEXTO: John Hopfield dividiu o Prêmio Nobel de Física de 2024 com Geoffrey Hinton, por trabalhos fundadores das redes neurais artificiais; a palestra Nobel foi proferida em dezembro de 2024 e publicada na Reviews of Modern Physics em 2025. FONTE: o artigo fala em "his 2025 Nobel Prize lecture" (p. 8), pela data da publicação. Na matéria: "a palestra do Nobel de Hopfield, publicada em 2025".
- Ligação com a astrobiologia (só contexto, e curto). CONTEXTO: a ideia de procurar vida por sinais de desequilíbrio químico remonta a James Lovelock nos anos 1960. Não está no artigo; se entrar, deve ser apresentada como reflexão da redação, sem atribuição aos autores.

---

## 7. Analogias e cenas de abertura

Analogias:

1. A roda d'água. Um moinho só gira enquanto há desnível entre o reservatório de cima e o rio de baixo; quem mantém o desnível é a célula, que guarda ATP e GTP tão longe do equilíbrio que a razão K/Q chega a 10⁹ a 10¹² (de um bilhão a um trilhão). Cada volta do ciclo "desce" uma molécula pela queda de 50 a 70 kJ/mol, e essa energia termina como calor no banho ao redor. Fiel à equação dQ/dt = JˢΔG (corrente vezes altura da queda).
2. O revisor que cobra por página. Cada checagem do ribossomo queima uma molécula de GTP; quanto mais longe do equilíbrio está o estoque de GTP, mais eficaz é a checagem, até que o erro para de cair (no modelo, de cerca de 1 em 100 para pouco mais de 1 em 10 mil). A célula paga o revisor até o ponto em que pagar mais não melhora nada, e é aí que ela opera.
3. A esteira rolante do aeroporto. Pessoas (subunidades de actina) entram numa ponta e saem na outra; a esteira tem sempre mais ou menos o mesmo tamanho, mas só porque um motor (a quebra do ATP) a mantém andando, e esse motor esquenta. Sem o motor, os filamentos teriam comprimentos muito mais dispersos.
4. (Para a saturação) O acelerador no limitador de velocidade: depois de certo ponto, afundar o pé gasta mais combustível sem aumentar a velocidade; o artigo diz que, depois de certo K/Q, nada se ganha convertendo mais energia química em calor.
5. (Para a nota de rodapé do calor) Uma única E. coli aquece a água a um milésimo de milímetro de distância em um décimo de milionésimo de grau; seria preciso juntar de um bilhão a um trilhão delas, num grão de alguns milímetros, para esquentar o centro em 1 grau.

Cenas de abertura:

1. A pilha de composto numa manhã fria de inverno, soltando vapor: bilhões de micróbios que não têm nenhum interesse em ficar aquecidos produzem calor suficiente para fumegar. (CONTEXTO: compostagem aquece por atividade microbiana; não atribuir ao artigo a temperatura da pilha.)
2. Uma bactéria e um elefante lado a lado (a imagem que acompanha o comunicado, sem usá-la): massas separadas por muitas ordens de grandeza, e no entanto taxas metabólicas por quilo dentro de uma faixa estreita, de 1 a 100 W/kg, para organismos que abrangem 20 ordens de grandeza de massa (p. 1). Cuidado: E. coli em crescimento fica acima dessa faixa.
3. O microcalorímetro: um frasco com caldo de cultura de E. coli, e um sensor que registra de 1 a 4 picowatts por célula, a energia que uma única bactéria entrega ao meio sem nunca ficar mais quente que a água em volta (p. 6 e nota 1).
4. Lavoisier e Laplace, no inverno de 1782–1783, com um porquinho-da-índia dentro de um calorímetro de gelo, medindo quanto gelo o calor do animal derretia e concluindo que respirar é uma combustão lenta (CONTEXTO; datas aproximadas, conferir antes de usar números).

---

## 8. Inventário visual

Todas as imagens vêm dos arquivos da editora no PubMed Central (rsif.2026.0171.f001 a f006, em WebP de 1.600 px de largura), convertidas para PNG sem perda. O PDF embute as mesmas imagens em JPEG de resolução maior (de 2.644 a 3.614 px de largura), caso seja necessário. Crédito de todas: "Crédito: Schilling, Warren e Poon (2026), Journal of the Royal Society Interface · CC BY 4.0". Não há resumo gráfico, esquemas nem figuras de apêndice. A Tabela 1 (p. 10) não entra como figura.

- fig01 — Figure 1, p. 2. "Figure 1. Sketch of actin polymerization. Yellow spheres denote ATP-actin, orange spheres denote ADP-actin and the individual purple sphere denotes inorganic phosphate (Pi). The thickness of the arrows indicates the magnitude of the reaction rate." Observação: o rótulo da imagem traz "barbed end (+)i", com um "i" sobrando, no original.
- fig02 — Figure 2, p. 3. "Figure 2. Illustration of mass action rate laws in terms of graphs. Vertices represent concentrations, and edges represent rate coefficients. (a) A tree-like graph, i.e. a graph that does not contain cycles. (b) The nodes c₂, c₃ and c₄ form a cycle (blue arrows). We removed the labels for the rate coefficients to avoid cluttering the graph. (c) The concentrations at the nodes c₃ and c₄ are fixed by means of particle reservoirs (indicated by the red dashed circles). This creates a cycle indirectly (red arrows), because the reservoirs need to be maintained by means of another chemical reaction network (indicated by the ellipsis)."
- fig03 — Figure 3, p. 5. "Figure 3. Reaction network coupled to a heat bath, which fixes the temperature T, and to three particle reservoirs (indicated by dashed circles), which control the concentrations of the species NTP, NDP and P."
- fig04 — Figure 4, p. 5. "Figure 4. Actin treadmilling. Yellow spheres with three purple spheres denote ATP-actin, orange spheres with two purple spheres denote ADP-actin and individual purple spheres denote Pi."
- fig05 — Figure 5, p. 6. "Figure 5. Sketch of the kinetic proofreading cycle [17,18]. The reaction network consists of two cycles of the form shown in figure 3, one for the correct amino acid (red) and one for the wrong amino acid (blue). The fitness function that is optimized is the ratio of the 'wrong current' to the 'correct current' at the node of the ribosome."
- fig06 — Figure 6, p. 8. "Figure 6. Kinetic proofreading model: summed cycle flux (red) and error rate (blue), expressed as a function of K/Q for the GTP hydrolysis equilibrium. The error rate saturates at K/Q ≃ 10¹⁰. The shaded area indicates the range of K/Q observed in living organisms [36]. For the calculation, the GTP : GDP ratio is varied, constraining c_GTP + c_GDP and c_Pi to 1 mM. EF complex concentrations are 0.1 mM for both 'C' (correct) and 'D' (wrong) amino acid types. A copy number of 5000 ribosomes is assumed in a cell volume 2 µm³ (concentration ≃ 4.2 µM). Detachment rates of the complexes are enhanced by a factor f = 100 for the 'wrong' amino acid type. For the saturated total cycle flux, Jˢ/[R]_tot = kˢ ≃ 10 s⁻¹, similar to the range quoted in the main text above equation (3.7). For more details of the model, see appendix A.3." Observação: o eixo vertical esquerdo não tem título no original; as unidades estão na legenda interna (Jˢ em unidades de 10 µM s⁻¹; concentrações em mM). O eixo direito, logarítmico, é a taxa de erro (10⁻⁴ a 10⁻²). Eixo horizontal: K_GTP/Q_GTP ≡ K_GTP c_GTP/(c_GDP c_Pi), de 1 a 10¹².
- Não usada: a imagem de destaque do post do Astrobiology.com (bactérias e elefante com manchas vermelhas, "Image: Tanja Schilling"); não é figura do artigo e as fotos de base não têm origem confirmada.
