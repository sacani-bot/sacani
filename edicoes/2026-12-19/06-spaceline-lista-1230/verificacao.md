# VERIFICAÇÃO — matéria 06 (lista SPACELINE nº 1.230 da NASA: hipocampo de astronautas, micróglia, hábitat análogo e mais 22 estudos) · edição de 19 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026, afirmação por afirmação, contra a reprodução integral da lista no Astrobiology.com (post de Keith Cowing, 18/12/2026, 20h46 UTC), a página do serviço SPACELINE no NASA Task Book (relida nesta etapa), os textos integrais abertos no PubMed Central de Kuldavletova et al., Osabutey et al., Boles et al., Maric et al., Armstrong et al. e Rogers, os registros do PubMed (resumos e afiliações) dos demais artigos, a página da revista de Sportelli et al. e a versão 2 do arXiv de Ganapathy et al. A lista tem uma página só: "p. 1" é essa página, na ordem dos blocos. Nos artigos citados, a localização é a seção do texto (Resumo, Introdução, Métodos, Resultados, Discussão, legenda, tabela) ou o resumo do PubMed. Os números de parágrafo contam só os parágrafos de texto de materia.md, sem os marcadores de figura, na versão corrigida.

## 1. Quanto foi conferido

- materia.md: cerca de 400 afirmações (253 números, datas e unidades; 29 trechos entre aspas; cerca de 120 nomes de pessoas, instituições, revistas, instrumentos e missões; relações de causa e efeito e atribuições).
- figuras.json: cerca de 55 afirmações (8 legendas, 8 textos alternativos, 8 créditos, rótulos e legendas originais).
- editorial.json: cerca de 60 afirmações (título, linha fina, chamada para redes, 20 fontes com título, data e papel).
- fonte.json: cerca de 20 afirmações (veículo, autores, instituições, licença, endereços).
- Total: cerca de 535 afirmações conferidas.
- Saldo: 16 erros e imprecisões corrigidos (12 no texto, 4 em figuras.json), 5 suavizações, 10 acréscimos de completude, 2 ajustes de metadados. Nenhum contexto externo novo foi acrescentado. Todas as 29 citações entre aspas foram localizadas na fonte e conferidas como tradução fiel.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.750 palavras, 47 parágrafos, 8 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (8 figuras). estimativa_palavras regravada em editorial.json: 5.750.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 4 (a lista e seu molde). Estava: "O boletim ainda anota o fator de impacto de cada revista, de 1,6 a 14,9 nesta edição". Ficou: "Só nos cinco itens ligados à NASA o boletim anota o fator de impacto da revista [...]: 5,1 para a npj Microgravity, 4,9 para a Scientific Reports, 14,9 para a Microbiome, 1,6 para a Wilderness & Environmental Medicine e 5,3 para a Physical Review D". Motivo: os 20 "artigos de interesse" não trazem fator de impacto; só os cinco do bloco ligado à NASA (p. 1).
2. Parágrafo 14 (limites do estudo do hipocampo). Estava: "com 17 astronautas da Agência Espacial Canadense". Ficou: "com 17 astronautas, no projeto Wayfinding da Agência Espacial Canadense". Motivo: o projeto é da agência canadense; os astronautas não são todos canadenses (Kuldavletova et al., Discussão: "as part of the Canadian Space Agency (CSA) 'Wayfinding' project").
3. Parágrafo 16 (o simulador GCRsim). Estava: "dispara em sequência prótons e íons de hélio, oxigênio, silício e ferro". Ficou: "dispara em sequência seis feixes de cinco tipos de íons, com prótons no começo e no fim e, entre eles, núcleos de silício, hélio, oxigênio e ferro". Motivo: a ordem dos feixes é ¹H (1.000 MeV/n), ²⁸Si, ⁴He, ¹⁶O, ⁵⁶Fe, ¹H (250 MeV/n); "em sequência" com a lista antiga dava ordem errada (Osabutey et al., Métodos e Tabela 1).
4. Parágrafo 27 (carga de bactérias no ILMAH). Estava: "com ao menos uma leitura zero em cada local no meio da missão". Ficou: "e o módulo de exercícios, a enfermaria e o módulo de atividade extraveicular tiveram ao menos uma leitura zero no meio da missão". Motivo: a leitura zero vale para esses três; o Módulo de Plantas caiu para menos de 10⁶ e voltou a quase 10⁷, sem zero (Boles et al., Resultados).
5. Parágrafo 27. Estava: "A diferença chegou a 4,11 ordens de grandeza". Ficou: "Em média, a diferença entre os dois grupos foi de 4,11 ordens de grandeza". Motivo: 4,11 log₁₀ é a diferença média do teste de Welch entre locais de muito e de pouco trânsito, não um máximo (Boles et al., Resumo e Resultados).
6. Parágrafo 33 (revestimento na estação). Estava: "Entre as bactérias cultivadas a bordo". Ficou: "Entre as bactérias cultivadas em terra a partir dessa placa". Motivo: as culturas foram feitas depois da volta dos cupons à Terra, com o conjunto da placa Galley – 3 (Armstrong et al., Métodos e Tabela 3).
7. Parágrafo 43 (destaque de Rogers sobre Lyons et al.). Estava: "Espermatozoides humanos, de camundongo e de porco tiveram prejudicada a capacidade de se orientar em microcanais". Ficou: "o grupo viu cair a capacidade de se orientar em microcanais nos espermatozoides humanos e, em certos tempos de exposição, nos de camundongo; em camundongos e porcos, caiu também a taxa de fecundação". Motivo: Rogers descreve a queda de navegação nos humanos e, em certos tempos, nos camundongos, e a queda de fecundação em camundongos e porcos; o resumo de Lyons et al. fala em efeito "time- and species-dependent" (Rogers, texto do destaque; Lyons et al., Resumo).
8. Parágrafo 10 (hipocampo direito). Estava: "Do lado direito, a média subiu 26 milímetros cúbicos". Ficou: "Do lado direito, o modelo estimou alta de 26 milímetros cúbicos (cerca de 1% na média das variações individuais)". Motivo: +26,0 mm³ é a estimativa do modelo linear misto; a média das variações individuais foi +1% (DP 3%) (Kuldavletova et al., Resultados e Tabela 1).
9. Parágrafo 12 (pacientes). Estava: "foi recrutado pela Associação Francesa de Vestibulopatia Bilateral". Ficou: "foi recrutado na Associação [...]". Motivo: "recruited [...] from the Association" (Kuldavletova et al., Métodos).
10. Parágrafo 20 (Fkbp5). Estava: "O Fkbp5, gene mais destacado nos machos, também subiu nas fêmeas na análise célula a célula". Ficou: "O Fkbp5 foi a alteração estatisticamente mais forte nos dois sexos na análise célula a célula". Motivo: o Fkbp5 foi o gene de mudança mais significativa nos machos (log₂FC +0,82) e também nas fêmeas (+0,59) (Osabutey et al., legenda da figura de volcano plot e Resultados).
11. Parágrafo 24 (aspecto do hábitat). Estava: "Vista de cima, é uma fila de tubos brancos e prateados num gramado". Ficou: "um conjunto de tubos brancos e prateados interligados num gramado". Motivo: a foto aérea mostra módulos ramificados, não uma fila (Boles et al., painel 1 da figura do fluxo de trabalho).
12. Parágrafo 37 (psi). Estava: "ao nível do mar, ela vale cerca de 14,7 psi". Ficou: "ao nível do mar, a pressão atmosférica vale cerca de 14,7 psi". Motivo: "ela" se referia, pela gramática, à unidade; o valor é o da pressão atmosférica (contexto externo, ver seção 3).
13. figuras.json, fig01, legenda. Estava: "missões de seis a doze meses". Ficou: "missões de seis ou doze meses". Motivo: "6-month or 12-month missions" (Kuldavletova et al., Métodos).
14. figuras.json, fig03, texto alternativo. Estava: "três gráficos [...] todos marcados como sem diferença". Ficou: "dois deles com a marca 'ns', de diferença não significativa". Motivo: na imagem, só os painéis do campo aberto e do objeto novo têm a marca "ns"; o do medo condicionado não tem marca.
15. figuras.json, fig06, texto alternativo. Estava: "cinco séries de cores diferentes em cada painel". Ficou: "barras brancas e pontilhadas das culturas de bactérias e de fungos e três linhas, a vermelha do ATP e as azuis da PCR digital de bactérias e de fungos". Motivo: descrição conferida com a imagem e a legenda da figura.
16. figuras.json, fig07, texto alternativo. Estava: "Diagrama em preto e branco com cinco seringas rotuladas no alto [...] ligados por tubos". Ficou: "Diagrama com cinco seringas rotuladas à esquerda [...] ligados por tubos pretos, verdes, azuis e vermelhos". Motivo: na imagem, as seringas ficam à esquerda e os circuitos são coloridos.

### Suavização

1. Parágrafo 6 (hipocampo). Estava: "No giro denteado, uma de suas regiões, o cérebro adulto ainda forma neurônios". Ficou: "O giro denteado, uma de suas regiões, é um dos raros pontos do sistema nervoso central onde já se observou a formação de neurônios na vida adulta". Motivo: a fonte diz "one of the rare regions [...] where adult neurogenesis has been observed"; a neurogênese adulta em humanos é tema em debate (Kuldavletova et al., Introdução).
2. Parágrafo 7 (hipótese vestibular). Estava: "meses de estímulo alterado levariam a mudanças de volume". Ficou: "poderiam levar". Motivo: hipótese dos autores, "could lead" (Kuldavletova et al., Resumo).
3. Parágrafo 27 (fungos). Estava: "Os fungos se espalharam por igual (p = 0,38)". Ficou: "Os fungos variaram menos e não diferiram de forma significativa entre os locais (p = 0,38)". Motivo: a fonte diz "more uniform and did not differ by location"; a carga de fungos variou de 10^3,45 a 10^7,20 (Boles et al., Resumo e Resultados).
4. Parágrafo 38 (remédios). Estava: "No artigo, publicado em 13 de dezembro [...], a equipe conclui". Ficou: "Publicado online em 13 de dezembro [...], antes da versão impressa, o trabalho conclui"; e "os resultados contam 'de 18'" passou a "na parte dos resultados, conta 'de 18'". Motivo: só o resumo foi lido; o estágio é "online ahead of print" (p. 1; PubMed 43181031).
5. Parágrafo 47 (fecho). Estava: "Os 72 milímetros cúbicos que faltaram no hipocampo esquerdo". Ficou: "que faltaram, em média, no hipocampo esquerdo". Motivo: 71,9 mm³ é estimativa média do modelo, não perda de cada astronauta.

### Completude

1. Parágrafo 4: fator de impacto de cada uma das cinco revistas, atribuído à lista, e o aviso de acesso gratuito que a lista dá ("may be obtained online without charge") (p. 1).
2. Parágrafo 24: número do auxílio da NASA ao estudo do ILMAH, 80NSSC24K1354 (p. 1).
3. Parágrafo 41: número do auxílio da NASA ao grupo de Kolkowitz, 80NSSC24K1561 (p. 1).
4. Parágrafo 37: na fase A, nenhuma variação relevante de massa ("No meaningful mass changes") (Brawley et al., Resumo).
5. Parágrafo 38: na fase B, sólidos expostos diretamente e não sólidos dentro dos frascos primários (Brawley et al., Resumo).
6. Parágrafo 42 (primeira metade do antigo parágrafo dos "outros 18", dividido): Vandergooten et al., na Bélgica, 11 astronautas (nove homens e duas mulheres), em terra e em imponderabilidade; movimentos verticais mais simétricos sem gravidade, assimetrias horizontais persistentes e modelo de controle ótimo (Vandergooten et al., Resumo, PubMed 43154846).
7. Parágrafo 43: o texto de Rogers é um destaque editorial ("Research Highlight"), e o estudo de Lyons et al. já tinha saído na lista nº 1.194, como a própria lista anota (p. 1).
8. Parágrafo 44: proporções de Kamkina et al. (cerca de 30% das células sem resposta, 40% com resposta atenuada, 30% com resposta invertida) e regime de hipergravidade de 4 g por 8 horas ao dia (Kamkina et al., Resumo, PubMed 43176502).
9. Parágrafo 45 (revisões): a revisão de Chen et al., de instituições de Taiwan, sobre a adaptação da linhagem dos osteoclastos à descarga mecânica, que faltava na reportagem (p. 1; Chen et al., Resumo, PubMed 43176649).
10. figuras.json, fig04, legenda: o asterisco do volume no córtex das fêmeas marca aumento pequeno e significativo, embora o resumo diga que o volume não mudou (Osabutey et al., legenda original da figura).

Observação: o acréscimo dos itens 6 e 7 levou o antigo parágrafo dos "outros 18" a passar de 160 palavras; ele foi dividido em dois (42 e 43). O texto passou de 46 para 47 parágrafos.

### Contexto externo acrescentado

Nenhum.

### Metadados

1. editorial.json, chamada_redes. Estava: "O hipocampo esquerdo de 15 astronautas encolheu cerca de 2% depois de meses". Ficou: "encolheu, em média, cerca de 2%". Motivo: valor médio do grupo.
2. editorial.json, estimativa_palavras: 5.498 → 5.750 (número do validador).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, conferido pela checagem; parte já confirmada em busca na web pela apuração, como registra o dossiê):
- PubMed como base da Biblioteca Nacional de Medicina dos Estados Unidos; DOI como identificador permanente.
- Hipocampo na face interna do lobo temporal, um de cada lado, com nome derivado do cavalo-marinho; células de lugar e metade do Nobel de Medicina de 2014 para John O'Keefe.
- Anatomia vestibular: três canais semicirculares com líquido, utrículo e sáculo com cristais de carbonato de cálcio.
- Ressonância magnética sem radiação ionizante; FreeSurfer como programa livre.
- Cortisol (humanos) e corticosterona (roedores) como glicocorticoides; FKBP5 reduz a sensibilidade da célula ao hormônio.
- Origem da radiação cósmica galáctica (supernovas e outros fenômenos fora do Sistema Solar); gray igual a 1 joule por quilograma.
- Laboratório Nacional de Brookhaven no estado de Nova York; JPL operado pelo Caltech para a NASA; ROSES como programa de chamadas da NASA; Kikkoman conhecida pelo molho de soja.
- Persistência do DNA de células mortas em superfícies; definição de nível de biossegurança 2.
- Tratado do Espaço Exterior, de 1967; Estação Espacial Internacional ocupada sem interrupção desde novembro de 2000.
- CRS-14 lançada em abril de 2018 (confirmada por busca na apuração; o artigo não dá o ano).
- MicroRNAs com cerca de 22 nucleotídeos; Nobel de Medicina de 2024 para Victor Ambros e Gary Ruvkun.
- 59ª Ala Médica pertence à Força Aérea dos Estados Unidos; psi como libra-força por polegada quadrada; 14,7 psi ao nível do mar.
- Primeira detecção de ondas gravitacionais pelo LIGO em 2015; LISA como missão da ESA com participação da NASA, lançamento previsto para 2035 (confirmado por busca na apuração).
- Relógios de rede óptica ("caixa de ovos de luz"); unidade astronômica; distância média Terra-Lua de cerca de 384 mil km; órbitas de Marte (1,5 UA) e Júpiter (5,2 UA).
- Suspensão das patas traseiras tira o peso das patas e desloca líquidos para a cabeça; ferroptose como morte celular dependente de ferro; vestibulopatia piora o equilíbrio no escuro.

Confiança média:
- "0,1 psi fica perto da pressão média na superfície de Marte": 0,1 psi ≈ 0,69 kPa; a média marciana é da ordem de 0,6 kPa (valor aproximado e variável com a estação e a altitude).
- Analogias da reportagem (ervilha, bala de canhão e granizo, suco e salada de frutas, sala e estádio, boias num lago): conferidas quanto à ordem de grandeza e ao sentido, não são dados da fonte.

## 4. Pendências para o editor humano

1. Original da NASA não conferido: na consulta de 22/12/2026, a página do Task Book listava as listas de 2026 só até 11 de dezembro; a nº 1.230 ainda não estava lá. Tudo o que vem da lista se apoia na reprodução do Astrobiology.com.
2. Valor lido em gráfico: o volume de "uns 3,9 centímetros cúbicos" do hipocampo esquerdo é a mediana pré-voo lida pela reportagem na figura de Kuldavletova et al. (eixo de 3.500 a 4.600 mm³); é leitura aproximada.
3. Inconsistências da fonte, registradas no texto ou no dossiê: data de Boles et al. (lista: 16/12; revista: 28/9/2026); data de Maric et al. (lista: 30/11; revista: 1º/12/2026); volume da micróglia em Osabutey et al. (o resumo diz que não mudou; resultados e legenda mostram aumento pequeno no córtex das fêmeas, p = 0,0367); Brawley et al. (19 medicamentos na fase B no método, "de 18" nos resultados); faixa de carga bacteriana de Boles et al. (resumo: 10⁸ a 10¹¹ cópias/m²; resultados: de zero a cerca de 10^10,4); Vandergooten et al. (lista: 8/12; PubMed: publicação eletrônica em 18/12/2026; a reportagem não dá data); Kuldavletova et al. (Discussão compara "−2% vs −5%", número que não aparece em outro lugar; financiador regional "Normandie" na lista e "Haute Normandie" nos metadados); Armstrong et al. (o resumo fala em seis placas na estação, e os resultados, em quatro placas usadas para medir a eficácia; os resultados contam 70 cupons nas placas restantes, mas o método dá 80; a Discussão diz que o maior crescimento num cupom foi de 320 UFC/cm², abaixo da média de 622,5 UFC/cm² dos cupons sem revestimento dada nos Resultados). A reportagem não usa os números em conflito, exceto as "seis placas", que seguem o resumo.
4. Osabutey et al. escrevem que a radiação "eleva o FKBP5 por célula de micróglia", mas a medida publicada é a fração de "objetos" Iba1⁺ positivos para FKBP5; a reportagem diz "fração de células de micróglia" e ressalva que a medida não diz quanto FKBP5 há em cada célula. Decisão editorial a confirmar.
5. Estágio de publicação que pode mudar: Brawley et al. (online antes da impressão; só o resumo lido); Sportelli et al. (acesso antecipado); Ganapathy et al. (dados da Physical Review D só pela lista; a página da APS não abriu nesta rede; a versão lida é a v2 do arXiv, de agosto de 2026); Akhter et al., Lin, Tulyananda et al., Salman et al. e Slominski et al. (online antes da impressão).
6. Licença e direitos das figuras: fig01 a fig06 estão sob CC BY-NC-ND 4.0 (uso não comercial e sem obras derivadas; entram inteiras, sem corte nem tradução de rótulos); se a newsletter tiver fim comercial, a cláusula NC precisa de avaliação. fig03 e fig04 foram feitas com o BioRender, segundo os autores. A foto aérea da fig05 é creditada nos agradecimentos a Ian Morrow e Stuart Hutt. fig07 e fig08 são CC BY 4.0; o artigo de Armstrong et al. não diz quem fez as fotos da fig08.
7. Inferências da redação: "um dia antes do habitual" (a sexta-feira habitual seria 1º de janeiro de 2027, feriado); conversões dos logaritmos de Boles et al. em números redondos (1,3 bilhão, 80 milhões, 25 bilhões, 100 mil); "cerca de 13 mil vezes"; "alta relativa próxima de 30%" no FKBP5; dose "de 2,5 a 3,3 vezes" a estimativa para Marte; a síntese "na leitura da reportagem" do penúltimo parágrafo.
8. Abertura: "cerca de cinco dias depois de voltar" vale para a média (4,8 ± 1,3 dias); cada astronauta fez o exame num dia diferente.
9. Grafia de instituição: o PubMed dá "Adelaide University" para Lyons et al.; a reportagem escreve "Universidade de Adelaide". Conferir se a instituição atual tem nome oficial diferente da antiga University of Adelaide.
10. Endereços que não abriram ou não foram tentados: a página da lista de 11/12/2026 no Task Book (recusada pelo proxy na apuração); páginas da APS, da SAGE, da MDPI e da Elsevier (hosts não liberados); o Astrobiology.com não foi aberto por instrução da produção (o post já estava baixado).
11. Rogers, Wostyn e Lin assinam sozinhos; a reportagem não marca gênero.
12. Versões conferidas: PubMed Central versão 1 dos seis textos integrais; arXiv v2 de Ganapathy et al.; resumos do PubMed baixados em 22/12/2026.
13. Ordem dos marcadores: no texto, fig02 aparece antes de fig01 e fig08 antes de fig07, porque a reportagem trata a segmentação antes dos resultados e o revestimento da estação antes do experimento ósseo. Os marcadores estão junto dos parágrafos certos; se a montagem numerar as figuras pela ordem de aparição, os números exibidos não seguirão os identificadores.
14. Título da reportagem (editorial.json): "25 pesquisas sobre o que o espaço faz com cérebros, células e micróbios" generaliza; um dos 25 itens é de física (a proposta de rede de relógios ópticos para ondas gravitacionais) e outros tratam de alimentos, plantas e comportamento responsável no espaço. Mantido na auditoria final; decisão editorial.
15. Postagem curta no limite: 844 palavras de 850, contando corpo (834), intertítulo (7) e "Saiba mais" (3). Não há linha da revista, porque a fonte é uma lista bibliográfica (instrução da ficha); qualquer linha acrescentada na colagem passa do limite.
16. Título SEO (kit.json) mudou na auditoria final para "Hipocampo de astronautas perde em média 2% à esquerda e abre lista da NASA" (74 caracteres), para não sugerir que cada astronauta perdeu 2%; a forma "do lado esquerdo" com "em média" passa de 75 caracteres.

## 5. Contas refeitas

- 66,9 dias ÷ 30,4 dias por mês ≈ 2,2 meses → "pouco mais de dois meses". Confere.
- 47,3 anos → "47 anos"; 58,8 anos → "59 anos"; 66,9 dias → "cerca de 67 dias"; 4,8 dias → "perto de cinco dias". Confere.
- Esfera de 5 mm de diâmetro: V = (4/3) × π × (2,5 mm)³ = 4,1888 × 15,625 = 65,4 mm³. Como 71,9 mm³ > 65,4 mm³, "pouco mais que uma ervilha de 5 milímetros" confere; a esfera de 71,9 mm³ teria d = (6 × 71,9 ÷ π)^(1/3) = (137,3)^(1/3) ≈ 5,16 mm.
- 71,9 mm³ ÷ 3.940 mm³ (mediana lida no gráfico) ≈ 1,8%, compatível com "cerca de 2%" (a média das variações individuais publicada é −2%).
- p = 0,042 → "uns 4 de cada 100 casos". Confere.
- Ventrículos: 1.912 mm³ = 1,912 mL → "quase 2 mililitros". Confere.
- Correlação de −0,63 na escala de −1 a +1. Confere.
- Dose: 100 cGy ÷ 40 cGy = 2,5; 100 cGy ÷ 30 cGy = 3,33 → "de 2,5 a 3,3 vezes". Confere. 1 Gy = 100 cGy; 1 cGy = 0,01 J/kg.
- GCRsim: 35% + 1% + 18% + 6% + 1% + 39% = 100% (seis feixes, cinco íons). Confere.
- Machos: 35 + 8 = 43 genes; fêmeas: 29 + 53 = 82 genes. Confere.
- FKBP5: 0,122 ÷ 0,094 = 1,298 (+29,8%); 0,194 ÷ 0,150 = 1,293 (+29,3%) → "alta relativa próxima de 30%"; 0,094 ≈ 9 em 100, 0,122 ≈ 12 em 100, 0,150 = 15 em 100, 0,194 ≈ 19 em 100. Confere.
- Boles et al.: 10^9,12 = 1,32 × 10⁹ ("perto de 1,3 bilhão"); 10^7,91 = 8,1 × 10⁷ ("uns 80 milhões"); 10^10,4 = 2,5 × 10¹⁰ ("25 bilhões"); 10^5,02 = 1,05 × 10⁵ ("cerca de 100 mil"). Confere.
- 9,12 − 5,02 = 4,10 log₁₀, coerente com os 4,11 log₁₀ do teste de Welch; 10^4,11 = 12.882 ≈ 13 mil; 65.000 ÷ 5 = 13.000. Confere.
- Culturas 2 a 3 ordens de grandeza abaixo: 10² a 10³ → "de 100 a 1.000 vezes menos". Confere.
- Isolados: 140 + 100 = 240. Confere.
- Resistência: 286 ÷ 348 = 82,2% → "82%"; virulência: 2.334 ÷ 2.553 = 91,4% → "91%". Confere.
- Armstrong et al.: 9 placas × 5 materiais × 6 cupons = 270; 6 × 30 = 180 na estação; 3 × 30 = 90 em terra. Confere. 10^1,39 = 24,5 e 10^1,387 = 24,4 → "dividir por cerca de 24"; 1 − 1/24,4 = 0,959 → 95,9%. Confere.
- Pressão: 0,1 psi × 6,895 kPa/psi = 0,69 kPa; 14,7 psi ≈ 101,3 kPa; 0,1 ÷ 14,7 = 0,7% da pressão ao nível do mar. Média marciana ≈ 0,6 kPa ≈ 0,087 psi → "perto". Confere como aproximação.
- Brawley et al.: 9 de 18 = 50%; 15 de 18 = 83%; o texto usa só as frações, que conferem com o resumo.
- 10 mHz = 0,01 Hz → período de 1 ÷ 0,01 = 100 s, "uma oscilação a cada 100 segundos". Confere.
- Enlaces: 10¹⁰ m = 10⁷ km = 10 milhões de km; 10.000.000 ÷ 384.400 = 26,0 → "umas 26 vezes a distância entre a Terra e a Lua". Confere.
- 4 UA, entre Marte (1,52 UA) e Júpiter (5,20 UA). Confere.
- Fundações privadas do grupo de Kolkowitz: Packard, Sloan, Simons, Templeton e Gordon and Betty Moore = 5. Confere.
- Itens: 4 + 1 + 20 = 25; "outros 18" = 20 − 2 (Maric et al. e Armstrong et al. tratados à parte). Confere.
- Calendário: 18/12/2026 é sexta-feira; 31/12/2026, quinta-feira; 1º/1/2027, sexta-feira; 8/1/2027, sexta-feira; 4/9/2026, sexta-feira. Confere.
- Post: publicado às 20h46min55s UTC de 18/12/2026 (metadados do post). Confere.
- Kamkina et al.: 30% + 40% + 30% = 100%. Confere.
- Salman et al.: 39 de 1.326 registros. Confere.

## 6. Figuras

Cada imagem foi aberta e comparada com a legenda original e com a legenda em português. Nenhuma legenda cita número de figura do artigo; cada uma diz de que estudo a figura vem; os oito créditos seguem exatamente o formato da ficha (autores, ano, revista, DOI e licença).

- fig01 (Kuldavletova et al., Fig. 1): dois gráficos de caixas, hipocampo esquerdo e direito, azul antes e vermelho depois, pontos ligados por linhas cinza; eixo de cerca de 3.500 a 4.600 mm³. Legenda corrigida ("seis ou doze meses"); resto confere. Marcador logo depois do parágrafo 10, o dos resultados (perda de 71,9 mm³ à esquerda e +26 mm³ à direita). Posição correta.
- fig02 (Kuldavletova et al., Fig. 6): hipocampo em azul nas vistas sagital, coronal e axial. Legenda confere ("de lado, de frente e de cima"). Marcador depois do parágrafo 9, sobre a ressonância e o FreeSurfer, que anuncia "pintado de azul em três vistas". Posição correta.
- fig03 (Osabutey et al., Fig. 1): linha do tempo com camundongo, irradiação no dia 0, mudança do Brookhaven para Rochester marcada no dia 1 (os Métodos dizem dois dias depois da irradiação; nem a legenda nem o texto usam essa data), testes nos dias 48 a 51, coleta no dia 53; esquema da separação da micróglia; três painéis de comportamento. Legenda confere (deixa claro que é experimento com camundongos); texto alternativo corrigido. Marcador depois do parágrafo 17, o dos animais e dos testes. Posição correta.
- fig04 (Osabutey et al., Fig. 6): expressão de Fkbp5, micrografias confocais (Iba1 em vermelho, FKBP5 em verde, núcleos em azul, barra de 8 µm), volume e fração FKBP5⁺ no giro denteado e no córtex. Legenda completada com o asterisco do volume no córtex das fêmeas. Marcador depois do parágrafo 21, o da confirmação em proteína; o parágrafo seguinte trata da divergência do volume. Posição correta.
- fig05 (Boles et al., Fig. 1): foto aérea do ILMAH num gramado, com os locais 1 a 8, e o fluxo de análise (coleta, ATP, cultivo, PMA, PCR digital, sequenciamento). Legenda confere (deixa claro que não é base na Lua). Marcador depois do parágrafo 24, que descreve o hábitat. Posição correta.
- fig06 (Boles et al., Fig. 2): oito painéis, um por local, escala logarítmica de 10³ a 10¹⁰, dias 0 a 20; linha azul de PCR digital de bactérias alta nos quatro locais de cima e em queda no meio da missão nos de baixo. Legenda confere; texto alternativo corrigido. Marcador depois do parágrafo 27, o das cargas por local. Posição correta.
- fig07 (Maric et al., Figure 1): esquema do eOSTEO com cinco seringas (três de meio, PBS e RNAlater), válvulas automáticas, três biorreatores, bolsas de descarte e foto de um biorreator. Legenda confere; texto alternativo corrigido. Marcador depois do parágrafo 35, que descreve o equipamento e o voo na CRS-14. Posição correta.
- fig08 (Armstrong et al., Fig 1): três fotos do interior da estação (vaso sanitário; cozinha com três placas empilhadas; áreas de exercícios e de higiene). Legenda confere, inclusive "a placa de cima da cozinha" (Galley 3 = "top"). Marcador depois do parágrafo 32, que descreve as placas e os locais. Posição correta.

## 7. Rodadas finais

Auditoria final de 22 de dezembro de 2026, feita depois da revisão de texto e da postagem curta, com a reprodução da lista no Astrobiology.com, a página do Task Book e os textos integrais e resumos abertos ao lado.

**Numeração.** Os números de parágrafo e as contagens das seções 1 a 6 (47 parágrafos, 5.750 palavras) são os da versão conferida na checagem. A revisão de texto levou a reportagem a 49 parágrafos e 6.165 palavras; com os ajustes desta auditoria, 6.174. Do parágrafo 1 ao 36 a numeração não mudou; o 5 passou a abrir com os três blocos da lista e manteve as datas fora de lugar. Os antigos 37 e 38 (remédios) viraram 37, 38 e 39 (o psi está agora no 38); os antigos 39 a 43 são os novos 40 a 44 (o auxílio ao grupo de Kolkowitz, antes no 41, está no 42; Vandergooten, no 43; Rogers, no 44). O antigo 44 virou o 45 (Kamkina, Cao e Chen) e parte do 46 (Fang e Tavakol, agora com Salman e Slominski, antes no 45); os olhos (Sportelli e Wostyn) ficaram no 47; o calendário e a síntese, no 48; o fecho, no 49. Os marcadores de figura continuam junto dos mesmos parágrafos: fig02 depois do 9, fig01 depois do 10, fig03 depois do 17, fig04 depois do 21, fig05 depois do 24, fig06 depois do 27, fig08 depois do 32 e fig07 depois do 35.

**O que a revisão de texto mudou.** A comparação frase a frase entre a versão conferida e a final deu 68 blocos de diferença, quase todos de forma: frases longas divididas, ponto e vírgula trocado por ponto, sujeitos e atribuições explicitados ("escrevem Kuldavletova e colegas", "Boles e colegas lembram", "Para Ganapathy e colegas", "alerta o texto"), os dois últimos parágrafos refeitos e o antigo parágrafo das revisões dividido por assunto (radiação, olhos). Acrescentou também explicações curtas: tesla, RNA mensageiro, PCR, *shotgun*, microscópio confocal, análise às cegas, princípio ativo, cromatografia, rastreamento Doppler de mão única, revisão de escopo, SANS, buracos negros de massa intermediária, modelo de controle ótimo e furos do "queijo suíço".

Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra a fonte. Números, nomes e datas seguem iguais aos da checagem. As 29 citações entre aspas continuam presentes; só a de Maric e colegas mudou, encurtada para "uma assinatura molecular semelhante à osteopenia", fiel a "collectively suggesting an osteopenic-like molecular signature" (Discussão). Conferidos também: "eixo hormonal do estresse" ("HPA axis engagement", Osabutey et al., Discussão); imagens de 24 animais analisadas às cegas ("n = 6 mice per group, 24 mice total", "blinded", legenda e Métodos); "predominavam os de bombas de efluxo" ("ARGs were dominated by multidrug efflux pump subunits", Boles et al., Resultados); "a observação feita em astronautas e pacientes" ("the cross-sectional observation in BV patients and astronauts", Kuldavletova et al., Discussão); a síntese do parágrafo 48, que confere com as conclusões dos três estudos ("older individuals may be more vulnerable", Kuldavletova et al.; "sex-informed CNS risk assessment", Osabutey et al.; "continuous rather than episodic bioburden management", Boles et al.).

Três frases tinham mudado de sentido e foram corrigidas nesta auditoria:
1. Parágrafo 14. Estava: "Pelo levantamento da equipe, só um trabalho anterior mediu o hipocampo de astronautas". Ficou: "Até onde a equipe sabe, [...]". Motivo: a fonte diz "To our knowledge" (Kuldavletova et al., Discussão); "levantamento" sugeria busca sistemática.
2. Parágrafo 10. Estava: "Antes do voo, o hipocampo esquerdo media uns 3,9 centímetros cúbicos". Ficou: "o hipocampo esquerdo típico do grupo media [...]". Motivo: o valor é a mediana pré-voo lida no gráfico, não a medida de cada astronauta (pendência 2).
3. Parágrafo 49. Estava: "quase todas vêm de laboratórios em terra". Ficou: "a maioria vem de laboratórios em terra, de modelos ou de revisões". Motivo: entre os 25 itens há uma proposta teórica, revisões, um capítulo de protocolos e uma palestra; quatro trazem dados colhidos em voo (Kuldavletova, Maric, Armstrong e Vandergooten).

Contexto externo acrescentado pela revisão depois da checagem, sem fonte nos arquivos, conferido nesta auditoria como conhecimento consolidado (confiança alta): *current awareness* como termo da biblioteconomia para serviços de alerta; o tesla como unidade de intensidade do campo magnético; RNA mensageiro como cópia de trabalho do gene; PCR como reação em cadeia da polimerase; *shotgun* como "espingarda"; o microscópio confocal, que foca um plano de cada vez; buracos negros de massa intermediária, entre os de origem estelar e os supermassivos; o "queijo suíço" de barreiras cujos furos raramente se alinham; a órbita baixa como a região da estação; o arXiv como repositório aberto. A "solução de menor esforço" do modelo de controle ótimo vem do resumo de Vandergooten et al. ("minimum effort").

Mudanças da revisão nos metadados, conferidas sem achado: editorial.json (linha fina e chamada para redes) e figuras.json (legendas de fig01, fig04 e fig08, só redação).

**Postagem curta e kit.** Conferidos número a número, nome a nome e citação a citação contra a matéria, a lista e os resumos. Correções:
1. post-blog.md, parágrafo 10. Estava: "assim como o único trabalho anterior a medir o hipocampo de astronautas". Ficou: "o único trabalho anterior conhecido a medir [...]". Motivo: "To our knowledge" (Kuldavletova et al., Discussão).
2. post-blog.md, parágrafo 15. Estava: "deixaram remédios 8 horas a 0,1 psi". Ficou: "8 horas perto de 0,1 psi (libra-força por polegada quadrada)". Motivo: o resumo dá "∼0.1 psi" (Brawley et al., Resumo), e a sigla não estava explicada.
3. kit.json, seo.titulo. Estava: "Hipocampo de astronautas perde 2% do lado esquerdo e abre lista da NASA". Ficou: "Hipocampo de astronautas perde em média 2% à esquerda e abre lista da NASA". Motivo: valor médio do grupo.
4. kit.json, primeiro título alternativo. Estava: "Lista da NASA reúne 25 artigos sobre o que o espaço faz com o corpo". Ficou: "Do hipocampo ao quase-vácuo: os 25 artigos da lista semanal da NASA". Motivo: a lista inclui micróbios, remédios, alimentos e um artigo de física.
5. kit.json, manchete do meta-texto. Estava: "ENCOLHEU EM MÉDIA 2% EM ÓRBITA". Ficou: "ENCOLHEU EM MÉDIA 2% APÓS MESES EM ÓRBITA". Motivo: a perda foi medida perto de cinco dias depois da volta.
6. editorial.json, linha_fina. Estava: "Perda de 2% no hipocampo esquerdo". Ficou: "Perda média de 2% [...]".
7. Contagens: editorial.json, estimativa_palavras, 6.165 → 6.174; kit.json, seo.contagem_palavras, 828 → 834 (seo.contagem_paragrafos segue 18).

Sem outro achado: aspas curvas em todos os textos; as duas citações da postagem (Kuldavletova et al., Discussão; Boles et al., Resumo, reproduzido na lista) são curtas e fiéis; ILMAH, PubMed e psi explicados; palavra-chave "hipocampo de astronautas" e as quatro secundárias presentes no texto; sem "segundo um novo estudo" e sem linha da revista, como pede a ficha para lista sem artigo próprio; "Saiba mais" igual a url_principal de fonte.json; estágio de publicação correto (o estudo do hipocampo saiu em 4 de setembro na npj Microgravity; a rede de relógios é proposta só simulada); meta-texto e briefing coerentes com a postagem (imagens antes dos parágrafos 1, 11 e 13). Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; veiculo_curto e licenca_curta presentes e publicáveis; oito créditos com autor, ano, revista, DOI e licença, no formato da ficha; nenhuma legenda cita número de figura do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta.

**Alterado por último sem nova conferência.** Nada além das correções desta seção, conferidas contra a fonte nesta mesma etapa, sem um terceiro leitor.

Estado final: reportagem com 6.174 palavras, 49 parágrafos e 8 figuras; postagem com 834 palavras e 18 parágrafos no corpo e 844 palavras contando intertítulo e "Saiba mais" (sem linha da revista); seis validadores (fonte, figuras, matéria, editorial, kit e postagem, esta com a opção de matéria sem artigo) APROVADOS, com 0 erro e 0 aviso.
