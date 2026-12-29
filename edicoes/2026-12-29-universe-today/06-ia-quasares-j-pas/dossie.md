# Dossiê: inteligência artificial separa quasares distantes no levantamento J-PAS

Fonte principal (ARTIGO): López-Cano et al. (2026), The Astrophysical Journal 1008, 189, 16 páginas, lido na íntegra, com os apêndices A, B e C. "p. N" é a página do PDF.
Fonte de apoio (FAPESP): José Tadeu Arantes, Agência FAPESP. Original em português de 24 de novembro de 2026: https://agencia.fapesp.br/inteligencia-artificial-aprimora-identificacao-de-estrelas-galaxias-e-quasares/59671. Versão em inglês: https://agencia.fapesp.br/artificial-intelligence-improves-the-identification-of-stars-galaxies-and-quasars/59713.
Pauta: post de Laurence Tognetti no Universe Today, 13 de dezembro de 2026.

## 1. Fato central

Uma equipe internacional liderada por pesquisadores da Universidade de São Paulo mostrou, em artigo publicado em 2 de setembro de 2026 na The Astrophysical Journal, que uma rede neural treinada primeiro com simulações (cerca de 1,5 milhão de fontes simuladas) e depois reajustada com 15.597 objetos reais do levantamento J-PAS, dos quais só 242 quasares distantes, separa estrelas, galáxias e quasares melhor do que redes treinadas só com simulações ou só com dados reais, com o maior ganho nos quasares distantes. Importa porque listas de candidatos mais limpas poupam tempo dos telescópios que fazem espectroscopia.

**Natureza do trabalho:** método de classificação testado em objetos cuja identidade já era conhecida pelos espectros do DESI. NÃO é descoberta de quasares novos.

## 2. Inventário de dados, na ordem do artigo

### Registro e autoria (p. 1)
- Título: "J-PAS: Semisupervised Sim-to-Obs Transfer for Robust Star–Galaxy–Quasar Classification".
- The Astrophysical Journal, 1008:189 (16 p.), edição de 10 de setembro de 2026. Recebido em 10 de março de 2026; revisado em 11 de julho; aceito em 22 de julho; publicado em 2 de setembro de 2026.
- Licença Creative Commons Attribution 4.0 (CC BY 4.0), acesso aberto.
- 31 autores. Primeiro: Daniel López-Cano (Departamento de Física Matemática do Instituto de Física da USP e FAPESP). Segundo: L. Raul Abramo (IF-USP). Terceira assinatura: L. Nakazono (Observatório Nacional, Rio de Janeiro).
- Brasil nas afiliações: IF-USP, FAPESP, Observatório Nacional (Nakazono, Jailson Alcaniz, Saulo Carneiro, Simone Daflon, Renato Dupke, Fernando Roig) e IAG-USP (Claudia Mendes de Oliveira, Laerte Sodré Jr.). São dez autores com afiliação brasileira (conta feita na lista da p. 1).
- Outros países: Espanha (UPC, IAA-CSIC, IFAE, CEFCA, DIPC, IAC, Universidad de La Laguna), França (Aix Marseille Univ, CNRS, CNES, LAM), China (National Astronomical Observatory of China) e Estados Unidos (Instruments4).

### Resumo (p. 1)
- Problema: *domain shift*, a diferença entre dados simulados e observados, faz modelos treinados num domínio renderem menos no outro.
- Método: *semisupervised domain adaptation* (SSDA). Quatro classes: quasares de alto desvio, quasares de baixo desvio, galáxias e estrelas.
- Nos dados reais de teste: F1 macro 0,83 e taxa de verdadeiros positivos (completude) 0,90 para a SSDA; 0,79/0,85 para o modelo só com dados reais; 0,73/0,87 para o modelo só com simulações.
- Quasares de alto desvio: F1 = 0,68, contra 0,54 (só dados reais) e 0,40 (só simulações).

### 1. Introdução (p. 1 a 3)
- Levantamentos citados como exemplo: DESI, Euclid, LSST, WEAVE e J-PAS; observam regiões sobrepostas com filtros, profundidades e calibrações diferentes.
- J-PAS: levantamento multibanda de campo largo em andamento, "quasi-spectroscopic photometry over several thousands of square degrees" (p. 2).
- Filtros: 54 filtros estreitos contíguos, mais dois de banda média e um de banda larga (p. 2).
- Dados usados: J-PAS Early Data Release (EDR) e DESI EDR, ambos públicos (p. 2, 3).
- O vetor de fluxos de um objeto nos filtros é chamado de *J-spectrum* (p. 2).
- Falsos positivos "translate into wasted fibers and a reduced science yield" (p. 2 e 3).
- Métodos clássicos (cortes de cor, ajuste de modelos) funcionam em fontes brilhantes e bem separadas e pioram nas fracas, raras e ambíguas (p. 3).
- Código, configurações e gráficos públicos no GitHub: daniellopezcano/JPAS_Domain_Adaptation (p. 3, 7, 11).

### 2. Dados (p. 3 a 6)
- Quatro classes: QSO_high (z ≥ 2,1), QSO_low (z < 2,1), GALAXY, STAR (p. 3, 5).
- Como se faz a simulação (p. 3, 4): cada espectro REAL do DESI é passado pelas curvas de transmissão dos filtros do J-PAS, gerando 54 medidas estreitas; os dois filtros médios das bordas são excluídos porque o DESI não cobre bem essas faixas; o brilho é normalizado; soma-se ruído ancorado nas incertezas medidas no J-PAS. Procedimento de Queiroz et al. (2023), com espectros do DESI no lugar dos do Sloan Digital Sky Survey.
- Todos os experimentos usam 55 bandas: 54 estreitas mais a banda i (p. 3), somadas a um indicador de forma (Tractor), que separa fontes pontuais de extensas (p. 4, 5).
- Simulações: 1.505.722 fontes únicas (p. 4). Por classe (caixas da figura da p. 5): 26.767 quasares distantes, 59.335 quasares próximos, 1.067.357 galáxias, 352.263 estrelas.
- Dados reais: 52.020 objetos antes dos cortes, 52.016 depois, 51.991 nas divisões (25 galáxias sem par simulado saíram) (p. 4).
- Dados reais por classe (p. 4, 5): 746 quasares distantes, 1.903 quasares próximos, 37.061 galáxias, 12.306 estrelas.
- QSO_high é só cerca de 1,4% a 1,8% dos objetos (p. 4, 6).
- Fluxos medidos em abertura de 3 segundos de arco (p. 4). Associação J-PAS com DESI: vizinho mais próximo num raio de 1 segundo de arco (p. 6).

Tabela 1 (p. 4):

| Conjunto | Divisão | QSO_high | QSO_low | GALAXY | STAR | Total |
|---|---|---|---|---|---|---|
| Simulações | treino 70% | 56.480 | 125.682 | 2.214.811 | 748.200 | 3.145.173 |
| Simulações | validação 15% | 11.819 | 26.977 | 474.743 | 160.274 | 673.813 |
| Simulações | teste 15% | 11.736 | 26.724 | 476.093 | 159.552 | 674.105 |
| J-PAS real | treino 30% | 242 | 560 | 11.076 | 3.719 | 15.597 |
| J-PAS real | validação 30% | 222 | 560 | 11.121 | 3.694 | 15.597 |
| J-PAS real | teste 40% | 282 | 783 | 14.839 | 4.893 | 20.797 |

- Atenção: nas simulações, os totais da tabela são AMOSTRAS; cada fonte única entra com várias realizações de ruído (nota da Tabela 1). "1,5 milhão" são as fontes únicas.
- Métricas calculadas só em fontes com magnitude r ≤ 22,5: o teste real cai de 20.797 para 14.777 objetos (p. 4, 6, 7).
- Limpeza das simulações: retiradas 1.041 linhas sem nenhum valor e 609 com valores sentinela; interpolação em cerca de 1,18% (p. 5).
- Por que z = 2,1: limite operacional, a partir do qual a floresta de Lyman-alfa (aquém de 1216 Å) entra na janela óptica observável do solo com extensão útil para cosmologia. "Does not mark a sharp physical transition" (p. 5).
- Contra vazamento: um mesmo objeto nunca aparece no treino e no teste em versões diferentes (simulada e real) (p. 6).

### 3. Métodos (p. 6, 7)
- Rede com duas partes, ambas perceptrons multicamadas: o codificador (*encoder*), que transforma as medidas em representação interna, e a cabeça (*head*), que decide a classe.
- Função de perda balanceada: errar uma classe rara pesa mais (p. 6).
- Três treinos: (i) só simulações, aplicado direto ao céu real (*zero-shot*); (ii) SSDA: parte da rede (i), CONGELA a cabeça (fronteiras de decisão) e retreina só o codificador com os 15.597 objetos reais; (iii) só dados reais, do zero (p. 6, 7).
- São quatro avaliações: as três no J-PAS real e uma de referência, (i) testada nas próprias simulações.
- 200 configurações testadas por regime; 2.500 épocas por treino (p. 7, 12).

### 4. Resultados (p. 7 a 10)
Tabela 2 (p. 9), médias globais no teste:

| Medida | Só dados reais | Simulação em simulação | Simulação no céu real | Combinado (SSDA) |
|---|---|---|---|---|
| Acurácia | 0,947 | 0,938 | 0,918 | 0,953 |
| F1 macro | 0,787 | 0,817 | 0,731 | 0,831 |
| Completude (TPR) | 0,849 | 0,895 | 0,873 | 0,899 |
| Precisão (PPV) | 0,750 | 0,768 | 0,694 | 0,785 |
| AUC | 0,958 | 0,978 | 0,963 | 0,979 |
| Erro de calibração (ECE; menor é melhor) | 0,070 | 0,063 | 0,076 | 0,052 |

Matriz de confusão do método combinado (p. 8; linhas = verdade, colunas = resposta):

| Verdade | QSO_high | QSO_low | GALAXY | STAR |
|---|---|---|---|---|
| QSO_high | 189 (85,5%) | 21 (9,5%) | 6 (2,7%) | 5 (2,3%) |
| QSO_low | 41 (6,0%) | 550 (81,1%) | 82 (12,1%) | 5 (0,7%) |
| GALAXY | 66 (0,7%) | 295 (3,3%) | 8.627 (95,5%) | 41 (0,5%) |
| STAR | 39 (0,8%) | 48 (1,0%) | 43 (0,9%) | 4.719 (97,3%) |

Quasares distantes nos três testes com dados reais (p. 8):

| | Achados | Completude | Precisão | F1 |
|---|---|---|---|---|
| Só dados reais | 166 | 75,1% | 42,3% | 0,54 |
| Só simulações | 204 | 92,3% | 25,3% | 0,40 |
| Combinado | 189 | 85,5% | 56,4% | 0,68 |

- Quasares próximos: F1 de 0,66 (só reais), 0,63 (só simulações), 0,69 (combinado). Precisão de 61,3%, 54,6% e 60,2% (p. 8). Aqui o ganho é pequeno e a precisão do combinado fica um pouco abaixo da do treino só com dados reais.
- Galáxias: F1 0,97 nos três. Estrelas: 0,97, 0,93 e 0,98 (p. 8).
- Estrelas rotuladas como quasares distantes: 417 no modelo só de simulações, 39 no combinado, 62 no de dados reais (p. 8).

CONTAS DA REDAÇÃO, feitas com a matriz da p. 8 (atribuir à reportagem, não aos autores):
- Quasares distantes verdadeiros no teste: 189 + 21 + 6 + 5 = 221. O método combinado perde 32.
- Objetos que ele chama de quasar distante: 189 + 41 + 66 + 39 = 335, dos quais 146 errados (41 quasares próximos, 66 galáxias, 39 estrelas). De cada dez candidatos, cerca de seis (56,4%) são o que se procura.
- O modelo só de simulações aponta 204 + 93 + 93 + 417 = 807, com 603 errados. O combinado perde 15 acertos e elimina 457 alarmes falsos.
- O modelo só de dados reais aponta 166 + 82 + 82 + 62 = 392, com 226 errados.
- Dos 146 erros do combinado, 41 são quasares, só que mais próximos do que 2,1; portanto 230 dos 335 (68,7%) são quasares de algum tipo.
- A matriz soma 14.777 e a diagonal dá 95,3%, igual à Tabela 2.
- A acurácia engana: quem respondesse "galáxia" para tudo acertaria 9.029 de 14.777 (61%) sem achar um quasar.

Outras afirmações:
- O ganho em F1 e precisão dos quasares distantes vem com queda de cerca de 6% na completude (p. 10). Pela matriz, de 92,3% para 85,5%: 6,8 pontos percentuais.
- ECE entre aproximadamente 0,05 e 0,08: a confiança prevista desvia da taxa real de acerto em poucos por cento, em média (p. 10, nota 21).

### 5. Conclusões (p. 10)
- "The first to apply SSDA to multiclass source classification from narrowband photospectra (J-spectra) across a cross-survey, simulation-to-observation boundary": primazia RESTRITA a essa combinação.
- Trabalho irmão no J-PAS: Martínez-Solaeche et al. (2026), arXiv:2604.00661, modelo do tipo *transformer*, feito em paralelo.
- Aplicação visada: WEAVE-QSO.

### Agradecimentos e disponibilidade (p. 11, 12)
- Telescópio JST/T250 e câmera JPCam, Observatorio Astrofísico de Javalambre, Teruel, Espanha (CEFCA).
- FAPESP: bolsa de pós-doutorado 2024/05768-9; Projeto Temático 2019/26492-3; programa Brasil-França FAPESP-ANR 2022/03426-8. Também contribuíram para o J-PAS FINEP, FAPERJ e Observatório Nacional.
- Dados e modelos arquivados em doi:10.5281/zenodo.20748945.
- Contribuições: López-Cano concebeu o problema, programou, treinou os modelos e fez as figuras; Abramo gerou os catálogos simulados e obteve financiamento; Nakazono limpou os dados e produziu os catálogos cruzados; Pérez-Ráfols fez o cruzamento J-PAS com DESI.
- Os autores declaram uso do modelo de linguagem DeepSeek-V3.2 só para revisão e sugestões de estilo (p. 11). Nada a ver com o classificador.

### Apêndice A (p. 12, 13)
- Codificador com camadas de 512, 128 e 64 unidades; representação interna de 26 dimensões; cabeça de 64, 128 e 512. Modelo só com dados reais: 24 dimensões e cabeça de 512.

### Apêndice B (p. 13, 14)
- Quasares próximos de verdade (z de 0,0 a 0,5) se confundem com galáxias porque a luz da galáxia hospedeira dilui a do núcleo ativo.
- Perto de z = 2,1 a dúvida é estrutural: largura dos filtros e ruído limitam a precisão.
- Em desvios maiores, coincidências de linhas de emissão (Lyα ou C IV tomadas por Mg II) puxam a resposta para a classe errada (p. 8, 14).
- Nos desvios mais altos há muito poucas fontes, com sinal fraco, e a resposta é incerta.

### Apêndice C (p. 14, 15)
- F1 por faixa de magnitude: em geral, fontes mais brilhantes ajudam os quasares. Só 11 quasares distantes em 17 ≤ r < 19, e 54 e 28 estrelas em 21 ≤ r < 22 e 22 < r ≤ 22,5.

### Reportagem da Agência FAPESP (FAPESP; não está no artigo)
- Observatório no Pico del Buitre, a 1.957 metros de altitude, Aragão, Espanha.
- DESI: telescópio de 4 metros no Arizona, 5 mil fibras ópticas com posicionadores robóticos, dez espectrógrafos.
- z = 2,1: Universo com aproximadamente 3,2 bilhões de anos, há cerca de 10,6 bilhões de anos, 23% da história cósmica.
- Abramo é professor do IF-USP e supervisor do pós-doutorado de López-Cano.

## 3. Citações possíveis

Do artigo (traduzir; atribuir aos autores):
1. "Domain shift is a pervasive, crosscutting issue across many studies in astronomy and cosmology" (p. 10)
2. "small differences at any level can accumulate, so mock catalogs and real data typically exhibit some degree of mismatch" (p. 2)
3. "a model tuned to one survey rarely transfers cleanly to another" (p. 2)
4. "Higher completeness and purity are not ends in themselves" (p. 2)
5. "This shows how a few labeled target examples enable robust, data-efficient transfer." (p. 1)
6. "We emphasize that this boundary does not mark a sharp physical transition in QSO properties, but rather reflects observational and analysis requirements." (p. 5)
7. "adaptation helps precisely where it is most needed, on the label-scarce, shift-sensitive high-redshift QSOs" (p. 14)
8. "This performance drop is the simulation-to-observation gap, and it is most severe for the rare QSO_high class." (p. 14)
9. "in sparsely populated bins, uncertainties are large, and differences should not be overinterpreted" (p. 15)
10. "Even after careful emulation, the simulations show slight differences from the actual J-PAS observations, introducing a domain shift." (p. 4)

Falas em português, já no original (dizer "à Agência FAPESP"; copiar ao pé da letra):
11. López-Cano: "Nos grandes levantamentos astronômicos, temos volumes cada vez maiores de dados. A inteligência artificial permite classificar os objetos de maneira muito mais rápida e confiável. O objetivo é produzir catálogos que possam orientar observações posteriores, realizadas com instrumentos especializados"
12. López-Cano: "A luz emitida depende do tipo de objeto. É por meio das características específicas da luz que conseguimos diferenciar estrelas, galáxias e quasares."
13. Abramo: "Esses objetos são extremamente valiosos para a astrofísica e a cosmologia, pois iluminam as nuvens de hidrogênio situadas entre eles e nós, permitindo uma visão detalhada das estruturas cósmicas em uma era em que as galáxias passavam por intensas transformações"
14. López-Cano: "O ganho mais expressivo ocorreu na identificação dos quasares distantes, que representavam menos de 2% dos objetos disponíveis."
15. López-Cano: "Primeiro, com um telescópio, identificamos onde estão os quasares. Depois, podemos utilizar outro instrumento, com maior resolução espectral, para medir sua luz com muito mais precisão"
16. López-Cano: "O objetivo final é conhecer melhor a gravidade, a matéria escura e a energia escura. Para isso, precisamos mapear os objetos que os telescópios detectam e saber classificá-los"

A fala usada pelo Universe Today veio da Agência FAPESP; não houve entrevista ao Universe Today.

## 4. Ressalvas e limitações

Declaradas no artigo:
- O treino não garante melhora em toda medida; a completude dos quasares distantes cai (p. 10).
- A confusão em torno de z = 2,1 é estrutural e nenhum modelo a elimina (p. 8, 9, 14).
- Poucos objetos por faixa de magnitude; não interpretar demais (p. 15).
- Restam diferenças entre simulação e observação mesmo após emulação cuidadosa (p. 4).
- As quantidades por magnitude refletem a seleção de alvos do DESI, herdada pelos dois conjuntos (p. 5).
- As probabilidades foram comparadas sem recalibração posterior (p. 10).
- O pequeno deslocamento do cruzamento das curvas perto de 2,1 não tem significado físico atribuído (p. 14).
- Não mostram projeção do espaço interno porque ela distorceria a geometria (p. 9).

Observações do leitor científico (não são declaração dos autores):
- O artigo não traz barras de erro nas métricas principais. O teste tem 221 quasares distantes.
- A comparação é entre três treinos do próprio grupo; não há comparação numérica com métodos clássicos, com humanos nem com o trabalho irmão.
- O artigo não informa consumo de energia nem tempo de processamento.
- O artigo não apresenta catálogo de quasares novos.

## 5. Mapa de contexto

Trabalhos citados no artigo:
- J-PAS: Benitez et al. (2014). DESI: Adame et al. (2025); DESI Collaboration et al. (2024), os dados usados.
- Simulações de quasares para o J-PAS: Queiroz et al. (2023).
- Aprendizado de máquina em J-PAS e J-PLUS: Baqui et al. (2021), del Pino et al. (2024), von Marttens et al. (2024), Jeakel et al. (2026). Quasares no miniJPAS: Pérez-Ráfols et al. (2023, 2026), Martínez-Solaeche et al. (2023), Rodrigues et al. (2023).
- Seleção clássica de quasares: Fan (1999), Richards et al. (2002); probabilística: Bovy et al. (2011, 2012).
- Adaptação de domínio em astronomia: Ćiprijanović et al. (2021, fusões de galáxias; 2023, morfologia de galáxias), Gilda et al. (2024, história de formação estelar).
- WEAVE-QSO: Pieri et al. (2016), Jin et al. (2024).
- Trabalho irmão: OJALA (arXiv:2604.00661; "Accepted for publication in Astronomy & Astrophysics", segundo o registro do arXiv). Pelo resumo no arXiv, treina com cerca de 20 milhões de distribuições sintéticas e valida com cerca de 121 mil objetos J-PAS e DESI. (CONTEXTO, fora do artigo principal.)

Próximos passos apontados (p. 10, 15): estender a classificação entre levantamentos, a distâncias estimadas por fotometria e a modelos diretos; pré-treino com dados sem rótulo; readaptar periodicamente, campo por campo, com poucos rótulos novos; planejar rendimento por campo no WEAVE-QSO.

## 6. Lacunas para o leitor leigo

- **Quasar.** CONTEXTO: núcleo de galáxia extremamente luminoso, alimentado por matéria que cai num buraco negro supermassivo e se aquece num disco. De tão distante, aparece como ponto, igual a uma estrela. O primeiro quasar com distância reconhecida foi o 3C 273, por Maarten Schmidt, em 1963; a palavra vem de *quasi-stellar*.
- **Desvio para o vermelho (z).** CONTEXTO: a expansão do Universo estica a luz no caminho. O comprimento de onda recebido é 1 + z vezes o emitido; com z = 2,1, é 3,1 vezes maior. Não é medida de cor vermelha do objeto.
- **Floresta de Lyman-alfa.** FONTE: região do espectro aquém de 1216 Å, usada em cosmologia (p. 5). CONTEXTO: nuvens de hidrogênio neutro no caminho absorvem a luz do quasar, cada uma num comprimento de onda conforme a distância. Conta: 1216 Å × 3,1 = cerca de 3.770 Å, na borda do violeta que o solo alcança.
- **Fotometria de banda estreita e espectroscopia.** FONTE: 54 filtros estreitos dão uma "quasi-spectroscopic photometry" (p. 2). CONTEXTO: a espectroscopia espalha a luz em detalhe, mas exige apontar fibra ou fenda para cada alvo; a fotografia com filtros mede tudo no campo de uma vez, com menos detalhe.
- **Rede neural, codificador e cabeça.** FONTE: p. 6, 7. CONTEXTO: funções matemáticas com pesos ajustados por exemplos com resposta conhecida. Não "entende" nem "vê".
- **Mudança de domínio.** FONTE: p. 1, 2. O treino e a aplicação têm estatísticas diferentes, e o desempenho cai.
- **Semissupervisionada.** FONTE: p. 2. Aqui quer dizer muitos rótulos na simulação e poucos nos dados reais; os 15.597 objetos reais usados tinham rótulo.
- **Completude, precisão e F1.** FONTE: equação 3, p. 7. Completude: dos quasares que existiam, quantos foram achados. Precisão: dos apontados, quantos eram mesmo. F1: média harmônica das duas, que só sobe quando ambas sobem. F1 de 0,68 NÃO significa 68% de acerto.
- **Média macro.** FONTE: p. 7, 10. Cada classe pesa igual, para a rara não sumir.
- **Calibração.** FONTE: p. 3, 10. Se o modelo diz 80% para muitos objetos, cerca de 80% devem estar certos.
- **Magnitude.** CONTEXTO: escala invertida; número maior, objeto mais fraco. O corte r ≤ 22,5 fica muito além do olho nu (cerca de 6).
- **DESI, J-PAS, WEAVE.** FONTE e FAPESP: seção 2. CONTEXTO: o WEAVE está no telescópio William Herschel, em La Palma, nas Canárias.

## 7. Analogias e cenas de abertura

Analogias:
1. Simulador de voo: aprende-se quase tudo ali, mas é preciso algumas horas na aeronave real; as regras de decisão ficam, muda a leitura dos instrumentos. (Limite: a rede não tem julgamento.)
2. Sotaque: a rede aprendeu a língua num curso gravado e precisa se acostumar ao sotaque do céu; o dicionário (cabeça) fica, a escuta (codificador) é reajustada.
3. Peneira ou rede de pesca: malha larga traz quase todos os peixes e muito lixo (só simulações: 204 certos em 807); o método combinado traz 189 em 335.

Aberturas:
1. Um ponto de luz numa imagem do céu de Aragão: pode ser uma estrela da Via Láctea ou um núcleo de galáxia cuja luz viajou mais de 10 bilhões de anos. Na foto, são idênticos.
2. A conta dos 242: pouco mais de duas centenas de exemplos reais para ensinar uma rede a reconhecer faróis raros.
3. A fibra óptica desperdiçada: um telescópio apontado para o alvo errado.

## 8. Inventário visual

- **Figure 1** (p. 5; fig01). Legenda original: Figure 1. Representative photometric SEDs, comparing J-PAS observations (solid curves) with DESI→J-PAS mocks (dashed curves). Each solid/dashed pair corresponds to a distinct individual object with a one-to-one mock counterpart (i.e., the dashed curve is the mock constructed for that same source); the multiple curves shown in each panel are therefore not averaged templates but separate objects plotted together for illustration. Panels correspond to different classes. Curves span the effective 55-band set after reliability masking (Section 2.2). For visual clarity, we display examples with i-band signal-to-noise ratio (S/N) >200; this high-S/N cut is used only for visualization and is not applied elsewhere in the analysis. Within each class, the plotted objects are selected from the subset passing this visualization-only S/N cut (randomly chosen from the eligible set). For legibility, we also omit error bars. We intentionally retain bands with missing flux measurements in J-PAS (visible as gaps) to reflect the real observational coverage.
- **Figure 2** (p. 5; fig02). Legenda original: Figure 2. Class balance in our two working datasets: full DESI→J-PAS mocks (source; dashed) versus the labeled J-PAS×DESI subset (target; solid). The y-axis shows the relative frequency per magnitude bin normalized by the total size of the mock catalog (≃1.5 × 10⁶ unique sources); consequently, curves appear on the same percentage scale and trace each other in shape even though absolute counts differ widely (N_Mocks ≫ N_J-PAS; see the total per-class counts in the annotated boxes). The figure includes all objects after our data curation (Section 2.2); no train/validation/test splits or magnitude cuts are applied here.
- **Figure 3** (p. 8; fig03). Legenda original: Figure 3. Confusion matrices for four complementary evaluations: (top left) J-PAS-supervised model—J-PAS Obs. test, target-only baseline; (top right) No-DA model—mock test, source-domain evaluation on the mock test split; (bottom left) No-DA model—J-PAS Obs. test (zero-shot), transfer of the mock-trained model; and (bottom right) SSDA model—J-PAS Obs. test, the same model after semisupervised adaptation. Cells show counts; the colormap is row normalized to aid visual comparison. Diagonals also list TPR (recall), PPV (precision), and F1 (see Equation (3)) for each class.
- **Figure 4** (p. 9; fig04). Legenda original: Figure 4. Per-class summary diagnostics. Top: F1 scores by class (radar plot) shown for all four regimes (different markers with distinct colors and linestyles). Bottom: per-class ROC curves and AUC values; the low-FPR region (left) is most relevant for building clean follow-up target lists. Both panels reflect the same trend seen in Figure 3: SSDA boosts the quasar subclasses while leaving GALAXY/STAR essentially saturated.
- **Figure 5** (p. 13; fig05). Legenda original: Figure 5. Quasar class probabilities versus redshift across the four regimes (test sets). Each panel shows, as a function of spectroscopic redshift, the binned-median-predicted probabilities P(QSO_high) (blue), P(QSO_low) (orange), and P(GALAXY) (green); shaded bands show a ±⅓σ per-bin dispersion, and the STAR channel is omitted for clarity. Linestyle encodes the true redshift region: solid for z ⩾ 2.1 (true QSO_high) and dashed for z < 2.1 (true QSO_low). From top to bottom: the supervised model baseline, the no-DA model evaluated in its own (mock) domain, the no-DA model transferred as zero-shot to J-PAS, and the SSDA model on J-PAS, each on its respective held-out test set. The vertical dotted line marks the z = 2.1 subclass split, and the horizontal dotted line p = 0.5; the inset quotes the precision (PPV) of each quasar subclass over the full test set.
- **Figure 6** (p. 14; fig06). Legenda original: Figure 6. Zoom on the z ≃ 2.1 transition. Predicted probabilities P(QSO_high) (blue), P(QSO_low) (orange), and P(GALAXY) (green) in the narrow window 2.06 ≲ z ≲ 2.14, for the no-DA model on the high-statistics DESI→J-PAS mock training sample, which provides the dense sampling needed to resolve the crossover; linestyles and the dotted guidelines are as in Figure 5. The median P(QSO_high) climbs through 0.5 as z crosses 2.1 while P(QSO_low) symmetrically falls.
- **Figure 7** (p. 15; fig07). Legenda original: Figure 7. Per-class diagnostics across regimes. Panels on left the show, from top to bottom: accuracy, F1, TPR/recall. Panels on the right show, from top to bottom: precision/PPV, AUC, and ECE. Within each panel, bars are grouped by true class (QSO_high, QSO_low, GALAXY, STAR); values are printed above the bars, and dashed horizontal lines mark the per-class top-performance model. Colors are fixed across all panels and figures: orange = J-PAS supervised (evaluated on the J-PAS Observations test split), blue = Mocks no-DA in-domain (trained and evaluated on DESI→J-PAS mocks), pink = J-PAS no-DA (trained on mocks, evaluated zero-shot on the J-PAS Observations test split), and green = J-PAS SSDA (mock-pretrained encoder adapted on a small, labeled J-PAS set —15,597 objects, of which only 242 are QSO_high; evaluated on the J-PAS Observations test split).
- **Figure 8** (p. 15; fig08). Legenda original: Figure 8. Classwise F1 versus r-band magnitude cuts. Each polygon shows per-class F1 for a specific r-band selection (cuts indicated in the legend). Axes correspond to classes (QSO_high, QSO_low, GALAXY, STAR); the radius encodes F1 in [0, 1] with concentric gridlines for reference. Markers and linestyles match Figure 4. For each magnitude cut, the J-PAS-based regimes are tested on the J-PAS Observations test split, while the “mocks no-DA” pipeline is evaluated employing the mock test split. Because the J-PAS×DESI test set is comparatively small, some cuts leave few objects per class (e.g., only 11 QSO_high for 17 ⩽ r < 19 and 54/28 STAR for 21 ⩽ r < 22 and 22 < r ⩽ 22.5), so apparent swings can be dominated by counting noise and should not be overinterpreted.

O artigo tem oito figuras numeradas (quatro no corpo e quatro nos apêndices B e C) e três tabelas, que não entram como imagem.

## 9. Dúvidas de apuração e alertas para a redação

1. **Título do post exagera.** Os quasares do teste já eram conhecidos pelo DESI. Evitar "IA descobre".
2. **Idade da luz em z = 2,1.** O post dá 10,4 e 10,6 bilhões de anos. A FAPESP dá 10,6 e Universo com 3,2 bilhões. Conta refeita: com H0 = 67,7 e Ωm = 0,31, a luz viajou 10,7 bilhões de anos e o Universo tinha 3,1 bilhões; com H0 = 70 e Ωm = 0,3, 10,4 e 3,1. A diferença é de cosmologia adotada. Usar "cerca de 10,6 bilhões de anos", segundo a FAPESP. É o LIMIAR: os quasares de alto desvio estão nele ou ALÉM dele, até perto de z = 4,4 no teste real (lido em gráfico, p. 13).
3. **Número de filtros.** O artigo (p. 2) soma 54 estreitos, dois médios e um largo, ou seja, 57; a FAPESP fala em 56. O classificador usa 55 bandas. Mais seguro: "54 filtros estreitos, além de alguns mais largos".
4. **Inconsistência interna: estrelas tomadas por quasares distantes.** O texto da p. 8 dá 1,2% (simulações), 9,2% (céu real) e cerca de 0,9% (combinado); a matriz da mesma página dá 0,7%, 8,6% e 0,8%. Preferir a matriz, ou as contagens (417 e 39).
5. **Inconsistência interna: precisão do modelo só de simulações.** Matriz e barras (p. 8, 15): 25,3% e 54,6%. Texto do Apêndice B e gráfico (p. 13, 14): 24,8% e 51,0%. As contagens confirmam 25,3% (204/807).
6. **Inconsistência interna: radar.** Na figura da p. 9, o modelo só com dados reais parece ter F1 perto de 0,50 e 0,57 nos quasares (leitura aproximada), abaixo dos 0,54 e 0,66 da matriz. Usar os números da matriz.
7. **Fontes ou amostras.** A p. 7 chama de "individual sources" as 674.105 do teste simulado, que a nota da Tabela 1 define como amostras.
8. **"Melhor em tudo" não vale por classe.** O combinado vence em todas as medidas globais da Tabela 2, mas não em completude dos quasares distantes (0,855 contra 0,923) nem em precisão dos quasares próximos (0,602 contra 0,613).
9. **Conjunto de validação.** A escolha dos modelos (inclusive o combinado) usou outros 15.597 objetos reais rotulados, 222 deles quasares distantes. "Só 15 mil" vale para o ajuste, não para todos os rótulos usados.
10. **"Redes convolucionais"** aparece nas palavras-chave (p. 1), mas os modelos descritos são perceptrons multicamadas (p. 6, 7, 12). Escrever "rede neural".
11. **"Simulação" aqui** parte de espectros reais do DESI. Não são universos simulados em computador.
12. **Erros do post a não repetir:** galáxias "essencialmente terminadas" de se formar; z "de -1 a infinito" como régua; quasares "que existiram há 10,6 bilhões de anos" como se fosse a idade única.
13. Quasares próximos aqui são os de z < 2,1: "próximo" é relativo, e muitos estão a bilhões de anos-luz.
14. O texto da FAPESP é CC BY-NC-ND: citar falas com atribuição, sem reproduzir trechos longos.

## 9. Imagens acrescentadas

- **fig09** (ilustração do quasar ULAS J1120+0641). Origem: post do Universe Today, em cópia maior da página do ESO, https://www.eso.org/public/images/eso1122a/. Licença: CC BY 4.0. Rende mais na abertura ou na explicação do que é um quasar. É ilustração, e o objeto não faz parte do estudo.
- **fig10** (telescópio JST250 e câmera JPCam, Javalambre). Origem: reportagem da Agência FAPESP; foto do CEFCA. Licença: a página não informa licença aberta para a foto; tratar como direitos reservados, com crédito. Rende mais ao lado do trecho sobre o J-PAS e seus filtros.
- **fig11** (instrumento DESI no telescópio Mayall, Kitt Peak). Origem: acervo do NOIRLab, https://noirlab.edu/public/images/noirlab-mayall-desi-4/. Licença: CC BY 4.0. Rende mais ao lado do trecho sobre os espectros do DESI, que deram os rótulos reais e a base das simulações.
- **Fora:** a foto da Via Láctea sobre Javalambre (Shutterstock), da mesma reportagem, por ter direitos reservados e já haver outra foto do observatório.
