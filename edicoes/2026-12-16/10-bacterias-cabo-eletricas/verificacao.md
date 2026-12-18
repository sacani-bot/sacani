# VERIFICAÇÃO — matéria 10 (bactérias-cabo sob o microscópio eletrônico ultrarrápido) · edição de 16 de dezembro de 2026

Checagem adversarial feita em 18 de dezembro de 2026 contra o texto integral da versão preliminar dos autores no arXiv (arXiv:2510.02105v1, enviada em 2 de outubro de 2025, PDF de 18 páginas), suas cinco figuras abertas como imagem, as páginas 4 e 5 do PDF conferidas visualmente (equações 1 a 7), a página do arXiv (data, categorias, DOI relacionado, licença) e a cópia local do post do Astrobiology.com com o comunicado da Universidade do Arizona; "p. N" indica a página N desse PDF, e "§N", o N-ésimo parágrafo de texto da matéria (sem contar os marcadores de figura). A versão publicada no The Journal of Physical Chemistry B não foi lida.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas (números, unidades, datas, nomes, afiliações, atribuições, relações de causa e efeito, analogias com contas e 31 trechos entre aspas: 20 citações diretas traduzidas do artigo, 4 falas de Mohammed Hassan no comunicado, 2 títulos e 5 termos isolados). Todas as citações correspondem a frases existentes na fonte, sem supressão de condição.
- figuras.json: 5 legendas, 5 textos alternativos e 5 créditos (cerca de 60 afirmações), comparados com as legendas originais e com as imagens.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, tags, fontes, autoria, afiliações, veículo, DOI, datas, licença, financiamento).
- Total aproximado: 425 afirmações.
- Saldo: 10 erros ou imprecisões corrigidos (8 no texto e 2 nas legendas), 5 suavizações, 5 acréscimos de completude, 2 acréscimos de contexto externo e 2 ajustes de metadados. Os números centrais do estudo (3,6 eV e 23,1 eV; cerca de 15%; 3,9 para 5,1 eV; 3,6 para 4,2 eV; cerca de 13%; 23,1 para 22,2 eV; 287, 298 e 321 eV; 30 mW; cerca de 1,9 ps, 3 ps, 850 fs e 3,7 ps; 10% em 2 ps e 0,5 THz) conferem com a fonte.
- O texto continua com 44 parágrafos e passou de 5.552 para 5.732 palavras (contagem do validador, regravada em editorial.json); nenhum parágrafo passa de 160 palavras.
- Validadores, ao final: materia APROVADO (0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §42. Estava: "A versão preliminar não menciona DNA nem computação quântica". Ficou: "A versão preliminar não fala em rastrear elétrons no DNA nem em computação quântica". Motivo: o preprint menciona DNA duas vezes, nas nanoestruturas de DNA estudadas por microscopia eletrônica ultrarrápida (p. 2) e nos espectros de biomoléculas "e.g. protein, DNA" (p. 4); a própria matéria cita os dois trechos em §18 e §40. O que falta no preprint é a linha de pesquisa com DNA e computação quântica descrita no comunicado.
2. §19. Estava: "num campo de uns 10 micrômetros de lado". Ficou: "num campo de uns 9 micrômetros de lado". Motivo: na micrografia da figura 1A (p. 14), a barra de 2 μm mede 113 pixels e o campo, de 500 a 530 pixels, o que dá de 8,9 a 9,3 μm (conta na seção 5).
3. §6. Estava: "uma equipe encabeçada por Christian Pfeffer, da mesma universidade, apontou os responsáveis". Ficou: "um artigo assinado em primeiro lugar por Christian Pfeffer, da mesma universidade, apontou os responsáveis". Motivo: Pfeffer é o primeiro autor do artigo de 2012 (ref. 45, p. 11), o que não faz dele o líder do grupo; a liderança não consta da fonte.
4. §18. Estava: "a rede de nanofibras foi iluminada em seis potências, de 0 a 50 miliwatts (mW)". Ficou: "a rede de nanofibras foi medida em seis potências do laser, de 0, sem luz, a 50 miliwatts (mW)". Motivo: 0 mW é a medida sem iluminação, ponto de referência das figuras 1C a 1H (p. 4, p. 14).
5. §15. Estava: "O pulso de bombeamento [...] sai de um laser OPCPA". Ficou: "nasce da propagação não linear da saída de um laser OPCPA". Motivo: "generated through nonlinear propagation of the output pulse from the OPCPA laser system" (p. 3). No mesmo parágrafo, "o dobro da espessura de um fio de cabelo grosso" passou a "perto do dobro" (conta na seção 5).
6. §36. Estava: "O pulso de laser faz vibrar os átomos da estrutura molecular, e essas ondas se propagam em picossegundos". Ficou: "O pulso de laser faz vibrar os átomos da estrutura molecular e gera ondas de vibração em escala de picossegundos". Motivo: a fonte diz "generating phonon waves on a picosecond timescale" (p. 8): fala da escala de tempo em que as ondas surgem, não de propagação.
7. §43. Estava: "falta medir a recuperação completa, além dos 25 picossegundos registrados". Ficou: "além dos 20 picossegundos do último ponto do gráfico". Motivo: na figura 5 (p. 18), o último ponto medido está em 20 ps; só o eixo e a curva de ajuste chegam a 25 ps.
8. §30. Estava: "leitura que os gráficos por região não deixam tão nítida, na avaliação da reportagem". Ficou: "leitura que os gráficos por região não confirmam. Neles, pela leitura da reportagem, o nitrogênio sem laser aparece mais baixo nas duas regiões da membrana do que nas quatro do centro, e o oxigênio tem o valor mais alto na região 1, sobre a membrana." Motivo: nos gráficos 3H e 3I (p. 16), em 0 mW, o nitrogênio vale cerca de 4,4 e 4,7 mil nas regiões 1 e 3 (membrana) contra 5,7 a 8,2 mil nas regiões 2, 4, 5 e 6 (centro), e o oxigênio tem o máximo, cerca de 5,3 mil, na região 1; os gráficos contrariam o enunciado da p. 6 para nitrogênio e oxigênio (para o carbono, confirmam).
9. Legenda da fig05. Estava: "Os dois sinais caem cerca de 8% a 10% em um ou dois picossegundos". Ficou: "em menos de 2 picossegundos". Motivo: as quedas têm escalas de cerca de 850 fs (pico de plasmon) e 1,9 ps (pico dos elétrons π) (p. 7).
10. Legenda da fig03. Estava: "em unidades arbitrárias (multiplicadas por mil)". Ficou: "em milhares de unidades arbitrárias". Motivo: o eixo traz o fator "10^x3" (p. 16), ou seja, os valores lidos devem ser multiplicados por mil; a redação anterior sugeria que as unidades tinham sido multiplicadas.

### Suavização

11. §2. Estava: "Num segundo teste, a condução caiu perto de 10%". Ficou: "a condução estimada caiu perto de 10%". Motivo: o que se mediu foi a área do pico de 3,6 eV; a ligação com a condução é interpretação dos autores (p. 7, p. 8), e o resto da matéria (§44) e a linha fina já falam em condução estimada.
12. §10. Estava: "um conjunto crescente de evidências indica que o transporte". Ficou: "sugere". Motivo: "an emerging body of evidence suggests" (p. 2).
13. §43. Estava: "Estudos já investigaram a participação de hemes com ferro". Ficou: "a possível participação". Motivo: "the possible involvement of Fe-containing hemes" (p. 8).
14. §28. Estava: "o rendado que domina os mapas de carbono reproduz o filme de carbono que sustenta a amostra, enquanto o nitrogênio, que esse suporte não contém". Ficou: "o rendado que domina os mapas de carbono, e que aparece também, mais apagado, nos de oxigênio, reproduz o filme de carbono [...], enquanto o nitrogênio, que esse suporte em princípio não contém". Motivo: a composição do filme de suporte não está na fonte (inferência da redação), e o rendado aparece também nos mapas de oxigênio (figuras 2C e 3F, p. 15 e 16), sinal de que o suporte contribui para mais de um elemento.
15. §23. Estava: "Pelas contas da reportagem, com os valores sem laser e em 50 mW, 1,5 × 3,9 ÷ 5,1". Ficou: "com a área de 50 mW lida no gráfico (1,5) e as larguras sem laser e em 50 mW, 1,5 × 3,9 ÷ 5,1". Motivo: o fator 1,5 não está escrito no texto; é leitura da figura 1C (p. 14).

### Completude

16. §15. Acrescentada a duração estimada do pulso de bombeamento, "com duração estimada em 20 femtossegundos", no ponto em que o laser é descrito (p. 3); antes, o dado só aparecia na abertura, sem o "estimada".
17. §21. Acrescentado: "Mais adiante, na discussão, os autores escrevem que a densidade de elétrons π cresce em proporção à intensidade do laser, o que não combina com essa saturação." Motivo: inconsistência interna entre "increases proportionally with laser intensity" (p. 8) e "increases exponentially [...] up to 30 mW, after which it saturates" (p. 4).
18. §26. Acrescentado: "no gráfico, o percurso é em zigue-zague e já marca 22,2 eV em 10 mW". Motivo: a figura 1H (p. 14) mostra a posição do pico de plasmon em cerca de 23,1, 22,2, 22,8, 22,5, 22,5 e 22,2 eV; o texto só cita os extremos.
19. §28. Acrescentado: "No mapa de nitrogênio de 40 mW, porém, surge um rendado brilhante que destoa dos vizinhos e que o texto não comenta." Motivo: figura 2B (p. 15); o padrão não é discutido na fonte.
20. Legenda da fig04. Acrescentado que o terceiro pico do carbono "se desloca até 3 eV para energias maiores" e que o do oxigênio "se desloca para energias menores". Motivo: legenda original ("C3 exhibits a blueshift of up to 3 eV"; o pico do oxigênio "becomes redshifted", p. 17).

### Contexto externo acrescentado

21. §38. Estava: "Hassan é herdeiro direto dessa escola". Ficou: "Hassan fez pós-doutorado com Zewail no Caltech a partir de 2013". Motivo: a frase anterior era vaga; o fato concreto foi confirmado em resultado de busca (perfil de Hassan na Universidade do Arizona: pós-doutorado no Departamento de Química e Engenharia Química do Caltech, de 2013 a 2017, com Zewail como mentor). O ano final não entrou porque Zewail morreu em 2016.
22. §39. Acrescentado: "Krausz foi o orientador do doutorado de Hassan, feito no Instituto Max Planck de Óptica Quântica e na Universidade Ludwig Maximilian de Munique, na Alemanha." Motivo: liga o Nobel de 2023 citado no parágrafo à formação do autor correspondente; confirmado no mesmo perfil, por resultado de busca (ver pendência 6).

### Metadados

23. editorial.json, chamada para redes. Estava: "viram pulsos de laser mudarem a química e a condução dessas fibras em picossegundos". Ficou: "viram pulsos de laser mudarem a química dessas fibras e, em picossegundos, a condução estimada". Motivo: as mudanças químicas foram medidas no primeiro experimento, de efeito permanente e sem resolução temporal (p. 6 e 7); só o sinal ligado à condução foi acompanhado em picossegundos (p. 7).
24. editorial.json, estimativa de palavras. Estava: 5552. Ficou: 5732 (número do validador).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado ou conta verificável; conferido por conhecimento de referência, por aritmética refeita na seção 5, pela ficha da coordenação ou por resultado de busca):

- Upper Newport Bay como estuário protegido no sul da Califórnia (a fonte diz "Upper Newport Bay Conservation Area", p. 3); filamentos mais finos que um fio de cabelo; células de cerca de 3 micrômetros, apresentadas como suposição.
- The Journal of Physical Chemistry B como revista da Sociedade Americana de Química; DOI, título publicado e data do registro do DOI vêm da ficha da coordenação; o vínculo do arXiv com esse DOI ("Related DOI") foi conferido na página do arXiv.
- Nielsen e colegas, 2010, na Nature: correntes elétricas no sedimento marinho, grupo da Universidade de Aarhus (confirmado em resultado de busca: registro do PubMed e reportagem da Scientific American). Artigo de Pfeffer e colegas, 2012, na Nature 491 (ref. 45 da fonte, com El-Naggar entre os autores, p. 11); a origem dinamarquesa bate com o "Denmark" do comunicado.
- Família Desulfobulbaceae e gêneros candidatos Candidatus Electrothrix (sobretudo marinho) e Candidatus Electronema (água doce) (Trojan e colegas, 2016).
- Oxirredução; cadeia respiratória nas mitocôndrias em escala de nanômetros; periplasma como o espaço entre as membranas interna e externa.
- Grande Oxidação há cerca de 2,4 bilhões de anos e "quase metade" da história da Terra antes dela (conta na seção 5).
- Hidrogênio molecular na pluma de Encélado detectado pela Cassini (Waite e colegas, Science, 2017); Cassini-Huygens como missão de NASA, ESA e Agência Espacial Italiana.
- Geobacter sulfurreducens e os "nanofios microbianos" (Reguera e colegas, Nature, 2005); estudos de 2019 com filamentos de citocromos enfileirados; El-Naggar e colegas, PNAS, 2010, sobre os nanofios de Shewanella oneidensis.
- Autoclave, SDS (dodecil sulfato de sódio) como detergente, grade de 300 mesh.
- Princípio do microscópio eletrônico de transmissão, esquema bomba-sonda, fotografias de Eadweard Muybridge em 1878, emissão termiônica, OPCPA, infravermelho próximo de 800 nm.
- Definições de femtossegundo, picossegundo e attossegundo; elétron-volt; energia dos fótons visíveis e de 800 nm; ligações σ e π, sistemas conjugados, hibridização sp³ (diamante) e sp² (grafite); bordas K do carbono, do nitrogênio e do oxigênio na casa de 284, 401 e 532 eV; largura a meia altura; plasmon; fônon; tunelamento.
- Nome "modelo de Drude" para a fórmula σ = n e² τ / mₑ (a fonte usa a fórmula sem o nome, p. 4).
- Nobel de Química de 2000 (Heeger, MacDiarmid e Shirakawa, polímeros condutores); Nobel de Química de 1999 para Ahmed Zewail, egípcio-americano do Caltech, e a microscopia eletrônica em quatro dimensões; Nobel de Física de 2023 (Agostini, Krausz e L'Huillier).
- Frequência de relógio de processadores domésticos na casa de 5 GHz; transistores de silício com razão entre ligado e desligado de muitas ordens de grandeza, muito acima de 10%.
- Picômetro como bilionésimo de milímetro.

Confiança média:

- Pós-doutorado de Hassan com Zewail a partir de 2013 e doutorado orientado por Krausz (§38, §39): confirmados apenas pelo resumo de busca do perfil institucional (ver pendência 6).
- "Não se trata de extremófilas no sentido estrito, já que prosperam em sedimentos comuns, como os de estuários e lagoas costeiras" (§8): coerente com a literatura de bactérias-cabo; responde à marcação "extemophile" do Astrobiology.com.
- "Toda forma de vida conhecida obtém energia movendo elétrons de um doador para um receptor" (§9): generalização correta no sentido amplo das reações de oxirredução, incluídas a fermentação e a fotossíntese.
- Cena de abertura (§1), com o sulfeto "acumulado no escuro" e a corrente "por dentro de seres vivos": descrição genérica do metabolismo das bactérias-cabo, coerente com p. 2 e p. 7.

## 4. Pendências para o editor humano

1. Versão conferida: preprint arXiv:2510.02105v1 (2 de outubro de 2025), sem revisão por pares. A versão publicada no The Journal of Physical Chemistry B (DOI 10.1021/acs.jpcb.6c07114, título "Imaging of Ultrafast Electronic and Chemical Dynamics in Biological Systems") não foi lida, porque a página da editora pede verificação antirrobô; texto, números, figuras e a lista de autores podem ter mudado, e a data exata de publicação na revista não foi confirmada (o DOI foi registrado em 4 de dezembro de 2026, segundo a ficha). Várias inconsistências do preprint (itens 3 e 4) podem ter sido corrigidas na revista.
2. Licença e direitos das figuras: as cinco figuras vêm da versão do arXiv, sob CC BY 4.0 (conferido na página do arXiv), com o crédito da ficha. Não se sabe se a versão da revista é de acesso aberto; as figuras dela, se diferentes, não estão cobertas por essa licença.
3. Inconsistências da fonte já registradas na matéria: área do pico de 23,1 eV descrita como "approximately 22% of its original value" (p. 5) quando a figura 1F mostra cerca de 80% (provável troca por "queda de 22%", não confirmada); espectros "from 0 to 90 eV" (p. 4) contra eixo de 0 a 60 eV na figura 1B; equação 6 impressa invertida (p. 5); "proportionally with laser intensity" (p. 8) contra saturação (p. 4); alargamento não monotônico do pico de 3,6 eV (cerca de 6,6 eV em 10 mW); afirmações sobre as regiões de interesse sem laser contrariadas pelos gráficos 3H e 3I; pico N3 marcado na figura 4B e ausente do texto; queda das curvas da figura 5 começando antes do zero do eixo de atrasos.
4. Inconsistências da fonte não citadas na matéria: largura do pico de 23,1 eV cai "~13%" no texto (p. 5), mas cerca de 12% pela leitura da figura 1G (de 20,4 para 18,0 eV); a discussão diz que o pico π se recupera "in 3 ps" e que o de plasmon tem "similar temporal recovery behavior" (p. 8), enquanto os resultados falam em início da recuperação em cerca de 3 ps e recuperação mais lenta, de 3,7 ps, para o plasmon (p. 7); o laser cobriria "the entire cable bacterium, which is several micrometers in length" (p. 3), quando os filamentos têm escala de centímetros (p. 2); "bulk surface plasmon electrons" (p. 8) mistura plasmon de volume e de superfície; na figura 5A, as linhas tracejadas da marca "1.9 ps" ficam em cerca de −1,8 e +0,5 ps; a frase sobre o desvio para o vermelho do plasmon termina incompleta (p. 5–6); referências duplicadas (27 e 38; 50 e 68; 56 e 59).
5. Valores lidos em gráficos, e não escritos na fonte, presentes no texto ou nas legendas: área do pico π de cerca de 1,5 vez a inicial (figura 1C; usada na conta de §23 e na legenda da fig01, "sobe cerca de 50%"); 6,6 eV em 10 mW (1D); área do plasmon perto de 80% (1F; §26 e legenda da fig01); 22,2 eV já em 10 mW (1H); campo de cerca de 9 μm (1A); contagens de carbono (35,5 mil e 45,6 mil, "quase 30%"), nitrogênio (1,2 mil e menos de 0,2 mil) e oxigênio (1,3 mil e 0,14 mil), "quedas próximas de 90%" (3A–C); valores por região (3H–I); queda de 8% a 10% e patamar perto de 97% até 25 ps (figura 5 e legenda da fig05); deslocamentos de 2, 3 e 4 eV do pico do oxigênio (marcas da figura 4C).
6. Contexto confirmado só por resumo de busca: pós-doutorado de Hassan com Zewail no Caltech (2013 a 2017, segundo o perfil) e doutorado sob orientação de Ferenc Krausz no Instituto Max Planck de Óptica Quântica e na Universidade Ludwig Maximilian de Munique; filiação do grupo de 2010 à Universidade de Aarhus. Convém conferir no perfil institucional de Hassan antes de publicar.
7. Inferências da redação: as faixas escuras da micrografia seriam fragmentos das bainhas e o rendado, o filme de carbono de suporte (§19, §28); o suporte não conteria nitrogênio (§28); ao menos três fótons para a transição de 3,6 eV (§21); intensidade média de cerca de 1.600 sóis (§21); medida feita "num microscópio eletrônico da Universidade do Arizona, em Tucson" (§1), deduzida das afiliações e da referência à montagem; "2.6% seawater" lido como água do mar com 2,6% de sal (§12); "sem nenhuma célula viva" (§13), deduzido do tratamento com SDS, da secagem e do vácuo (p. 3, p. 6).
8. Comunicado da Universidade do Arizona contra o preprint (nada disso foi repetido na matéria como fato): chama o coautor de "Moh Elnagger, director of the Carnegie Science institute" (o PDF dá Mohamed Y. El-Naggar, da Universidade do Sul da Califórnia; o cargo não foi confirmado); chama Ligong Zhao de "statistics and data science Ph.D. student" (o PDF dá Física, Arizona, e o instituto de Xi'an); diz que a equipe "removed the protein fibers" (o preprint mediu bainhas extraídas com a rede de fibras); cita uma assinatura eletrônica ausente em amostras não condutoras e o mapeamento do limiar de dano pela luz, ausentes do preprint (a matéria diz isso em §33); cita só a Fundação Moore (o PDF cita também a Fundação Keck). A imagem de destaque do post ("living wires", crédito "Courtesy Moh Elnagger/Carnegie Science Institute") não vem do artigo e não foi usada. O cargo de "professor associado" de Hassan vem do comunicado e é coerente com o perfil institucional encontrado na busca.
9. Endereços que não abriram ou não foram abertos: página da revista em pubs.acs.org (verificação antirrobô; não tentada nesta etapa); astrobiology.com (não aberto, por instrução; usada a cópia local do post); comunicado original da Universidade do Arizona (não está na pasta de fontes; uma busca indica uma versão no EurekAlert, não aberta), de modo que data e autoria do texto original não foram conferidas.

## 5. Contas refeitas

- 20 femtossegundos = 20 × 10⁻¹⁵ s; um milionésimo (10⁻⁶) de bilionésimo (10⁻⁹) é 10⁻¹⁵: "20 milionésimos de bilionésimo de segundo" está certo (§1).
- 2 picossegundos = 2 × 10⁻¹² s = 2 trilionésimos de segundo (§2, §44).
- Corrente humana (§7): 1 cm = 10.000 μm; 10.000 ÷ 3 ≈ 3.333 células; 3.333 × 1,70 m ≈ 5.667 m ≈ 5,7 km, "quase 6 quilômetros".
- Grande Oxidação (§9): 4,54 − 2,4 = 2,14 bilhões de anos antes dela; 2,14 ÷ 4,54 ≈ 0,47, "quase metade" da história da Terra.
- Nanofios contra bactérias-cabo (§11): cerca de 10 μm contra 1 cm = 10.000 μm, razão de cerca de 1.000, "mil vezes maiores ou mais".
- Mancha do laser (§15): fio de cabelo grosso de cerca de 100 a 120 μm (faixa humana típica de 50 a 180 μm); 200 ÷ 110 ≈ 1,8, "perto do dobro" (o texto dizia "o dobro").
- Attossegundo (§16): 10⁻¹⁸ s = 10⁻⁹ × 10⁻⁹, "bilionésimos de bilionésimo"; a luz percorre 3 × 10⁸ m/s × 10⁻¹⁸ s = 3 × 10⁻¹⁰ m = 0,3 nm, da ordem de um átomo. Picossegundo contra attossegundo: 10⁻¹² ÷ 10⁻¹⁸ = 10⁶, "um milhão de vezes mais grossa".
- Elétron-volt (§17): 1 eV ≈ 1,602 × 10⁻¹⁹ J. Fótons visíveis: 1.240 eV·nm ÷ 750 nm ≈ 1,65 eV e 1.240 ÷ 380 ≈ 3,26 eV, "entre 1,6 e 3,3 eV". Fóton de 800 nm: 1.239,8 ÷ 800 ≈ 1,55 eV.
- Campo da micrografia (§19): barra de 2 μm = 113 pixels, logo 56,5 pixels por micrômetro; campo de 500 a 530 pixels ÷ 56,5 ≈ 8,9 a 9,3 μm, "uns 9 micrômetros".
- Excitação multifotônica (§21): 2 × 1,55 = 3,10 eV < 3,6 eV; 3 × 1,55 = 4,65 eV > 3,6 eV, "ao menos três".
- Intensidade média (§21): área da mancha = π × (100 × 10⁻⁶ m)² ≈ 3,14 × 10⁻⁸ m²; 0,050 W ÷ 3,14 × 10⁻⁸ m² ≈ 1,59 × 10⁶ W/m²; Sol ao meio-dia ≈ 1.000 W/m²; razão ≈ 1.600.
- Alargamento do pico π (§22): 5,1 ÷ 3,9 ≈ 1,31 (31% mais largo); deslocamento de 4,2 − 3,6 = 0,6 eV.
- Estimativa de condutividade (§23): (A₅₀/A₀) × (E₀/E₅₀) = 1,5 × 3,9 ÷ 5,1 = 5,85 ÷ 5,1 ≈ 1,147, alta de cerca de 15%. Com a equação 6 como impressa: (A₀/A₅₀) ÷ (E₀/E₅₀) = 0,667 ÷ 0,765 ≈ 0,87, que daria queda de cerca de 13%; logo, a equação está invertida e o resultado publicado usa a forma correta.
- Pico de 23,1 eV (§26): área final de cerca de 0,795 = queda de cerca de 20%, "um quinto"; 22% do valor original seria 0,22, incompatível com o gráfico. Largura: 18,0 ÷ 20,4 ≈ 0,88, queda de cerca de 12% (texto: cerca de 13%). Deslocamento: 23,1 − 22,2 = 0,9 eV.
- Contagens por elemento (§29): carbono 45,6 ÷ 35,5 ≈ 1,285, alta de 28,5%, "quase 30%"; nitrogênio 0,17 ÷ 1,23 ≈ 0,14, queda de 86%; oxigênio 0,14 ÷ 1,30 ≈ 0,11, queda de 89%; "quedas próximas de 90%".
- Picossegundo e anos (§35): 10¹² s ÷ (365,25 × 86.400 s ≈ 3,156 × 10⁷ s por ano) ≈ 31.688 anos, "cerca de 31.700 anos".
- Figura 5 (legenda da fig05, §35): mínimo do pico π ≈ 0,905, queda de cerca de 9,5%; mínimo do plasmon ≈ 0,92, queda de cerca de 8%; patamar ≈ 0,967, "perto de 97%".
- Terahertz (§37): 1 ÷ (2 × 10⁻¹² s) = 5 × 10¹¹ Hz = 0,5 THz = 500 GHz; 500 ÷ 5 = 100, "cerca de cem vezes" um processador de 5 GHz.
- Picômetro (§40): 10⁻¹² m = 10⁻⁹ mm, "bilionésimos de milímetro".

## 6. Figuras

Todas as cinco figuras do PDF (Fig. 1 a Fig. 5, p. 14 a 18) estão em figuras.json, na ordem do artigo, com o crédito pedido pela ficha: "Crédito: Zhao, Sennary et al. (2025), preprint arXiv:2510.02105, publicado depois no The Journal of Physical Chemistry B · CC BY 4.0". Os recortes estão completos (eixos, rótulos e painéis inteiros). As legendas não citam outras figuras pelo número do artigo, e as legendas originais em figuras.json conferem com o PDF.

- fig01 (Fig. 1, p. 14): legenda conferida com a imagem (micrografia com barra de 2 μm; espectros de 0 a 60 eV para 0 a 50 mW; picos marcados em 3,6 e 23,1 eV; painéis C a E em preto e F a H em vermelho). Os valores "sobe cerca de 50%" e "perto de 80%" são leituras dos painéis C e F, coerentes com o texto da matéria (ver pendência 5). Sem correção. Marcador depois de §18, que apresenta os espectros de baixa perda; §19 descreve a micrografia, e §20 a §26 discutem os painéis. Posição correta.
- fig02 (Fig. 2, p. 15): legenda conferida (mapas em perspectiva; carbono em vermelho, nitrogênio em amarelo, oxigênio em ciano; espectros acima de cada mapa; seta de potência crescente; barras de 2 μm). O mapa de nitrogênio de 40 mW destoa dos vizinhos (acrescentado em §28, não na legenda). Sem correção. Marcador depois de §27 (mapeamento elementar); §28 descreve a figura. Posição correta.
- fig03 (Fig. 3, p. 16): corrigida a expressão do fator de escala do eixo. Conferidos: carbono estável até 20 mW e em alta depois; nitrogênio e oxigênio em queda; regiões 1 e 3 na membrana e 2, 4, 5 e 6 no centro; barras de 2 μm. Marcador entre §29 (contagens, painéis A a C) e §30 (regiões de interesse, painéis D a I). Posição correta.
- fig04 (Fig. 4, p. 17): legenda conferida (eixos de cerca de 280 a 408 eV, 393 a 425 eV e 530 a 620 eV; potência crescendo de cima para baixo; picos C1, C2, C3, N1, N2, N3 e O1; tracejados cinza); acrescentados os deslocamentos de C3 e O1. Marcador depois de §31 (picos do carbono); §32 trata de nitrogênio e oxigênio. Posição correta.
- fig05 (Fig. 5, p. 18): legenda conferida (atrasos de −5 a 25 ps; pontos pretos e vermelhos; barras de erro de cinco varreduras; ajustes biexponenciais; marca de 1,9 ps); corrigida a escala de tempo da queda. Marcador depois de §34 (segundo experimento); §35 descreve as curvas. Posição correta.
- Textos alternativos (alt) das cinco figuras conferidos com as imagens; sem correção.
