# Dossiê — A Unified Thermodynamic Criterion for Super-Earth and Mini-Neptune Atmospheric Retention

Fonte lida: arXiv:2612.22729v2 [astro-ph.EP] (categoria secundária physics.geo-ph), versão 2 de 17 de dezembro de 2026, 17 páginas, 11 figuras, 3 tabelas e 1 algoritmo. Autor único: Niraj K. Inamdar. O PDF não traz afiliação institucional (só um contato por e-mail no pé da página 1, que não é reproduzido aqui). Licença da versão do arXiv: CC BY 4.0. Estágio: preprint, sem revisão por pares, sem revista de destino declarada (o estilo AASTeX 7.0.1 do PDF é só formatação). Versão 1 enviada em 14 de dezembro de 2026, 17:20:52 UTC (16 páginas, sem o Apêndice A e a Tabela 3); versão 2 em 17 de dezembro de 2026, 08:02:05 UTC. Campo Comments da v2: "17 pages, 11 figures. Added appendix and several other comments in text for clarification. Reformatted arXiv abstract for LaTeX". Campo Comments da v1 (reproduzido no post do Astrobiology.com): "Submitted for community feedback" (enviado para receber comentários da comunidade, não para uma revista). DOI do arXiv: 10.48550/arXiv.2612.22729. Página: https://arxiv.org/abs/2612.22729.

Post de origem: Astrobiology.com, 18 de dezembro de 2026, assinado por Keith Cowing, "A Unified Thermodynamic Criterion for Super-Earth and Mini-Neptune Atmospheric Retention", https://astrobiology.com/2026/12/18/a-unified-thermodynamic-criterion-for-super-earth-and-mini-neptune-atmospheric-retention/. Reproduz o resumo da v1, o campo Comments da v1, as categorias e o histórico com a v1. Tags do post: astro-ph.EP, mini-Neptune, Protoplanetary Disk, super Earth.

Paginação: os números de página citados abaixo são as páginas do PDF da v2 (p. 1 a p. 17).

---

## 1. Fato central em uma frase

Num preprint teórico de autor único enviado ao arXiv em 14 de dezembro de 2026 (versão revisada em 17 de dezembro), o físico Niraj K. Inamdar propõe usar uma única grandeza termodinâmica, o número de Bernoulli (entalpia do gás menos a energia gravitacional por unidade de massa), para decidir se uma super-Terra ou um mini-Netuno guarda ou perde o envelope de hidrogênio e hélio depois que o disco protoplanetário se dissipa; o critério junta num só modelo os limites de energia e de taxa usados até agora, prevê que, no limite de taxa e com todo o calor do núcleo liberado, só se perde um envelope de até cerca de 7% da massa do núcleo (para o planeta de referência de 5 massas terrestres a 1.000 K), reproduz a integração numérica completa em mais de 99,9% dos estados iniciais testados e dá, para a fronteira entre planetas que guardam e que perdem gás, uma inclinação em raio (cerca de −0,08) próxima da observada no vale de raios (−0,09, +0,02/−0,04), o que importa porque ajuda a explicar por que os planetas pequenos se dividem em duas populações.

---

## 2. Inventário de dados (na ordem do artigo)

### Título, resumo e palavras-chave (p. 1)

- Título: "A Unified Thermodynamic Criterion for Super-Earth and Mini-Neptune Atmospheric Retention". Autor: Niraj K. Inamdar (p. 1).
- Cabeçalho lateral: "arXiv:2612.22729v2 [astro-ph.EP] 17 Dec 2026"; "Typeset using LATEX default style in AASTeX7.0.1" (p. 1).
- Pergunta do resumo: quando o disco protoplanetário se dissipa, o envelope de H/He perde a pressão que o confinava; se ele é perdido depende de (1) se o gás está ligado, (2) se há energia para desligá-lo, (3) se ele consegue escapar no tempo disponível (p. 1).
- As três condições escritas em termos do número de Bernoulli B = cp·T − G·Mp/r, constante ao longo de uma adiabática hidrostática (p. 1).
- O gás só é perdido se o calor do núcleo conseguir tornar B positivo E se o escoamento do tipo Parker conseguir esvaziar o envelope antes de o planeta esfriar (p. 1).
- As duas condições se encontram no parâmetro de aquecimento H* = ∇ad·Λ − 1, com Λ = ln(tw/tB0), o "expoente do limite de taxa" para uma janela tw (p. 1).
- Planeta de 5 M⊕ a 1.000 K: H* ≈ 8,7 para tw = 1 Gyr (no corpo do texto: 8,66; p. 3) (p. 1).
- Limite de energia: Matm/Mcore ≲ 7% para perda no limite de taxa (com liberação total do calor do núcleo), "in the range separating mini-Neptunes from super-Earths" (p. 1).
- Limite de taxa: fim da perda em RB/rRCB ≈ 28 para tw da ordem de 10 Myr, "consistent with published core-powered mass-loss models" (p. 1).
- Balanço de energia + fase de acreção = um só modelo dependente do tempo, da acreção à dispersão do disco e a idades avançadas; seus limites de energia e de taxa tomam a forma dos de trabalhos anteriores (p. 1).
- Integrando o balanço de energia ao longo da contração, a fração retida se reduz a uma sequência analítica de limites: um estágio que conserva energia seguido de um estágio limitado pela taxa; reproduz a integração numérica em "more than 99.9% of starting states for 1–8 M⊕ at 1000 K" (p. 1). ATENÇÃO: o resumo da v1, copiado pelo post, diz "more than 99%"; o corpo do texto da v1 e da v2 (Seção 4.7) e o resumo da v2 dizem 99,9%. Usar 99,9%.
- O modelo dá a fração retida em função da massa do núcleo e do período, com uma transição cuja inclinação em raio é "close to the observed −0.09 (+0.02/−0.04)" (p. 1).
- Palavras-chave: planets and satellites: atmospheres; planets and satellites: physical evolution; hydrodynamics (p. 1).

### Seção 1 — Introdução (p. 1–2)

- Super-Terras e mini-Netunos acretam envelopes de H/He enquanto o disco de gás existe; quando o disco se dissipa, o envelope perde a fronteira de pressão externa e uma grande fração pode ser perdida (Ikoma e Hori, 2012; Owen e Wu, 2016; Ginzburg et al., 2016; Rogers et al., 2024) (p. 1).
- Dois limites padrão: o limite de energia exige que a luminosidade do envelope que esfria e do núcleo forneça a energia de ligação (Ginzburg et al., 2016, 2018; Gupta e Schlichting, 2019); o limite de taxa existe porque o escoamento é um vento do tipo Parker, cujo fluxo de massa é suprimido por exp(−RB/rRCB) (Owen e Wu, 2016; Ginzburg et al., 2016; Biersteker e Schlichting, 2019); RB é o raio de Bondi e rRCB a fronteira radiativo-convectiva (RCB) (p. 1).
- Misener e Schlichting (2021) combinam os dois numa taxa Ṁatm = min(ṀL, ṀB), com ṀL a taxa limitada pela luminosidade e ṀB a taxa do vento de Parker (p. 1).
- Béthune e Rafikov (2019) dão um teste de sinal separado, o número de Bernoulli, para saber se o gás de um envelope isotérmico está ligado; Tang et al. (2024) usam a constante de Bernoulli de um envelope adiabático para o custo energético de remover massa (p. 1).
- Proposta do artigo: usar B como critério integrado de retenção, que liga o limite de energia à grandeza que decide se o gás está ligado; dá o teste de ligação, a energia por unidade de massa que a fonte de calor tem de fornecer e um mapa de regimes em duas variáveis (p. 1).
- Os limites de energia e de taxa de Ginzburg et al. (2016, 2018), Gupta e Schlichting (2019) e Misener e Schlichting (2021), e a perda por vento isotérmico de Owen e Wu (2016) e Ikoma e Hori (2012), aparecem como casos particulares (Seção 5) (p. 1).
- Integrando o mesmo balanço de energia ao longo da contração da RCB, obtém-se uma sequência analítica (estágio limitado por energia e estágio limitado por taxa) que dá a fração retida χ = Xret/X0, a fração de massa do envelope aos 3 Gyr dividida pelo valor no início da dispersão (Algoritmo 1, Seção 4.7) (p. 1–2).
- Trabalhos numéricos relacionados: Rogers et al. (2024) seguem acreção, dispersão e boil-off com um código de evolução estelar; Misener et al. (2025) trocam a taxa de Parker por taxas hidrodinâmicas; Tang et al. (2024), Owen e Schlichting (2024) e Modirrousta-Galian e Korenaga (2026) tratam do boil-off inicial, da fronteira com a fotoevaporação e de impactos gigantes (p. 2).
- Tabela 1 (p. 2), "Components of retention criteria in the literature", colunas: teste de ligação B < 0 / limite de taxa / orçamento de calor do núcleo / escala de tempo do disco. "Partial" = forma restrita; "Entries reflect our reading of each paper"; Biersteker e Schlichting (2019) tratam de impactos gigantes depois da dispersão do disco.
  - Ikoma e Hori (2012): No / No / Yes / Yes
  - Owen e Wu (2016): No / Yes / Partial / No
  - Ginzburg et al. (2016): No / Yes / Yes / Partial
  - Ginzburg et al. (2018): No / Yes / Yes / No
  - Biersteker e Schlichting (2019): No / Yes / Yes / No
  - Gupta e Schlichting (2019): No / Yes / Yes / No
  - Béthune e Rafikov (2019): Isothermal only / No / No / No
  - Misener e Schlichting (2021): No / Yes / Yes / Assumed τ ≪ tcool
  - Tang et al. (2024): Cost only / Yes / Partial / No
  - Rogers et al. (2024): No / Yes / Yes / Yes
  - This work: Adiabatic / Yes / Yes / Yes
- Roteiro do artigo: Seção 2 (número de Bernoulli e critério), Seção 3 (aplicações estáticas: limites, mapa de massa do envelope, vale de raios), Seção 4 (modelo dependente do tempo, da acreção à dispersão até 3 Gyr, com a história de densidade do disco S(t) como entrada), Seção 5 (relação com limites anteriores), Seção 6 (fração retida em massa do núcleo e período; validade), Seção 7 (conclusões) (p. 2).

### Seção 2 — Número de Bernoulli e critério de retenção (p. 2–3)

- Planeta de massa Mp = Mcore + Matm, núcleo de raio Rcore, imerso em gás do disco de temperatura Tdisk; gás ideal P = ρRT (R = constante específica do gás), índice adiabático γ, ∇ad = (γ − 1)/γ, cp = R/∇ad (p. 2).
- Raio de Bondi RB = G·Mp/(R·Tdisk), sem fator 2, com Mp ≃ Mcore porque a autogravidade do envelope é desprezada; R'B = ∇ad·RB (Ginzburg et al., 2016) (p. 2).
- Envelope: adiabático abaixo da RCB (em rRCB) e camada isotérmica acima (p. 2).
- Equação 1: B ≡ cp·T − G·Mp/r = constante; T(r) = Tdisk·[1 + R'B·(1/r − 1/rRCB)]; concorda com as Eqs. 5–6 de Ginzburg et al. (2016) (p. 2).
- O número de Bernoulli é clássico (Landau e Lifshitz, 1987); Béthune e Rafikov (2019) usam a forma isotérmica; Tang et al. (2024) mostram que remover a massa ΔM de um envelope adiabático custa B·ΔM (p. 2).
- Raio de Hill rH = a·(Mp/3M*)^(1/3), com a o semieixo maior e M* a massa da estrela; potencial −(3/2)·G·Mp/rH (Béthune e Rafikov, 2019) (p. 2).
- Equação 2: B̃ ≡ B/(cp·Tdisk) = 1 − R'B/rRCB + (3/2)·R'B/rH. Gás ligado com confinamento nulo tem B̃ < 0 (p. 2).
- Nas Figuras 1 e 2, rH → ∞. As evoluções da Seção 4 usam Rout = min(RB, rH) e omitem o termo de Hill em B (p. 2).
- Planeta de referência a Teq = 1.000 K: a ≈ 0,08 AU, rH ≈ 21·Rcore; o termo de Hill deslocaria B̃ em +1,2 (p. 2–3).
- Apêndice A: incluir o termo de Hill muda a fração retida em poucos por cento para Mcore ≤ 5 M⊕; limitar o raio sônico a rH a reduz no máximo 22%; nenhum dos dois muda a inclinação da transição (p. 3).
- Caso marginal B̃ = 0 ⇔ rRCB = R'B, onde começam os envelopes ancorados no disco de Inamdar e Schlichting (2015) e de Misener e Schlichting (2021) (p. 3).
- Equação 3: Matm = 4π·ρRCB·∫(Rcore→rRCB) r²·[1 + R'B·(1/r − 1/rRCB)]^(1/(γ−1)) dr; X ≡ Matm/Mcore (p. 3).
- Equação 4: L = 64π·σ·Tdisk⁴·R'B/(3κ·ρRCB) (Ginzburg et al., 2016, 2018), de difusão radiativa com opacidade constante κ (Kippenhahn et al., 2012); σ é a constante de Stefan–Boltzmann. Dividindo a Eq. 3 por Mcore fixa-se ρRCB para um dado (B̃, X) (p. 3).
- Quando o disco se dissipa, o gradiente de pressão para fora na fronteira externa expulsa gás, e mais ainda quando se inclui o calor do núcleo que esfria (Ikoma e Hori, 2012) (p. 3).
- Janela tw: tempo que o escoamento tem para agir = tempo de resfriamento e contração do envelope depois da dispersão, limitado por cima pela idade e encurtado por um atraso da ordem do tempo de dispersão τ durante a fase do disco (p. 3).
- Desligar uma unidade de massa exige levar B a zero. Uma fonte que entrega q = L·tw/Matm por unidade de massa faz isso se B + q > 0; em unidades de cp·Tdisk, com H = q/(cp·Tdisk): Equação 5, B̃ + H > 0 (p. 3).
- Equação 6: o núcleo, com calor específico ccore e temperatura Tb na base do envelope, entrega no máximo a fração η ≤ 1 do calor guardado Mcore·ccore·(Tb − Tdisk); a maior fração de envelope que ele desliga é Xres = η·(ccore/cp)·(Tb/Tdisk − 1)/(−B̃) (p. 3).
- Vento de Parker (Parker, 1958): começa subsônico perto da RCB, passa pelo ponto sônico em Rs = RB/2 e escapa. Equação 7: ṀB = π·RB²·cs·ρRCB·e^(3/2 − RB/rRCB), com cs² = R·Tdisk; vem de 4π·Rs²·cs·ρs, com ρs da equação de Bernoulli isotérmica (½v² + cs²·ln ρ − G·Mp/r = constante) entre a RCB (v ≈ 0) e o ponto sônico (p. 3).
- Tempo de perda tB ≡ Matm/ṀB = tB0·e^(RB/rRCB), com tB0 = 4e^(−3/2)·I/(RB²·cs) e I = Matm/(4π·ρRCB); tB0 independe de Matm para rRCB fixo (p. 3).
- Equação 8: a perda termina dentro de tw só se tB < tw ⇔ RB/rRCB < Λ ≡ ln(tw/tB0); para rH → ∞ isso é B̃ > 1 − ∇ad·Λ. Como Λ depende só do logaritmo de tB0, a escolha do raio importa pouco. Nas figuras estáticas (1 a 3), tB0 é avaliado no raio r* em que tB(r*) = tw; a Seção 4 usa tB0(rRCB) (p. 3).
- Equação 9 (critério): o gás é perdido só se B̃ + H > 0 e B̃ > B̃* ≡ 1 − ∇ad·Λ (p. 3).
- As duas linhas se cruzam em H* = ∇ad·Λ − 1 = 8,66 para o planeta de referência com tw = 1 Gyr. Para H < H* vale (prende) o limite de energia; para H > H*, o limite de taxa (Figura 1) (p. 3).
- Para tw = 1 Gyr, as trajetórias da Figura 1 ficam muito acima do limite de energia (H ≫ −B̃), exceto nas menores massas e maiores envelopes; o limite de taxa, aqui B̃* = −8,66, decide o desfecho para a maioria dos planetas (p. 3).
- No início da dispersão, um planeta com B̃ < B̃* não perde envelope; um com B̃ > B̃* começa a perder. Quanto perde sai da integração do balanço de energia ao longo da contração (Seção 4.7) (p. 3).
- Figura 1 (p. 4): Λ = 33,8 para 1 Gyr; 25,8 para 1 Myr; 35,1 para 3 Gyr. Curvas para Mcore = 2, 5 e 10 M⊕ e X = 0,01, 0,03 e 0,1, Tdisk = 1.000 K. Linha cinza: B = 0 em RB/5 nas simulações de Béthune e Rafikov (2019).
  - Nota de apuração: Λ não muda exatamente por ln(1000) ≈ 6,9 entre 1 Myr e 1 Gyr (25,8 → 33,8 é +8,0) porque, nas figuras estáticas, tB0 é avaliado num raio r* que depende da própria janela (p. 3). Não é inconsistência; é a definição adotada.
  - Conta da apuração (para a reportagem, em terceira pessoa): ∇ad = (1,4 − 1)/1,4 = 2/7 ≈ 0,286; 0,286 × 33,8 − 1 ≈ 8,66. B̃* = 1 − 0,286 × 33,8 ≈ −8,66 (1 Gyr); ≈ −6,37 (1 Myr); ≈ −9,03 (3 Gyr), em acordo com as linhas da Figura 1.

### Seção 3 — Aplicações estáticas do critério (p. 4)

- O critério é aplicado com janela tw fixa: ao fim da perda, à massa do envelope e ao vale de raios (p. 4).
- Misener e Schlichting (2021) resolvem tB = tcool (tcool = tempo de resfriamento do envelope) para achar o raio em que a perda termina. A Eq. 8 com as escalas de tempo numéricas deles reproduz esse raio em toda a faixa de massas e temperaturas deles (Λ ≈ 24–29), de modo que B̃* ≈ −7 e H* ≈ 7 variam pouco de planeta para planeta (p. 4).
- Figura 2: critério no plano (B̃, X) para Mcore = 5 M⊕ e Tdisk = 1.000 K, com ρRCB e L das Eqs. 3 e 4 e o teto da Eq. 6 (p. 4).
- No limite de taxa, a perda exige X ≲ 7% (η = 1), comparável à divisão de 5% entre envelopes "self-regulating" (autorregulados) e "core-dominated" (dominados pelo núcleo) de Ginzburg et al. (2018) (p. 4).
- Mini-Netunos ("several percent"; Lopez e Fortney, 2014) ficam perto ou acima desse limite; super-Terras com envelopes residuais finos (Misener e Schlichting, 2021) ficam muito abaixo, retidos porque se contraíram para a esquerda do limite de taxa (p. 4). Na legenda interna da Figura 2: "Mini-Neptunes: several %"; "Super-Earths: residual ≲ 10⁻³".
- O limiar sobe com a massa do núcleo e cai com a temperatura, como as frações residuais de Misener e Schlichting (2021). Para janelas longas, quem fixa o limiar é o teto do calor do núcleo; para a janela de resfriamento da ordem de Myr da Seção 4, é o limite de luminosidade (p. 4).
- Núcleo de massa Mcore = m·M⊕ tem Rcore = m^(1/4)·R⊕ (Seager et al., 2007; Gupta e Schlichting, 2019); retém gás só se a RCB puder ficar fora do núcleo no limite de taxa, rRCB = RB/Λ > Rcore. Fazendo RB = Λ·Rcore: Equação 10, raio do maior núcleo nu Rv = R⊕·(Λ·R·R⊕·T/(G·M⊕))^(1/3) (p. 4).
- T = Teq = 278,6 K·(a/AU)^(−1/2), temperatura de equilíbrio a uma distância a de uma estrela como o Sol, que escala como P^(−1/3) com o período orbital P. Então Rv ∝ P^(−1/9), inclinação −0,11, igual à de Gupta e Schlichting (2019) porque as duas vêm do mesmo limite de taxa; Van Eylen et al. (2018) medem −0,09 (+0,02/−0,04) (p. 4).
- Figura 3: limite do núcleo nu e borda dos envelopes retidos (RB/Λ para o planeta de menor massa cujo limiar X* alcança cada X). Curvas com X ≲ 10⁻³ têm inclinação −1/9; para X maiores o limite de calor do núcleo Xres fixa a borda em períodos longos e as curvas se achatam um pouco. No modelo dependente do tempo a janela é o tempo de resfriamento (escala de Myr), o que dá inclinação mais rasa (Seções 5 e 6.1) (p. 4).
- Conta da apuração (não está no artigo; aproximada): com Λ = 33,8, T = 1.000 K e R = 8,314/0,00235 ≈ 3.540 J/(kg·K), a Eq. 10 dá Rv ≈ 1,24 R⊕, compatível com a linha preta da Figura 3 perto de 8 dias. Se usada, atribuir à reportagem.

### Seção 4 — Modelo dependente do tempo: acreção, dispersão e retenção (p. 5–10)

- Segue a história até o início da perda: planeta que acreta do disco, perde o disco num tempo da ordem de τ (com história arbitrária) e depois evolui livre (p. 5).

Seção 4.1, história do disco (p. 6):
- Densidade do disco no planeta ρd(t) = ρd0·S(t), 0 ≤ S ≤ 1, monotônica. Equação 11: S = 1 para t < td; S = exp[−(t − td)/τ] para t ≥ td; nas figuras, td = 3 Myr e τ = 0,3 Myr (p. 6).
- ρd0 fixado em cada temperatura exigindo que um planeta de 5 M⊕ tenha X = 0,1 em td quando seu tempo de resfriamento igualar td (condição de acreção limitada pelo resfriamento de Ginzburg et al., 2016) (p. 6).
- História sigmoide S = [1 + e^((t−td)/τ)]^(−1) (Figura 4) muda o pico do envelope e a fração retida final só modestamente (p. 6).
- Na dispersão, o escoamento para fora fica cerca de 10 vezes maior que a entrada até cerca de 7,1 Myr e o envelope perde massa rapidamente; passa abaixo do ponto em que saída = entrada; a entrada então supera levemente a saída e X sobe de volta a 5,3 × 10⁻³; depois se acomoda no valor final de 3,4 × 10⁻³, com as duas taxas a poucos por cento uma da outra. O comportamento não depende do integrador nem da tolerância (p. 6).

Seção 4.2, fase de acreção (p. 6–7):
- Com o disco presente, a camada isotérmica liga a adiabática na RCB à densidade do disco em Rout = min(RB, rH) (Ikoma e Hori, 2012). Equação 12: ρRCB = ρd(t)·exp[RB·(1/rRCB − 1/Rout)] (p. 6).
- Entrada e saída de Parker são da ordem de 1/tB, numa escala muito mais curta que qualquer outra; só rRCB evolui. Equação 13 (evolução de rRCB), derivada da energia total E = Matm·ε + C·Tb (ε = energia média por unidade de massa do envelope; C = Mcore·ccore, capacidade térmica do núcleo), com s = d ln ρd/dt (p. 6).
- O gás que cruza a RCB carrega BRCB por unidade de massa; energia cinética desprezada. O envelope cresce com ρd constante porque esfria com luminosidade L e o gás entra para manter a relação: acreção limitada pelo resfriamento (Ginzburg et al., 2016; Ikoma e Hori, 2012); tcool = −Matm·ε/L fixa a massa acretada até a dispersão (p. 6–7).

Seção 4.3, acompanhando o disco durante a dispersão (p. 7):
- Com x = (t − td)/τ, ρRCB ∝ S; acompanhar S exige fluxo |Ṁatm| = Matm·|S'|/(τS); como o vento de Parker carrega no máximo ṀB, o acompanhamento vale só enquanto |d ln S/d(t/τ)| < τ/tB (Equação 14). Para S exponencial: τ > tB; envelopes com tB < τ acompanham o disco e são perdidos (p. 7).
- Quando a Eq. 14 falha, o gás sai a ṀB menos a entrada Ṁin, com Ṁin/ṀB = S no início do boil-off. Equação 15: massa perdida ΔMatm/Matm ≃ (1/tB)·[t − τ·∫S dx] para t ≫ τ (p. 7).
- O disco atrasa a perda em τ·∫S dx (τ para exponencial; τ/2 para rampa linear). Equação 16: tw = tpost − τ·∫S dx, com tpost o tempo disponível depois do início da dispersão (tempo de resfriamento ou idade). O atraso some para τ ≪ tpost (p. 7).

Seção 4.4, evolução depois da dispersão: o balanço de energia (p. 7–8):
- Estado (Matm, rRCB); ε(rRCB) < 0 é a energia média térmica mais gravitacional por unidade de massa dentro de rRCB; E = Matm·ε + C·Tb(rRCB) (p. 7).
- Equação 17: ε = J/I, com I = ∫ x²·θⁿ dx e J = ∫ x²·θⁿ·(cv·Tdisk·θ − G·Mcore/x) dx, θ(x) = 1 + R'B·(1/x − 1/rRCB), n = 1/(γ − 1), cv = cp/γ; Tb(rRCB) = Tdisk·[1 + R'B·(1/Rcore − 1/rRCB)] (p. 7). Equação 18: derivadas ε', Tb', I', J' (p. 7).
- Equação 19: dE/dt = −L − BRCB·Ṁatm, com Ṁatm ≡ −dMatm/dt; a energia sai como luminosidade e como entalpia do gás que escapa, BRCB = cp·Tdisk − G·Mcore/rRCB por unidade de massa (p. 7).
- O gás que chega ao infinito precisa de E∞ − BRCB por unidade de massa, fornecido pela luminosidade mais qualquer aquecimento Lext absorvido no escoamento (mantido como entrada). Equação 20: Ṁatm = min(ṀB, (L + Lext)/(E∞ − BRCB)). Equação 21: evolução da fronteira drRCB/dt (p. 8).
- Limites em Lext: escoamento movido pelo planeta (Lext = 0, ṀE = −L/BRCB, taxa limitada por energia, critério da Seção 2) e vento isotérmico aquecido pela estrela (Lext grande), em que só a taxa de Parker limita a perda (Owen e Wu, 2016) (p. 8).
- Tratamentos anteriores usam outro custo por unidade de massa: Misener e Schlichting (2021) evoluem E → E − L·Δt e limitam a perda em ṀL = −L/ε, sem termo de entalpia advectada; Ginzburg et al. (2016) e Gupta e Schlichting (2019) usam L/(g·Rcore), com g = G·Mcore/Rcore², a energia de ligação na superfície do núcleo. Perto da superfície do núcleo, −ε, G·Mcore/Rcore e −BRCB concordam dentro de dezenas de por cento, com diferenças de ordem unitária em raios maiores (p. 8).

Seção 4.5, o modelo completo (p. 8):
- Eqs. 12, 13 e 11 para t < th; Eqs. 19, 20 e 21 para t ≥ th. Equação 22: th é quando tB·|d ln S/dt| = 0,1 ou −Matm·|d ln S/dt|·BRCB/L = 0,5, o que vier primeiro (nas rodadas mostradas, o segundo ocorre no início da dispersão). Dividir por dois ou dobrar ambos os valores deixa Xret inalterado até a quarta casa em quatro casos de teste (p. 8).
- Entrada no segundo conjunto: Ṁin = π·RB²·cs·ρd(t)·e^(3/2 − RB/Rout), o fluxo de Parker na densidade do disco, construído para que ṀB − Ṁin se anule para o envelope hidrostático da Eq. 12 (Ikoma e Hori, 2012) e tenda ao vento transônico de Owen e Wu (2016) quando ρd → 0; entre esses limites substitui o escoamento subsônico que Rogers et al. (2024) acompanham numericamente (p. 8).
- Entradas: Mcore, Teq, a, ρd0, td e τ (p. 8).
- Parâmetros: γ = 7/5; massa molecular média µ = 2,35; κ = 0,01 m²/kg; Rcore = R⊕·(Mcore/M⊕)^(1/4); C = Mcore·ccore com ccore = 1.000 J kg⁻¹ K⁻¹, típico de núcleos de silicato (Alfè et al., 2002; Inamdar e Schlichting, 2016) (p. 8).
- Integração começa em 10³ anos com rRCB = 0,9·R'B e envelope marginalmente ligado; resultados insensíveis ao instante e ao raio iniciais (p. 8).

Seção 4.6, forma fechada limitada por energia e hipóteses do modelo (p. 8):
- No estágio limitado por energia (Lext = 0, E∞ = 0), Ṁatm = −L/BRCB e dE/dt = 0. Equação 23: Matm(rRCB) = [E0 − C·Tb(rRCB)]/ε(rRCB), com E0 = Matm,0·ε0 + C·Tb,0 (p. 8).
- Esse estágio termina no raio r× em que −ṀB·BRCB = L ao longo da Eq. 23; concorda com a integração completa a poucos por cento (p. 8).
- Hipóteses: (i) simetria esférica, portanto sem fluxo de reciclagem (Béthune e Rafikov, 2019); (ii) gás ideal e κ constante; (iii) camada isotérmica sem massa a Tdisk acima da RCB, mantida pela irradiação estelar equilibrada com o resfriamento radiativo (Tang et al., 2024), fora do balanço de energia do interior; (iv) taxa de Parker com fator isotérmico e^(3/2), da equação de Bernoulli entre a base e rs = RB/2; (v) E∞ = 0 e Lext = 0 depois da dispersão, com o disco entrando pelo termo de entrada; (vi) sem termo de Hill no número de Bernoulli das Seções 4–6 e raio sônico RB/2; (vii) autogravidade do envelope desprezível em ε, erro em g da ordem de X (p. 8).

Seção 4.7, o cálculo analítico da retenção (p. 9–10):
- Ao perder massa, o planeta se contrai, −B̃ cresce, e mudam tanto o custo da próxima unidade de massa quanto o tempo para removê-la (p. 9).
- Equação 24: H = L·tw/(Matm·cp·Tdisk) = ℓ(rRCB)·tw/(cp·Tdisk·Mcore²·X²), com ℓ = 256π²·σ·Tdisk⁴·R'B·I(rRCB)/(3κ); rRCB = R'B/(1 − B̃). Um ponto (B̃, X) é um ponto (B̃, H); o limite de energia H = −B̃ é a curva Xcrit (p. 9).
- Com HB ≡ L·tB/(Matm·cp·Tdisk), a chave Ξ = −B̃/HB; escoamento limitado por energia para Ξ > 1, o que em tB = tw é o cruzamento H* (p. 9).
- Equações 25–27: RB/rRCB = (1 − B̃)/∇ad; tB = tB0(rRCB)·e^((1−B̃)/∇ad); HB = H·tB/tw; Ξ = −B̃·tw/(H·tB) (p. 9).
- Integração de r0 = R'B/(1 − B̃0) até o raio rf em que tB(rf) = tw. A integral de estrutura I(rRCB) não tem forma fechada; I, ε e Tb são avaliados numericamente (p. 9).
- Equação 28: d ln Matm/drRCB = −(Ṁatm/Matm)·D/[−L + Ṁatm·(ε − BRCB)], com D ≡ Matm·ε' + C·Tb'. O tempo sai da equação; tw entra só no ponto final (p. 9).
- Equação 29: raio de congelamento ("freeze radius") tB(rf) = tw; rf = Rcore se tB < tw até a superfície do núcleo. Fração retida χ ≡ Xret/X0 = Matm(rf)/Matm,0, a partir de (B̃0, X0) no início da dispersão (p. 9).
- Equação 30: contorno de fração retida constante no estágio de energia, X0(χ) = ccore·[Tb(r0) − Tb(rf)]/(χ·εf − ε0) (p. 9).
- Equação 31: maior envelope cuja energia armazenada a luminosidade consegue irradiar em tw: Xcrit = (1/Mcore)·[ℓ·tw/(−cp·Tdisk·B̃)]^(1/2); escala como tw^(1/2)·κ^(−1/2); o termo de calor do núcleo da Eq. 23 dá o teto da Eq. 6 (p. 9–10).
- Algoritmo 1 (p. 10), em dez passos: achar rf; converter estado inicial em raio e massa; se r0 ≤ rf, retém tudo (χ = 1); construir sequência de raios e avaliar ℓ, tB, ε, Tb, ε', Tb' e b ≡ −BRCB; fixar massa e energia E0 e avaliar Ξ = b0·Matm²/(ℓ0·tB,0); descer passo a passo; limitado por taxa (Ξ < 1): decaimento exponencial com expoente S(Matm) avaliado no ponto médio; limitado por energia (Ξ ≥ 1): conserva E0, mas não abaixo de Matm,Ξ = √(ℓk·tB,k/bk); massa só diminui; trocar de regime quando Ξ cruza 1 e reiniciar E0; ao chegar a rf, devolver χ.
- Equação 32 (estágio de taxa): d ln Matm/drRCB = D/(L·tB) = (Matm²·ε' + Matm·C·Tb')/(ℓ·tB) (p. 10).
- Equação 33: mantendo Matm fixo, ln(1/χ) = A·X0² + K·X0 (quadrática), com A = Mcore²·∫ε'/(ℓ·tB) dr e K = Mcore·C·∫Tb'/(ℓ·tB) dr; contorno X0 = [−K + √(K² + 4A·ln(1/χ))]/(2A). Como tB cresce como e^(RB/r), as integrais são dominadas pelas pontas externas e a perda é fixada pelo estado em r0 (p. 10).
- Equação 34: escoamento limitado por energia onde Ξ ≡ −Matm²·BRCB/(ℓ·tB) > 1; limitado por taxa onde Ξ < 1. Ao longo do caminho, Matm cai e tB sobe: um início limitado por energia costuma virar limitado por taxa (p. 10).
- RESULTADO DE VALIDAÇÃO: contra a Eq. 28 integrada numa grade de 110 × 100 estados (B̃0, X0), a 1.000 K e tw = 3 Gyr, a sequência analítica dá o mesmo desfecho (χ < 0,1 ou não) em mais de 99,9% das células para 1–8 M⊕; todos os desacordos ficam perto do limiar (p. 10).
- Nas células com 0,03 < χ < 0,3, o χ analítico difere do numérico no máximo 10%, com mediana de 2% ou menos, para 1–8 M⊕ (p. 10).
- Só o estágio de energia ou só o de taxa alcança apenas cerca de 70–90% em 4–8 M⊕: os dois são necessários. Outras temperaturas e janelas concordam igualmente bem (p. 10).
- O contorno do estágio de energia (Eq. 30) reproduz os contornos da Figura 6 em 1 e 2 M⊕ até a resolução da grade. Em 4–8 M⊕, a quadrática de Matm fixo (Eq. 33) reproduz o contorno χ = 0,9 a poucos por cento, mas perde precisão para χ menor; o contorno χ = 0,1 usa a quadratura da Eq. 32 (p. 10).
- Figuras 5 a 8 (p. 11–12): núcleos de 1, 2, 4, 5 (referência) e 8 M⊕ a 1.000 K; contornos de 0,1, 0,5 e 0,9; hachura = χ < 0,1 pela sequência analítica; Figura 6 com 18 estados iniciais por massa de núcleo, e "the sequence matches the simulated outcome for every evolutionary path"; trajetórias começam no início da dispersão com remoção instantânea do disco. Figura 7: região branca de baixo H = X > 0,3, fora da grade. Na Figura 5, o limite de taxa fica abaixo da superfície do núcleo em 1 e 2 M⊕.

### Seção 5 — Relação com limites anteriores (p. 13–14)

- Tabela 2 (p. 13), "Limits of the unified model" (custo = energia por unidade de massa usada para converter a potência disponível em taxa de perda, ṀE = (L + Lext)/custo):
  - Este trabalho, estático: Lext = 0, E∞ = 0, janela fixa tw, custo −BRCB → Seção 2, Eqs. 5 e 8.
  - Misener e Schlichting (2021): custo −ε, sem entalpia advectada, E → E − L·Δt → cruzamento tcool = tloss; concorda com este quando ε ≈ B, isto é, rRCB ≲ 1,5·Rcore.
  - Ginzburg et al. (2016), fase espessa: estágio limitado por energia, Lext = 0 → dE/dt = 0, perda a energia armazenada constante (Eq. 23).
  - Ginzburg et al. (2016), fase fina: calor do núcleo contra energia de ligação do envelope → Xres ∼ 3∇ad·µ/µc (µc = massa molecular média do núcleo), escalando como o µ/µc deles; coeficiente de 5–10% contra cerca de 5% deles.
  - Gupta e Schlichting (2019): limite de taxa tB = tw → borda do vale R ∝ P^(−1/9).
  - Gupta e Schlichting (2019), Eq. 4 deles: energia potencial linearizada como g·ΔR → igual à exata G·Mcore·(1/Rcore − 1/r) só para ΔR ≪ Rcore; no ponto de partida deles, ΔR ≃ Rcore, superestima a energia por um fator de cerca de 2.
  - Ginzburg et al. (2016); Gupta e Schlichting (2019), custo energético G·Mcore/Rcore → concorda com este até Rcore/R'B quando rRCB → Rcore.
  - Owen e Wu (2016): Lext ≫ L, vento isotérmico aquecido pela estrela → só ṀB limita a perda.
  - Ikoma e Hori (2012): dispersão lenta, Ṁout = Ṁin → envelope hidrostático isotérmico que acompanha ρd(t); o calor do núcleo move rRCB.
  - Béthune e Rafikov (2019): nenhuma mudança → dá o teste de ligação; reciclagem 3D fica fora do modelo.
- Os limites de taxa e de energia da Eq. 20 são as taxas limitadas por Bondi e por energia de Gupta e Schlichting (2019) e Misener e Schlichting (2021), com o número de Bernoulli no lugar dos custos de energia de ligação deles (p. 13).
- A Eq. 29 com a RCB em 2·Rcore dá um limiar de massa do núcleo para perda em 3 Gyr que escala como T^(4/3) e fica a poucos por cento do critério Mcore/M⊕ ≳ 6,3·(T/10³ K)^(4/3) de Ginzburg et al. (2016, Eq. 28 deles), e a inclinação do vale −1/9 de Gupta e Schlichting (2019). Com a RCB na superfície do núcleo o limiar cai; por isso 1 e 2 M⊕ não têm limite de taxa na Figura 6 (p. 13).
- Crítica a Gupta e Schlichting (2019): eles linearizam a energia potencial (Eq. 4 deles) como g·ΔR; a diferença exata é G·Mcore·(1/Rcore − 1/r) = g·Rcore·ΔR/(Rcore + ΔR); a forma linear superestima por 1 + ΔR/Rcore, fator 2 no ΔR ≃ Rcore de partida deles, onde o parâmetro de expansão é 1 (p. 13). Relatar como afirmação do autor.
- Integrando as Eqs. 3–8 deles com a estrutura deste trabalho, limiar de retenção de 50% e 3 Gyr, trocando um elemento por vez (Figura 9): as equações como escritas dão massa de transição perto de 6 M⊕ a 10 dias e inclinação perto de −1/9; o potencial exato eleva a massa de transição e achata um pouco a inclinação; trocar a fração de envelope X = 0,05·(Mcore/M⊕)^(1/2) deles (Eq. 11 deles) pela Eq. 24 de Ginzburg et al. (2016) com td = 3 Myr deixa quase nenhum planeta abaixo de 10 M⊕ com metade do envelope em P ≤ 100 d, porque essa equação só bate com o coeficiente 0,05 para td ≈ 30 Myr. "The slope is robust to these changes" (p. 13).
- O critério de fim da perda de Gupta e Schlichting (2019), tcool = tloss com RB/rRCB quase constante em rRCB ≃ 2·Rcore (Eq. 12 deles), aparece também nesta integração, com o fim da perda definido por tB = tcool = −Matm·ε/L. Na massa de transição ocorre em rRCB ≈ 1,9–2,6·Rcore e RB/rRCB ≈ 24–26 para P = 3–100 d (p. 13).
- Como RB/Rcore no fim da perda cresce com o período, a massa de transição cai mais devagar que RB ∝ T^(−1) a RB/Rcore fixo, o que deixa a inclinação deste trabalho mais rasa que −1/9 (p. 13).
- A massa de transição é a mesma para idades de 1–10 Gyr porque a perda termina em cerca de 20 Myr: a massa do envelope aos 20 Myr e aos 3 Gyr difere menos de 2%, exceto 6% em P = 3 d (p. 13–14).
- O prefator tB0(r) = 4e^(−3/2)·I(r)/(RB²·cs) iguala a Eq. 16 de Misener e Schlichting (2021), tloss,B ≈ 421·(Mcore/3M⊕)^(5/8)·(T/10³ K)^(−1)·(r/Rcore)^(1/2)·e^(RB/r) segundos, dentro de dezenas de por cento perto de r = 5·Rcore; difere em outros raios porque o r^(1/2) deles é a forma de grande raio de I(r) para massa concentrada perto do núcleo (p. 14).
- O raio de fim da perda deles (Eq. 18 deles) e o limite de taxa deste trabalho concordam, com RB/rRCB ≈ 28 para tw da ordem de 10 Myr (p. 14).
- O envelope acretado na dispersão (tcool = td, κ = 0,01 m²/kg, RCB em 0,7·R'B) concorda dentro de dezenas de por cento com X ≈ 0,02·(Mcore/M⊕)^0,8·(T/10³ K)^(−0,25)·(t/Myr)^(1/2), da Eq. 18 deles, para 1–8 M⊕ a 1.000 K. O t^(1/2) vem de L ∝ Matm^(−1) com κ constante; o t^0,4 de Lee e Chiang (2015) exige opacidade dependente da densidade (p. 14).
- Figura 10: comparação com a Eq. 27 de Misener e Schlichting (2021) em rRCB = 2·Rcore, onde os dois tratamentos ficam mais próximos, com a densidade do disco fixada como na Seção 4.1. As duas curvas crescem exponencialmente com a massa do núcleo via e^(RB/rRCB) e chegam a Xret = 0,01 em núcleos de 1,95, 4,7, 7,8 e 11,3 M⊕ (Misener e Schlichting, 2021) e 2,9, 4,9, 6,7 e 8,7 M⊕ (este trabalho), a 500, 1.000, 1.500 e 2.000 K; diferença de 4% a 1.000 K e de até 50% no conjunto. Os modelos diferem no raio inicial (fixo neles, integrado aqui) e no custo por unidade de massa (p. 14).
- Comparação com Rogers et al. (2024), caso da Seção 3.1 deles: 5 M⊕, Teq = 900 K, 0,1 AU, sem calor do núcleo, dispersão exponencial em 3 Myr, Σg,0 = 3 × 10⁴ g cm⁻² (densidade no plano médio de 4,2 × 10⁻⁴ kg m⁻³ para altura de escala cs/Ω). Eles acham frações finais de envelope de alguns por cento para τ = 10⁴–10⁶ anos, partindo de 30–50% no início da dispersão; este modelo acha alguns por cento partindo de 11%. Os dois mostram dependência fraca de τ em tempos curtos de dispersão, aumento em tempos longos e fração final quase independente da inicial. Sem o termo de entrada, o aumento com τ desaparece, então ele vem desse termo (p. 14).

### Seção 6 — Fração retida em massa do núcleo e período (p. 14–16)

Seção 6.1 (p. 14–15):
- Figura 11: história completa numa grade de massa do núcleo e período em volta de uma estrela de uma massa solar (Teq = 278,6 K·a^(−1/2), a em AU), com ρd em cada período ajustado para que um planeta de 5 M⊕ tenha X = 0,1 no estado limitado pelo resfriamento (Ginzburg et al., 2016), usado para todas as massas. Disco constante até td = 3 Myr, depois decai como e^(−(t−td)/τ) com τ = 0,3 Myr; fração lida aos 3 Gyr, depois do que não muda mais (p. 14).
- A fração retida cresce com a massa do núcleo e com o período, porque períodos curtos são mais quentes e ṀB depende exponencialmente de RB/rRCB (p. 15).
- Limiar de retenção adotado: Xret = 10⁻³. Seu contorno segue Mcore ∝ P^(−0,33) entre 8 e 100 dias (ajuste log-log à massa de transição em sete períodos), o que dá inclinação em raio de cerca de −0,08 para Rcore ∝ Mcore^(1/4), comparado a −1/9 e às inclinações observadas da Seção 3 (p. 15).
- Limiares de 10⁻⁴, 10⁻³ e 0,01 dão inclinações de −0,10, −0,08 e −0,07; o expoente de ∼0,25 de Seager et al. (2007) e a contribuição do envelope para o raio observado mudam essas inclinações só um pouco, "so the slope stays close to the observed value". O contorno de 0,01 fica dentro da validade do modelo (p. 15).
- Conta da apuração: −0,33/4 ≈ −0,08 (−0,0825).

Seção 6.2, faixa de validade e extensões (p. 15–16):
- O modelo de gás ideal com κ constante vale para envelopes com X ≳ 0,01. Para envelopes mais finos a integração chega a ΔR/Rcore ≲ 0,1 e a pressões na RCB da ordem de 10⁴ bar, onde a equação de estado e a opacidade mudam (p. 15).
- No fim da perda, a temperatura da base do planeta de referência é de cerca de 10⁴ K, onde o H₂ se dissocia e o índice adiabático se afasta de 7/5; índice constante também é usado por Ginzburg et al. (2016), Gupta e Schlichting (2019) e Misener e Schlichting (2021) (p. 16).
- Para a temperatura de referência de 1.000 K (P = 7,9 d), índices de 1,3 e 1,25 movem a massa de transição (Xret = 10⁻³) de 3,9 para 4,0 e 3,4 M⊕ e mudam Xret a massa fixa por fatores de até 4 e 10 (p. 16).
- O fim da perda em rRCB ≈ 2·Rcore vem do critério de taxa, que depende de γ só por ln tB0; a inclinação em raio entre 8 e 100 dias é −0,083, −0,096 e −0,111 para γ = 1,4, 1,3 e 1,25 (p. 16).
- Abaixo de X = 0,01 a posição absoluta dos contornos da Figura 11 é incerta, mas eles ainda mostram como a massa de transição varia com o período; o autor se concentra na inclinação (p. 16).
- Extensões: (a) Misener et al. (2025) acham que um escoamento não isotérmico é mais bem descrito por Teq/2^(1/4), o que eleva RB em cerca de 20% e, pela exponencial em ṀB, baixa a massa de transição; (b) Rogers et al. (2024) acham que uma opacidade dependente da temperatura muda a tendência com a temperatura da fração de massa final. Equação de estado e opacidade entram só por I(r), ε(r), Tb(r) e L, então envelopes mais finos e opacidade dependente da temperatura se tratam trocando essas funções, sem mudar as equações de energia e de taxa (p. 16).

### Seção 7 — Conclusões (p. 16)

- B determina se o gás está ligado, quanto custa removê-lo e como o escoamento é suprimido; os limites de energia e de taxa são duas condições sobre B (p. 16).
- Limites de energia publicados saem como limites de −B: −B → G·Mp/Rcore dá ṀE = L/(g·Rcore) (Ginzburg et al., 2018; Gupta e Schlichting, 2019); −B → G·Mp/Rout dá o custo energético de Biersteker e Schlichting (2019); B < 0 sozinho dá Béthune e Rafikov (2019) (p. 16).
- Balanço de energia (Eq. 19) + fase de acreção = um modelo analítico dependente do tempo (Eqs. 12, 13, 11, 19–21 e 22), da acreção limitada pelo resfriamento, passando por qualquer história de dispersão, até idades avançadas; contém os limites de trabalhos anteriores (Tabela 2) (p. 16).
- O tratamento do gás que volta do disco reproduz as tendências de Rogers et al. (2024); a transição no plano (Mcore, P) tem inclinação em raio próxima do valor observado (Van Eylen et al., 2018) (p. 16).
- O planeta de referência, com X = 0,1 em td, sai da dispersão em B̃ = −0,67 e X = 0,14; a perda termina onde tB = tcool, em B̃ ≈ −6 (Seção 5) (p. 16).
- Opacidade dependente da temperatura (Rogers et al., 2024) e taxas hidrodinâmicas de vento (Misener et al., 2025) estendem o modelo. A fotoevaporação (Owen e Schlichting, 2024) pode ser incluída somando a energia fornecida ao escoamento, HXUV, ao H da Eq. 5. Equação 35: HXUV = εXUV·π·RXUV²·FXUV·tw/(Matm·cp·Tdisk), com εXUV a eficiência com que o fluxo XUV FXUV absorvido no raio RXUV move o escoamento. O mesmo suprimento, Lext = εXUV·π·RXUV²·FXUV, muda a chave Ξ da Eq. 34, porque a energia disponível para o escoamento passa a ser L + Lext (p. 16).
- Nada da fotoevaporação, da opacidade variável ou do vento não isotérmico foi calculado no artigo: são extensões apontadas.

### Agradecimentos (p. 16)

- Frase exata: "During the preparation of this work, the author used Claude in order to search and verify the literature. AI was not used otherwise in the writing of this paper." Se for mencionada: o autor declara ter usado o Claude, uma ferramenta de inteligência artificial, para buscar e verificar a literatura, e que a IA não foi usada de outra forma na redação. Sem juízo de valor.
- O artigo não declara financiamento nem instituição.

### Apêndice A — Sensibilidade ao termo de Hill e ao raio sônico (p. 16–17)

- As evoluções das Seções 4–6 usam Rout = min(RB, rH), omitem o termo de Hill da Eq. 2 e põem o raio sônico em RB/2. Para RB/rH > 2 o raio sônico fica fora da esfera de Hill; teste de limite com a superfície sônica limitada a rH: Ṁ = 4π·rH²·cs·ρ(rH)·e^(−1/2), com ρ(rH) do perfil hidrostático (p. 16).
- Integração completa repetida com o termo de Hill, com o limite ("cap") e com os dois, na densidade de disco da Seção 4.1 para cada período (p. 16).
- Para Mcore ≤ 5 M⊕ o termo de Hill muda Xret em 3–9%; o limite reduz Xret em 22% em P = 3,5 d, 2% em 8,1 d e nada em 28,5 d, onde RB/2 < rH (p. 16).
- A razão depende também da massa do núcleo: os planetas de 8 M⊕, que retêm mais gás, respondem mais que os de 5 M⊕ a RB/rH parecido; em 8 M⊕ e P = 3,5 d, o termo de Hill eleva Xret por um fator de 3 e o limite o reduz em 37%, ambos acima da transição (p. 16–17).
- Em P = 3,5 d, a massa de transição (Xret = 10⁻³, por bissecção na integração completa) é 5,27 M⊕ no modelo do texto principal, 5,26 com o termo de Hill, 5,37 com o limite e 5,36 com os dois (p. 17).
- Comparação de inclinação em P = 8–100 d: massa de transição ∝ P^(−0,33), inclinação em raio −0,08, que muda menos de 0,001 com qualquer das duas mudanças (p. 17).
- Em P = 12,3 d e Mcore = 2,5, 3 e 3,5 M⊕, perto do regime de perda, o termo de Hill muda Xret em 0,4–0,8% (p. 17).
- Entradas da Tabela 3 abaixo de X ≃ 0,01 ficam fora da validade da Seção 6.2 (p. 17).
- Tabela 3 (p. 17), Xret aos 3 Gyr (texto principal / termo de Hill / limite / ambos):
  - 5 M⊕, P = 3,5 d, RB/rH = 3,7: 5,5 × 10⁻⁴ / 5,7 × 10⁻⁴ / 4,3 × 10⁻⁴ / 4,4 × 10⁻⁴
  - 5 M⊕, P = 8,1 d, RB/rH = 2,8: 3,5 × 10⁻³ / 3,7 × 10⁻³ / 3,5 × 10⁻³ / 3,6 × 10⁻³
  - 5 M⊕, P = 28,5 d, RB/rH = 1,9: 1,3 × 10⁻² / 1,4 × 10⁻² / 1,3 × 10⁻² / 1,4 × 10⁻²
  - 8 M⊕, P = 12,3 d, RB/rH = 3,4: 2,7 × 10⁻² / 3,3 × 10⁻² / 2,6 × 10⁻² / 3,2 × 10⁻²
  - 8 M⊕, P = 3,5 d, RB/rH = 5,1: 3,6 × 10⁻³ / 1,1 × 10⁻² / 2,3 × 10⁻³ / 8,5 × 10⁻³

### Referências do artigo (p. 17), como constam

Alfè, Price e Gillan 2002, Phys. Rev. B 65, 165118 · Béthune e Rafikov 2019, MNRAS 487, 2319 · Biersteker e Schlichting 2019, MNRAS 485, 4454 · Ginzburg, Schlichting e Sari 2016, ApJ 825, 29 · Ginzburg, Schlichting e Sari 2018, MNRAS 476, 759 · Gupta e Schlichting 2019, MNRAS 487, 24 · Ikoma e Hori 2012, ApJ 753, 66 · Inamdar e Schlichting 2015, MNRAS 448, 1751 · Inamdar e Schlichting 2016, ApJL 817, L13 · Kippenhahn, Weigert e Weiss 2012, Stellar Structure and Evolution, 2ª ed. (Springer) · Landau e Lifshitz 1987, Fluid Mechanics, 2ª ed. (Pergamon) · Lee e Chiang 2015, ApJ 811, 41 · Lopez e Fortney 2014, ApJ 792, 1 · Misener e Schlichting 2021, MNRAS 503, 5658 · Misener, Schulik, Schlichting e Owen 2025, ApJ 980, 152 · Modirrousta-Galian e Korenaga 2026, Icarus 444, 116827 · Owen e Schlichting 2024, MNRAS 528, 1615 · Owen e Wu 2016, ApJ 817, 107 · Parker 1958, ApJ 128, 664 · Rogers, Owen e Schlichting 2024, MNRAS 529, 2716 · Seager, Kuchner, Hier-Majumder e Militzer 2007, ApJ 669, 1279 · Tang, Fortney e Murray-Clay 2024, ApJ 976, 221 · Van Eylen, Agentoft, Lundkvist et al. 2018, MNRAS 479, 4786.

### Inconsistências e pontos de tensão internos (registrados, não resolvidos)

1. Fração de acerto da sequência analítica: resumo da v1 (e do post) "more than 99%"; resumo da v2 e corpo da v1 e da v2 "more than 99.9%". Usar 99,9% (v2).
2. Fim da perda em termos de RB/rRCB: resumo e p. 14 dão ≈ 28 (para tw da ordem de 10 Myr, comparação com Misener e Schlichting, 2021); a p. 13 dá 24–26 na massa de transição para P = 3–100 d (com tw = tcool). São contextos diferentes; não citar um como se fosse o outro.
3. Limite de taxa em B̃: −8,66 para tw = 1 Gyr (p. 3); ≈ −7 com as escalas de Misener e Schlichting (Λ ≈ 24–29; p. 4); e o planeta de referência termina a perda em B̃ ≈ −6, onde tB = tcool (p. 16). Janelas diferentes; não confundir.
4. Calibração do disco: ρd0 é ajustado para que o planeta de 5 M⊕ tenha X = 0,1 em td pela condição de acreção limitada pelo resfriamento (p. 6, 14), mas a conclusão diz que o planeta de referência "with X = 0.1 at td" sai da dispersão com X = 0,14 (p. 16), e a Figura 4 mostra o pico perto de 0,13–0,14. O artigo não explica a diferença entre o 0,1 da calibração e o 0,14 integrado.
5. Valor final de X do planeta de referência: 3,4 × 10⁻³ na Seção 4.1 (Teq = 1.000 K, P = 7,9 d); 3,5 × 10⁻³ na Tabela 3 para 5 M⊕ em P = 8,1 d. Os períodos são diferentes (7,9 e 8,1 dias); diferença pequena, provavelmente por isso, mas o artigo não comenta.
6. "Eq. 18" de Misener e Schlichting (2021) é citada na p. 14 duas vezes para coisas diferentes: o raio de fim da perda e a fórmula do envelope acretado X ≈ 0,02·(...). Pode ser erro de numeração do autor; não conferido no artigo de Misener e Schlichting.
7. Fração da perda "few percent" no termo de Hill: Seção 2 (p. 3) diz "only a few percent"; o Apêndice A dá 3–9% (até 5 M⊕) e fator 3 em 8 M⊕ a 3,5 d (acima da transição). Coerente se lido com as ressalvas de massa; não generalizar "poucos por cento" para 8 M⊕.
8. Post do Astrobiology.com: perdeu o "M" das massas ("5⊕ planet", "1-8⊕") e reproduz o resumo da v1 (99%) e o Comments da v1.

---

## 3. Citações possíveis (originais em inglês, com página)

Todas são do autor único; na reportagem, "escreve Inamdar" ou "escreve o autor" (o "we" do artigo é convenção).

1. "When a protoplanetary disk disperses, a planet's H/He envelope loses its confining pressure." (p. 1)
2. "Whether the envelope is then lost depends on whether the gas is bound, whether enough energy is available to unbind it, and whether it can escape in the time available." (p. 1)
3. "Gas is lost only if the core's heat can make B positive and the Parker-type outflow can empty the envelope before the planet cools." (p. 1)
4. "Here we propose using the Bernoulli number B as an integrated retention criterion that connects the energy limit to the quantity that sets whether gas is bound." (p. 1)
5. "Unbinding a unit mass requires raising B to zero." (p. 3)
6. "Because Λ depends only on the logarithm of tB0, the choice of radius matters little." (p. 3)
7. "For tw = 1 Gyr, the evolutionary paths of Fig. 1 lie far above the energy limit (H ≫ −B̃) except for the lowest masses and largest envelopes, so the rate limit, here B̃* = −8.66, sets the outcome for most planets." (p. 3)
8. "At the rate limit, loss requires X ≲ 7% (η = 1), comparable to the 5% split between self-regulating and core-dominated envelopes of S. Ginzburg et al. (2018)." (p. 4)
9. "Mini-Neptunes (several percent; E. D. Lopez & J. J. Fortney 2014) lie near or above this bound, and super-Earths with thin residual envelopes (W. Misener & H. E. Schlichting 2021) lie far below it, retained because they have contracted to the left of the rate limit." (p. 4)
10. "As a planet loses mass it contracts, −B̃ grows, and both the cost of the next unit of mass and the time to remove it change." (p. 9)
11. "Time has dropped out, and tw enters only through the end point, since tB = tB0(rRCB) e^(RB/rRCB) grows exponentially as the envelope contracts." (p. 9)
12. "The energy stage alone or the rate stage alone reaches only about 70–90% at 4–8 M⊕, so both are needed." (p. 10)
13. "Along the path Matm falls and tB rises, so an energy-limited start usually becomes rate limited." (p. 10)
14. "The slope is robust to these changes." (p. 13)
15. "The transition mass is the same for ages of 1–10 Gyr because loss ends within about 20 Myr." (p. 13–14)
16. "It rises with core mass and period because shorter periods are hotter and ṀB depends exponentially on RB/rRCB." (p. 15)
17. "Below X = 0.01 the absolute location of the contours of Fig. 11 is uncertain, but they still show how the transition core mass varies with period, and we focus on that slope." (p. 16)
18. "The Bernoulli number B determines whether gas is bound, what it costs to remove, and how the outflow is suppressed, so the energy and rate limits are two conditions on B." (p. 16)
19. "Photoevaporation (J. E. Owen & H. E. Schlichting 2024) can be accommodated by adding the energy supplied to the outflow, HXUV, to H in Eq. (5)." (p. 16)
20. "Without the inflow term the rise with τ disappears, so it follows from the inflow term." (p. 14)

---

## 4. Ressalvas e limitações declaradas pela própria fonte

- Estudo teórico: critério analítico e integração numérica de um modelo; não observa nenhum planeta. Os únicos números observacionais são citados de outros trabalhos (inclinação de Van Eylen et al., 2018; faixas de envelope de Lopez e Fortney, 2014).
- Hipóteses do modelo (p. 8): simetria esférica, sem reciclagem 3D; gás ideal e opacidade constante (κ = 0,01 m²/kg); camada isotérmica sem massa acima da RCB; vento de Parker isotérmico com fator e^(3/2) e ponto sônico em RB/2; sem aquecimento externo (Lext = 0, E∞ = 0) depois da dispersão; sem termo de Hill no número de Bernoulli das Seções 4–6; autogravidade do envelope desprezada (erro em g da ordem de X).
- Validade (p. 15–16): vale para X ≳ 0,01; para envelopes mais finos, pressões na RCB de ~10⁴ bar, onde equação de estado e opacidade mudam; base do planeta de referência a ~10⁴ K no fim da perda, onde o H₂ se dissocia e γ se afasta de 7/5. Abaixo de X = 0,01, a posição absoluta dos contornos da Figura 11 é incerta; o autor confia na inclinação. O limiar de retenção adotado, Xret = 10⁻³, está abaixo dessa validade (o contorno de 0,01, dentro dela, dá inclinação −0,07).
- Sensibilidade ao índice adiabático (p. 16): γ = 1,3 e 1,25 mudam Xret a massa fixa por fatores de até 4 e 10 e a inclinação para −0,096 e −0,111.
- Termo de Hill e raio sônico (Apêndice A): efeitos de poucos por cento até 22% para até 5 M⊕; fator 3 e −37% para 8 M⊕ a 3,5 d.
- A história do disco (td = 3 Myr, τ = 0,3 Myr, ρd0 calibrado para X = 0,1) é escolha do modelo, não medida.
- Tabela 1: "Entries reflect our reading of each paper" (leitura do autor sobre os trabalhos anteriores).
- Os limites anteriores como "casos particulares" (Tabela 2) e a correção a Gupta e Schlichting (2019) são afirmações do autor, não consenso; a correção não foi revisada por pares.
- Fotoevaporação, opacidade dependente da temperatura e vento não isotérmico: só apontados como extensões, não calculados.
- Preprint de autor único, sem revisão por pares; v2 acrescentou apêndice e esclarecimentos.

---

## 5. Mapa de contexto

Antecedentes que a fonte cita (autor e ano conforme a lista de referências):
- Parker (1958): teoria do vento transônico (passa da velocidade do som num ponto sônico).
- Ikoma e Hori (2012): acreção e perda de envelope durante a dispersão do disco; envelope isotérmico hidrostático que acompanha a densidade do disco; o calor do núcleo empurra a RCB.
- Lopez e Fortney (2014): mini-Netunos com envelopes de "vários por cento".
- Inamdar e Schlichting (2015, 2016): envelopes ancorados no disco; calor específico do núcleo. São trabalhos anteriores do próprio autor com H. E. Schlichting (nada além disso como biografia).
- Owen e Wu (2016): perda rápida logo depois da dispersão ("boil-off"), vento isotérmico aquecido pela estrela.
- Ginzburg, Schlichting e Sari (2016, 2018): limite de energia; acreção limitada pelo resfriamento; perda movida pelo calor do núcleo; critério Mcore/M⊕ ≳ 6,3·(T/10³ K)^(4/3); divisão de 5% entre envelopes autorregulados e dominados pelo núcleo.
- Seager et al. (2007): relação massa–raio de planetas sólidos (expoente ∼0,25).
- Van Eylen et al. (2018): inclinação observada do vale de raios, −0,09 (+0,02/−0,04).
- Gupta e Schlichting (2019): perda movida pelo calor do núcleo e o vale de raios; inclinação −1/9; alvo da crítica sobre a linearização do potencial.
- Biersteker e Schlichting (2019): perda depois de impactos gigantes.
- Béthune e Rafikov (2019): teste de sinal do número de Bernoulli em envelopes isotérmicos; simulações 3D com reciclagem; B = 0 em RB/5.
- Misener e Schlichting (2021): Ṁ = min(ṀL, ṀB); raio de fim da perda; envelopes residuais finos de super-Terras.
- Lee e Chiang (2015): acreção com expoente t^0,4 (opacidade dependente da densidade).
- Tang, Fortney e Murray-Clay (2024): constante de Bernoulli de envelope adiabático como custo de remover massa; boil-off inicial.
- Rogers, Owen e Schlichting (2024): acreção, dispersão e boil-off com código de evolução estelar; opacidade dependente da temperatura.
- Owen e Schlichting (2024): fronteira com a fotoevaporação.
- Misener, Schulik, Schlichting e Owen (2025): taxas hidrodinâmicas; escoamento não isotérmico (Teq/2^(1/4)).
- Modirrousta-Galian e Korenaga (2026): impactos gigantes.

Estado da área (segundo a fonte): dois limites "padrão" (energia e taxa) usados separadamente ou combinados por um mínimo; o artigo propõe que ambos são condições sobre a mesma grandeza (B) e que o modelo unificado contém os anteriores como limites.

Implicações e próximos passos apontados pela fonte: a inclinação da transição em raio (≈ −0,08) é próxima da observada; a massa de transição não muda entre 1 e 10 Gyr porque a perda termina em ~20 Myr; extensões com vento hidrodinâmico não isotérmico (baixaria a massa de transição), opacidade dependente da temperatura, equações de estado para envelopes finos e fotoevaporação (termo HXUV).

CONTEXTO externo (não está no artigo; usar só com a ressalva indicada):
- O vale de raios foi identificado como uma escassez de planetas entre cerca de 1,5 e 2 raios terrestres por Fulton et al. (2017), com dados do levantamento California-Kepler Survey sobre planetas do telescópio Kepler. CONTEXTO, conhecimento consolidado; a posição do vale não está no artigo e a referência não foi conferida em documento nesta apuração. Se a reportagem citar a posição, citar Fulton et al. (2017) e tratar como contexto.
- Duas explicações principais concorrem para o vale: a fotoevaporação pela radiação ultravioleta e de raios X da estrela jovem (Owen e Wu, 2013 e 2017; Lopez e Fortney, 2013) e a perda movida pelo calor do núcleo (Ginzburg et al., 2016, 2018; Gupta e Schlichting, 2019). CONTEXTO consolidado; as referências de Owen e Wu 2013/2017 e Lopez e Fortney 2013 não estão no artigo.
- O telescópio espacial Kepler, da NASA, foi lançado em março de 2009. CONTEXTO consolidado.
- O Sistema Solar não tem planeta entre o tamanho da Terra (1 raio terrestre) e o de Netuno (cerca de 3,9 raios terrestres). CONTEXTO consolidado.
- O artigo NÃO dá a frequência de super-Terras e mini-Netunos: não afirmar que são os planetas mais comuns sem fonte conferida.

---

## 6. Lacunas para o leitor leigo

Para cada conceito: FONTE = o que o artigo diz; CONTEXTO = explicação de conhecimento consolidado.

- Super-Terra e mini-Netuno (também chamados de subnetunos). FONTE: super-Terras com envelopes residuais finos (≲ 10⁻³ da massa do núcleo, na Figura 2); mini-Netunos com envelopes de "vários por cento" (Lopez e Fortney, 2014). CONTEXTO: os dois termos designam planetas maiores que a Terra e menores que Netuno; a super-Terra é essencialmente rochosa, no máximo com um véu de gás; o mini-Netuno tem um núcleo sólido envolto num envelope de hidrogênio e hélio que, mesmo com alguns por cento da massa, infla muito o raio. Nas matérias irmãs da edição: "mini-Netunos, também chamados de subnetunos", "super-Terras", "vale de raios".
- Vale de raios. FONTE: o artigo trata só da inclinação da fronteira com o período (−0,09 observada; −0,11 no limite estático; cerca de −0,08 no modelo completo). CONTEXTO: na distribuição de raios dos planetas pequenos e próximos de suas estrelas há poucos planetas entre as duas populações; a fronteira se desloca para raios menores em órbitas mais longas. Posição em raios terrestres: ver contexto da seção 5 (Fulton et al., 2017), não do artigo.
- Disco protoplanetário e sua dispersão. FONTE: o disco entra no modelo pela densidade no planeta, constante até td = 3 Myr e decaindo depois com τ = 0,3 Myr (escolhas do modelo). CONTEXTO: disco de gás e poeira que envolve uma estrela recém-nascida, matéria-prima dos planetas; observações indicam que o gás desaparece em poucos milhões de anos, em geral menos de dez (estatística de discos em aglomerados jovens; referência clássica Haisch, Lada e Lada, 2001, não conferida nesta apuração).
- Envelope de H/He e fração de massa X. FONTE: X = Matm/Mcore. CONTEXTO: o envelope é a atmosfera primordial capturada do disco, quase só hidrogênio e hélio, como a composição do gás do disco. Para comparar: a atmosfera da Terra tem massa de cerca de 5 × 10¹⁸ kg, menos de um milionésimo da massa do planeta (cerca de 6 × 10²⁴ kg); um envelope de X = 10⁻³ já é cerca de mil vezes mais pesado, em proporção. Conta da apuração (se usada, em terceira pessoa): o envelope final do planeta de referência, 3,4 × 10⁻³ de 5 massas terrestres, é cerca de 10²³ kg, perto de 20 mil vezes a massa da atmosfera terrestre.
- Fração retida χ. FONTE: χ = Xret/X0, a fração do envelope inicial (no início da dispersão) que sobra aos 3 Gyr; perda "significativa" quando χ < 0,1.
- Número de Bernoulli. FONTE: B = cp·T − G·Mp/r, constante ao longo de uma adiabática hidrostática; B < 0 = gás ligado; para escapar, alguém tem de fornecer energia que leve B a zero; B̃ = B/(cp·Tdisk). CONTEXTO: na mecânica de fluidos, a soma de energia térmica disponível (entalpia), energia cinética e energia potencial por unidade de massa que se conserva ao longo de um escoamento estacionário sem atrito; leva o nome de Daniel Bernoulli, que publicou a Hydrodynamica em 1738. Aqui funciona como um saldo: energia térmica a favor, gravidade contra.
- Entalpia e calor específico cp. CONTEXTO: entalpia por unidade de massa é cp·T para um gás ideal, a energia térmica mais o trabalho que o gás pode fazer ao se expandir; cp é a energia para aquecer 1 kg em 1 kelvin a pressão constante.
- Equilíbrio hidrostático e adiabática. CONTEXTO: equilíbrio hidrostático é o empate entre o peso de cada camada e a pressão do gás embaixo dela, como numa coluna de ar parada. Adiabática é a relação entre pressão e temperatura de um gás que se expande ou comprime sem trocar calor; na parte convectiva do envelope, bolhas sobem e descem tão depressa que seguem essa relação. γ = 7/5 é o valor de um gás diatômico como o H₂ a temperaturas moderadas; ∇ad = (γ − 1)/γ = 2/7.
- Fronteira radiativo-convectiva (RCB). FONTE: abaixo, envelope adiabático (convectivo); acima, camada isotérmica à temperatura do disco (ou de equilíbrio). CONTEXTO: embaixo, o calor sobe pelo movimento do gás, como água fervendo; em cima, o gás fica parado e o calor atravessa como radiação, e a temperatura fica quase constante.
- Raio de Bondi. FONTE: RB = G·Mp/(R·Tdisk), onde a energia térmica do gás iguala a gravitacional. CONTEXTO: além desse raio, o gás está quente demais para ser segurado pela gravidade do planeta; dentro, é preso; o conceito vem da teoria de acreção de Hermann Bondi (1952). Conta da apuração, aproximada: para 5 M⊕ a 1.000 K, RB ≈ 5,6 × 10⁸ m, cerca de 59 raios do núcleo, o que bate com RB/rH ≈ 2,8 na Tabela 3 e rH ≈ 21·Rcore.
- Raio de Hill. FONTE: rH = a·(Mp/3M*)^(1/3); ≈ 21 raios do núcleo para o planeta de referência. CONTEXTO: região em volta do planeta onde a gravidade dele domina sobre a maré da estrela; fora dela, o gás passa a orbitar a estrela. Leva o nome do astrônomo americano George William Hill.
- Vento de Parker e ponto sônico. FONTE: escoamento que começa subsônico perto da RCB, passa pela velocidade do som em Rs = RB/2 e escapa; fluxo suprimido por exp(−RB/rRCB) (Eq. 7). CONTEXTO: modelo de E. N. Parker (1958) para um gás quente que se acelera até ultrapassar a velocidade do som; esse trabalho de Parker é conhecido por prever o vento solar, ligação que é contexto externo, NÃO confirmada documentalmente nesta apuração (o artigo não a menciona): só usar se conferida. Para o leitor: o gás que escapa é como água transbordando de um vale; quanto mais fundo o vale (maior RB/rRCB), exponencialmente menos gás chega à borda.
- Supressão exponencial. FONTE: tB = tB0·e^(RB/rRCB). Conta da apuração: cada unidade a mais em RB/rRCB multiplica o tempo de perda por e ≈ 2,7; de 24 para 28, por cerca de 55.
- Limite de energia e limite de taxa. FONTE: energia — o calor do núcleo e a luminosidade do envelope têm de bastar para levar B a zero (B̃ + H > 0); teto do calor do núcleo Xres (Eq. 6). Taxa — o vento tem de esvaziar o envelope antes de o planeta esfriar e se contrair (B̃ > B̃*). Cruzam em H* = 8,66 (1 Gyr).
- Parâmetro de aquecimento H. FONTE: energia entregue por unidade de massa do envelope dentro da janela tw, em unidades de cp·Tdisk; H = L·tw/(Matm·cp·Tdisk).
- Janela de tempo tw e Λ. FONTE: tw é o tempo de resfriamento e contração depois da dispersão, limitado pela idade e encurtado pelo atraso do disco; Λ = ln(tw/tB0) (33,8 para 1 Gyr).
- Perda movida pelo calor do núcleo ("core-powered mass loss") e boil-off. FONTE: o núcleo guarda calor (ccore = 1.000 J/(kg·K)) e o libera; boil-off = perda rápida logo depois da dispersão (Owen e Wu, 2016; Tang et al., 2024; Rogers et al., 2024). CONTEXTO: o núcleo quente, ainda aquecido pela formação, funciona como uma bolsa térmica que continua empurrando energia para o envelope por milhões a bilhões de anos.
- Fotoevaporação. FONTE: pode ser acrescentada como HXUV (Eq. 35); não foi calculada. CONTEXTO: perda de gás aquecido pela radiação ultravioleta extrema e de raios X da estrela, intensa nas primeiras centenas de milhões de anos.
- Temperatura de equilíbrio. FONTE: Teq = 278,6 K·(a/AU)^(−1/2) em volta de uma estrela como o Sol; 1.000 K ↔ P = 7,9 d (a ≈ 0,08 AU). CONTEXTO: temperatura que um corpo teria equilibrando a luz absorvida da estrela com a radiação que emite (aqui sem refletividade); não é temperatura de superfície nem do interior. Conta da apuração: (278,6/1.000)² ≈ 0,078 AU ≈ 11,6 milhões de km, cerca de um quinto da distância média de Mercúrio ao Sol (0,39 AU, contexto consolidado). O gás do disco tem a mesma temperatura no modelo (Tdisk = Teq).
- Opacidade κ. CONTEXTO: medida de quanto o gás bloqueia a radiação; opacidade maior faz o envelope esfriar mais devagar. FONTE: κ constante de 0,01 m²/kg.
- Unidades. Gyr = bilhão de anos; Myr = milhão de anos; M⊕ = massa terrestre (na postagem curta, escrever "massas terrestres", sem o símbolo); R⊕ = raio terrestre; AU = unidade astronômica (distância média Terra–Sol, cerca de 150 milhões de km, CONTEXTO consolidado); bar = unidade de pressão (pressão atmosférica ao nível do mar ≈ 1 bar; 10⁴ bar = dez mil vezes).

---

## 7. Analogias e cenas de abertura

Analogias (fiéis à física):
1. Saldo de energia: o número de Bernoulli é um extrato bancário do gás. A gravidade é a dívida; o calor, o crédito. Gás com saldo negativo está preso; para sair, alguém (o calor do núcleo) precisa quitar a dívida até o saldo chegar a zero. O limite de energia pergunta se há dinheiro suficiente; o limite de taxa pergunta se dá tempo de sacar antes de a agência fechar (o planeta esfria e se contrai, e o "caixa" — o vento — fica exponencialmente mais lento).
2. Tampa da panela de pressão: enquanto o disco existe, sua pressão é uma tampa sobre o envelope; quando o disco se dissipa em centenas de milhares de anos, a tampa sai, e o gás quente começa a escapar. Mas o vapor só continua saindo se o fogo (o calor do núcleo) seguir aceso e se a válvula (o ponto sônico) estiver aberta o bastante; com o fogo baixo e a panela esfriando, a saída praticamente para.
3. Duas fechaduras numa porta: o gás só sai se as duas destrancarem ao mesmo tempo, a de energia e a de tempo. O mapa de regimes mostra onde cada fechadura emperra; o cruzamento (H* = 8,66) é onde as duas emperram juntas.
4. Escalada de um vale que fica mais fundo: a supressão exponencial do vento é como um poço cuja profundidade cresce a cada metro que o planeta encolhe; cada unidade a mais em RB/rRCB multiplica por cerca de 2,7 o tempo para o gás chegar à borda (conta da apuração).
5. Bolsa de água quente: o núcleo rochoso, aquecido na formação, guarda calor como uma bolsa térmica e o devolve devagar; o teto Xres diz quanto envelope esse calor guardado, sozinho, consegue expulsar (no máximo cerca de 7% da massa do núcleo, para o planeta de referência).

Cenas de abertura:
1. Uma estrela de 3 milhões de anos, parecida com o Sol jovem; a menos de 12 milhões de quilômetros dela, um núcleo rochoso de cinco massas terrestres completa uma volta a cada 7,9 dias, embrulhado num envelope de hidrogênio e hélio que pesa cerca de um décimo dele. Em algumas centenas de milhares de anos o disco de gás em volta se esvai, a pressão que segurava o envelope desaparece e começa uma corrida: o gás tenta fugir enquanto o planeta esfria e se encolhe. No modelo de Inamdar, essa corrida está praticamente decidida em cerca de 20 milhões de anos.
2. O censo dos planetas pequenos: quando se coloca num histograma o tamanho de milhares de planetas descobertos em volta de outras estrelas, aparecem dois morros e um vale no meio; no Sistema Solar não há nenhum planeta entre a Terra e Netuno, mas lá fora esse é o intervalo mais povoado do catálogo de planetas pequenos e próximos (CUIDADO: não afirmar frequência sem fonte; usar só a imagem dos dois morros e do vale, contexto Fulton et al., 2017). A pergunta é por que uns ficaram com gás e outros viraram rocha nua.
3. Um saldo que decide destinos: um único número, calculado com a temperatura do gás e a gravidade do planeta, funciona como termômetro do destino da atmosfera. Abrir com a ideia de que a física de uma garrafa de refrigerante aberta (o gás preso que escapa quando a pressão de fora cai) também decide se um mundo distante será um mini-Netuno ou uma super-Terra.

---

## 8. Inventário visual

Onze figuras, todas no corpo do artigo (o Apêndice A só tem a Tabela 3). Tabelas 1, 2 e 3 e o Algoritmo 1 não são figuras. A imagem de destaque do post do Astrobiology.com é uma cópia recortada da Figura 5 e não entra.

- Figure 1 (p. 4): "Figure 1. Regime map in the Bernoulli number B̃ and heating parameter H for rH → ∞. Loss continues (orange) only where the energy limit (black line) and the rate limit (dark orange dashed line) are both satisfied, and ends (blue) below the energy limit or left of the rate limit. Gray line: B = 0 at RB/5 in the simulations of W. Béthune & R. R. Rafikov (2019). Each curve follows a planet with Tdisk = 1000 K and tw = 1 Gyr as the RCB radius varies, for Mcore = 2, 5, and 10 M⊕ (color) and X = 0.01, 0.03, and 0.1 (solid, dashed, dotted). The rate limit is for Λ = 33.8; dotted lines show tw = 1 Myr (Λ = 25.8) and 3 Gyr (Λ = 35.1)."
- Figure 2 (p. 5): "Figure 2. Retention map for Mcore = 5 M⊕ and Tdisk = 1000 K in the envelope mass fraction X and B̃. Shading is for tw = 1 Gyr (orange lost, blue retained). Curves show the energy limit for three windows, the dotted curve the core-heat cap (Eq. 6, η = 1), and the dashed lines the rate limits; hatched bands show observed envelope ranges."
- Figure 3 (p. 5): "Figure 3. Bare-core limit (rRCB = Rcore, black) and edge of retained envelopes with X = 10⁻³, 0.01, and 0.1 against orbital period for Tdisk = Teq, tw = 1 Gyr, and Rcore ∝ Mcore^(1/4). Dashed: the valley of V. Van Eylen et al. (2018)."
- Figure 4 (p. 6): "Figure 4. Disk density history (left) and envelope mass fraction (right) for exponential and sigmoidal dispersal, for a 5 M⊕ core at Teq = 1000 K with td = 3 Myr and τ = 0.3 Myr."
- Figure 5 (p. 11): "Figure 5. Retained fraction at 3 Gyr against B̃ and envelope mass fraction at the onset of dispersal, for Mcore = 1, 2, 4, 5 (fiducial), and 8 M⊕ at Tdisk = 1000 K. Color and gray contours (0.1, 0.5, 0.9) come from integrating Eq. (28) on a 110 × 100 grid. The solid black curve is the analytic energy limit Xmin = min(Xcrit, Xres), and the dashed orange line the rate limit of Eq. (29) for tw = 3 Gyr (below the core surface at 1 and 2 M⊕). Hatching: χ < 0.1 from the analytic sequence (Eqs. 23, 32, and 34), so its edge is the analytic χ = 0.1 contour."
- Figure 6 (p. 11): "Figure 6. As Fig. 5, with evolutionary paths from the full time-dependent integration for 18 starting states per core mass. Circles mark the start, colored by the outcome of the analytic sequence (Eqs. 23, 32, and 34; orange lost, blue retained), and diamonds the end, colored by the simulated outcome (χ < 0.1 lost). All starts the sequence predicts lost lie inside the hatched region, none predicted retained do, and the sequence matches the simulated outcome for every evolutionary path. The paths start at the onset of dispersal with instantaneous disk removal."
- Figure 7 (p. 12): "Figure 7. As Fig. 5, with the heating parameter H of Eq. (24) for tw = 3 Gyr in place of X. The solid black line is the energy limit H = −B̃ and the dashed orange vertical line the rate limit B̃ = B̃*, crossing at H* as in Fig. 1. The colors show the retained fraction after integrating along the contraction path to 3 Gyr, whereas Fig. 1 marks where loss can occur at one instant (B̃ + H > 0 and B̃ > B̃*), so the hatched region of significant loss lies inside the region where loss is possible. The white region at low H is X > 0.3, beyond the grid."
- Figure 8 (p. 12): "Figure 8. As Fig. 7, with the evolutionary paths, starts, and ends of Fig. 6 mapped through Eq. (24). As a planet contracts, B̃ falls and the path moves left. Planets that lose their envelope see H ∝ Matm⁻² grow and leave through the top. Retained planets end below the energy limit or left of the rate limit, the regions of Fig. 1 where loss ends. H* marks the crossing of the two limits in the 5 M⊕ panel."
- Figure 9 (p. 14): "Figure 9. Retained fraction χ at 3 Gyr against core mass at P ≈ 10 d from Eqs. (3)–(8) of A. Gupta & H. E. Schlichting (2019), changing one element at a time (cumulatively): their equations; the exact potential; X from Eq. (24) of S. Ginzburg et al. (2016); constant opacity. The dashed line is the 50% retention defining the transition core mass."
- Figure 10 (p. 15): "Figure 10. Retained envelope fraction Xret against core mass at four equilibrium temperatures. Solid: this work (full history). Dotted: this work where X < 0.01 (Sec. 6.2). Dashed: Eq. (27) of W. Misener & H. E. Schlichting (2021)."
- Figure 11 (p. 15): "Figure 11. Envelope mass fraction Xret = Matm/Mcore retained at 3 Gyr from the full history (td = 3 Myr, τ = 0.3 Myr). Contours: Xret = 10⁻³ (solid), 10⁻⁴ (dashed), and 0.01 (dotted; Sec. 6.2)."

Leituras de gráfico (aproximadas; se usadas, ir às pendências): na Figura 3, a linha do vale de Van Eylen et al. (2018) passa perto de 2,3 raios terrestres em 1 dia e de 1,6 em 100 dias, e a borda X = 10⁻³ fica colada ao limite do núcleo nu (de ~1,6 a ~0,95 raio terrestre entre 1 e 100 dias); na Figura 4, o pico do envelope fica perto de 0,13–0,14 em 3 Myr; na Figura 9, a curva "GS19 as written" cruza 50% perto de 6 massas terrestres, e as demais não chegam a 50% até 10 massas terrestres; na Figura 11, o contorno de 10⁻³ cai de cerca de 10 massas terrestres em 1 dia para cerca de 1,7 em 100 dias.
