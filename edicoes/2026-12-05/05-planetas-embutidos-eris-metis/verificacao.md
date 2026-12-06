# VERIFICAÇÃO — Planetas embutidos com discos circumplanetários (VLT/ERIS e ELT/METIS)

Checagem feita em 6 de dezembro de 2026 sobre materia.md, figuras.json, editorial.json e fonte.json, contra o PDF integral do preprint arXiv:2612.04001v1 (16 páginas, lidas uma a uma, com tabelas e figuras conferidas na imagem da página), o abs.html do arXiv e o post do Astrobiology.com. "p. N" é a página do PDF.

## 1. Balanço

- Afirmações conferidas no texto: 388 (números, unidades, datas, nomes, instrumentos, instituições, atribuições, relações de causa e 13 citações entre aspas), mais as 18 legendas de figuras.json e os metadados de editorial.json e fonte.json.
- Resultado, pela minha contagem: 314 têm respaldo direto na fonte (texto, tabelas ou figuras) e 74 são contexto externo ou conta da redação (todas refeitas e mantidas, ver seção 5). Corrigi 8 erros ou imprecisões (7 no texto, 1 em legenda), atualizei 1 metadado e fiz 10 acréscimos de completude.
- As 13 citações diretas são traduções fiéis de frases existentes no artigo (p. 1, 2, 3, 5, 8, 9, 11 e 12). Nenhuma foi alterada.
- Todas as conversões e comparações foram refeitas: 140 pc = 456,6 anos-luz; 7 e 9 magnitudes = fatores 631 e 3.981; 50 magnitudes = 10²⁰; 8 magnitudes = 1.585; 1,5 e 2,5 magnitudes = 3,98 e 10; 4 magnitudes = 39,8; 11,85, 10,43 e 6,82 magnitudes = 54.954, 14.859 e 535; λ/D em 3,58 µm = 90 mas (8,2 m) e 18,9 mas (39 m); pico de Wien a 3.800 K = 0,76 µm; 10⁻³ e 10⁻² M☉ = 1,05 e 10,5 massas de Júpiter; uma Lua a cada 19,3 e 96,7 anos; raio de Hill = 4,30 au e disco de 2,58 au; luas galileanas = 2,07 × 10⁻⁴ massa de Júpiter; 10⁻¹⁰ M☉/ano = 1,05 × 10⁻⁷ massa de Júpiter por ano; 50 au a 140 pc = 0,357 segundo de arco; arcos de 0,113 e 0,452 segundo de arco; aberturas de 7,7, 7,6 e 12,7 au; 3 × 2 × 2 × 2 × 3 = 72 e 72 × 4 = 288. Todas batem com o texto.
- Validadores: materia APROVADO (5.915 palavras, 45 parágrafos, 18 figuras, 0 avisos), editorial APROVADO, figuras APROVADO, fonte APROVADO.

## 2. Correções (como estava → como ficou)

1. Banda L' e o alcance do ERIS (dois trechos). Estava: "na banda L', a única ao alcance dos dois instrumentos" e "Para o ERIS, que só alcança a banda L'". Ficou: "a única simulada para os dois instrumentos", "os três últimos simulados só para o METIS" e "Para o ERIS, simulado apenas na banda L'". Motivo: o próprio artigo diz que o imageador NIX vai da banda J à banda M, em 5 µm (p. 2), o que a matéria repete em outro parágrafo; o estudo apenas simulou o ERIS em L' (p. 3). Era contradição interna e erro de especificação do instrumento.

2. Planeta de 1 massa de Júpiter a 25 au. Estava: medianas que, "pelo que se lê no gráfico, passam um pouco de 10 magnitudes em L' e M'", sem dizer que o texto do artigo dá outro número. Ficou: "o texto do artigo fala em cerca de 30 magnitudes em L' e M', mas o gráfico correspondente, cujo eixo termina em 25, mostra medianas pouco acima de 10". Fonte: texto da Sect. 4.1.2 (p. 7) contra a Fig. C.1 (p. 14, medianas de cerca de 11). A matéria trocava em silêncio o número do texto pelo do gráfico.

3. Casos que o ERIS não recupera a 50 au. Estava: os dois ausentes são os de 0,25 massa de Júpiter com acreção baixa e disco pesado, "cujos contrastes ideais já ultrapassam o limite". Ficou: "cujos contrastes, os mais altos do grupo, ficam na altura do limite ou acima dele; o texto registra dois casos acima do limite nessa órbita". Motivo: medi os marcadores da Fig. 11 (p. 11); o contraste ideal do índice 16 fica em cerca de 10,6 magnitudes, mas o do índice 17 fica em cerca de 10,35, na altura da linha de 10,43 ou pouco abaixo. O texto (p. 10) só diz que há "two cases above" o limite.

4. Planeta de 0,5 massa de Júpiter nas bandas N a 25 au. Estava: afirmação da conclusão (p. 12) reproduzida sem ressalva. Ficou: acrescentado "embora o gráfico do apêndice traga valores recuperados pelo METIS para essa combinação". Motivo: na Fig. D.1 (p. 16), o índice 8 (0,5 massa de Júpiter, 4 × 10⁻⁷, 10⁻⁴, 10⁻² M☉, conforme a Tabela A.1, p. 13) tem símbolo do METIS nas quatro bandas, e as falhas listadas na Sect. 4.3 (p. 11) são todas de 0,25 massa de Júpiter.

5. Abertura. Estava: "Na poeira gelada só há dois focos de calor". Ficou: "destacam-se dois focos de calor". Motivo: a Sect. 3.1 (p. 3) registra também um aumento local de temperatura na lacuna, que a própria matéria cita adiante.

6. Estava: estruturas "em geral atribuídas" a planetas. Ficou: "frequentemente atribuídas". Fonte: "often attributed" (p. 1).

7. Estava: Cerro Armazones "a uns 20 quilômetros do Paranal". Ficou: "a pouco mais de 20 quilômetros". Motivo: contexto externo; o ESO fala em cerca de 20 km em textos antigos e em 23 km nos recentes, e as coordenadas dos dois cerros dão cerca de 22 km.

8. Legenda da fig10 (Fig. 10, p. 9). Estava: "a 60 graus o contraste piora cerca de 4 magnitudes, e mais para o planeta mais próximo da estrela". Ficou: "a 60 graus a mediana piora cerca de 4 magnitudes e, no modelo de exemplo, a piora é forte com o planeta a 25 au, menor a 50 au e inferior a 1 magnitude a 100 au". Motivo: no gráfico, o exemplo a 25 au sobe cerca de 3,5 magnitudes (de 8,5 para 11,9), menos que a mediana; a frase antiga dava a entender o contrário.

9. editorial.json: estimativa_palavras de 5550 para 5879 (wc -w do arquivo depois das edições).

## 3. Acréscimos de completude (dados da fonte que faltavam)

- "18 figuras e três tabelas" no parágrafo de apresentação (comentário do arXiv; contagem conferida no PDF).
- Sensibilidade do ERIS pode complementar e ampliar os achados do SPHERE (p. 2).
- Taxas de acreção conforme estimativas de Tanigawa e Tanaka, de 2016, e massas do disco circumplanetário baseadas em Szulágyi, de 2017, para planeta de massa joviana (p. 2).
- A 50 au, caixas mais largas, sobretudo em L', sinal de dependência de outros parâmetros (p. 5).
- Massa do disco circumplanetário ainda influi, sobretudo no infravermelho médio e em órbitas largas (p. 8).
- Massa do disco circunstelar na banda N: contraste com a lacuna quase inalterado a 25 au e bigodes maiores no contraste com a estrela para o disco pesado, a 25, 50 e 100 au (p. 8).
- Com acreção alta, a mediana varia mais de uma banda para outra (p. 9).
- Banda óptica de Krieger e Wolf (652 nm) sensível à massa do planeta (p. 10).
- Parágrafo novo (o 29º, com 128 palavras, logo depois do parágrafo sobre Krieger e Wolf) com as nuances da Sect. 4.2: massas planetárias maiores e acreção alta dão medianas menores nas bandas N que em L'; discos circumplanetários mais massivos reduzem as medianas em L' e M'; discos circunstelares mais massivos ampliam a dispersão nas bandas N (p. 10).
- Sorteio entre oito funções de espalhamento de ponto serve para imitar a instabilidade da imagem (p. 4).

## 4. Legendas e posição das figuras

As 18 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Só a da fig10 precisou de correção (item 8). Conferi nas imagens: índices sem símbolo do ERIS na Fig. 11 (16 e 17) e na Fig. D.1 (todos menos 4 e 5); índices sem símbolo do METIS (16, 17, 18 e 21 em N1 e 16, 17 e 18 em N2 a 50 au; 16 e 17 nas quatro bandas a 25 au); símbolos presentes para os 24 índices na Fig. D.2. Os 18 marcadores [[FIGURA:id]] estão junto do parágrafo que trata do assunto; nenhum foi movido. A fig01 ilustra a abertura, que descreve exatamente a cena da Fig. 1; a explicação técnica da temperatura fica no parágrafo da malha de cálculo, sem figura própria.

## 5. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado por busca na web nesta checagem:
- ERIS no foco Cassegrain do UT4 (Yepun), primeira luz em 2022, no lugar de NACO e SINFONI (páginas do ESO e do MPE; Davies et al. 2023).
- ELT com espelho de 39 m no Cerro Armazones, ainda em construção em dezembro de 2026 (primeira luz do telescópio prevista para março de 2029, segundo anúncio do ESO de 2025); METIS é instrumento de primeira geração.
- Fedele, Bollati e Lodato (2023), sobre AS 209, é de Davide Fedele, do INAF-Arcetri.
- Sistema de van Capelleveen et al. (2025) é WISPIT 2 (arXiv:2508.19053, conferido na etapa anterior).
- PDS 70c relatado em 2019 (Haffert et al.) e disco circumplanetário de PDS 70c observado pelo ALMA em 2021 (Benisty et al.). Observação: já havia emissão associada ao planeta em dados do ALMA de 2019 (Isella et al.); a frase da matéria continua correta.
- Zhu (2015) é Zhaohuan Zhu, ApJ 799, 16.
- Imagem diferencial angular é de 2006 (Marois et al., ApJ 641, 556).

Confiança alta, fato consolidado ou conta refeita aqui: quatro telescópios de 8,2 m do VLT; óptica adaptativa e coronógrafo; PDS 70b em 2018; luas galileanas como herança de um disco circumplanetário; Sol a 5.772 K; Touro a cerca de 140 pc; órbitas de Urano, Netuno e borda do Cinturão de Kuiper; Saturno com 0,30 massa de Júpiter; estrelas T Tauri; janelas atmosféricas e fundo térmico perto de 10 µm; fórmula do raio de Hill.

Confiança média: "centenas de vezes por segundo" para a óptica adaptativa (ordem de grandeza correta; o ERIS trabalha com o sistema do UT4, que corrige até cerca de mil vezes por segundo); HD 135550 chamada de "estrela" (o artigo só fala em "archival HD135550 observations").

## 6. Pendências para o editor humano

1. Inconsistências internas do preprint, tratadas no texto com ressalva explícita ou evitadas. Vale conferir a versão final da A&A quando sair: (a) cerca de 30 magnitudes no texto contra cerca de 11 na Fig. C.1 para 1 massa de Júpiter a 25 au; (b) "50 magnitudes em L' e M'" a 100 au na Sect. 4.1.2 contra cerca de 48 e 33 na Fig. C.2 e na Sect. 4.1.1 (a matéria usa a Sect. 4.1.1); (c) medianas da banda N a 100 au de "cerca de 5 e cerca de 1" no texto contra cerca de 8 e 1,5 na figura (a matéria diz "segundo o texto"); (d) cerca de 9 magnitudes para 0,5 massa de Júpiter a 25 au no texto contra cerca de 8 na Fig. C.1; (e) não detecção de 0,5 massa de Júpiter a 25 au na conclusão contra a Fig. D.1; (f) "seven cases" de falha do METIS, que só fecha para 50 au (a matéria não usa o número); (g) resumo e conclusão dizem que o ERIS recupera sinal "at shorter orbital separations", o oposto do que a Sect. 4.3 mostra (a matéria segue a Sect. 4.3); (h) inclinação: texto dá 9 e 13 magnitudes, o gráfico mostra cerca de 8,1 e 12,5.
2. Maio et al. (2025): a busca na web indicou uma reanálise de 2026 (Latour et al., A&A) que atribui o candidato de HD 135344B a artefato de processamento. Não consegui abrir a fonte primária (rede restrita). A matéria diz apenas que o grupo "relatou um candidato", o que segue correto; decidir se cabe uma ressalva.
3. Contas da redação que não constam do artigo e aparecem sem a marca "cálculo nosso": raio de Hill de 4,3 au, Lua a cada 19 e 97 anos, limites de difração de 90 e 19 mas, arcos de 0,11 e 0,45 segundo de arco, fatores de brilho das magnitudes. Estão corretas; avaliar se convém sinalizar.
4. Três leituras de gráfico permanecem no texto, sempre sinalizadas ("pelo que se lê no gráfico", "o gráfico do apêndice"): os dois casos sem sinal do ERIS a 50 au, a mediana de 1 massa de Júpiter a 25 au e o valor do METIS para 0,5 massa de Júpiter a 25 au.
5. Legendas das Figs. 5 e 6 do artigo diferem na massa do disco circunstelar (10⁻² e 10⁻³ M☉), embora o texto diga que são o mesmo modelo; a matéria e as legendas em português não citam essa massa.
6. Status de publicação: aceito na A&A, ainda sem volume e página; o DOI 10.1051/0004-6361/202660165 já redireciona para aanda.org. As citações são traduções nossas de frases do artigo, não declarações à imprensa.

## 7. Rodadas finais (6 de dezembro de 2026)

Os números de parágrafo e as contagens de palavras das seções anteriores são os da versão conferida na checagem. Depois dela o material passou pelas etapas abaixo; o estado final está no último item.

- Revisão de estilo da reportagem: 59 trechos reescritos para cumprir as regras de redação (conectivos proibidos, tamanho dos parágrafos, termos explicados no primeiro uso). Uma nova conferência dessas frases contra a fonte foi iniciada e interrompida a pedido do editor; se algum dado causar estranheza, vale o que está no artigo.
- Auditoria da postagem curta e do kit: todas as afirmações da postagem, do bloco de SEO, do meta-texto e do briefing de imagens foram conferidas contra a reportagem e contra a fonte, e as correções foram aplicadas.
- Revisão final de formato (texto, figuras, metadados e navegação do site), com os seguintes ajustes nesta matéria:
  - créditos das 18 figuras completados com o periódico, o identificador do arXiv e a licença (CC BY 4.0);
  - linha fina do bloco de SEO reduzida a uma frase;
  - postagem curta: parágrafo de autoria dividido em duas frases e cortes para o limite de 850 palavras (saíram a menção às luas de Júpiter, o nome do telescópio Yepun e a sigla INAF);
  - linha fina reduzida a uma linha, chamada para redes encurtada e tags unificadas com as do kit.
- Os cortes e ajustes da postagem curta feitos nessa última revisão não passaram por nova conferência contra a fonte.
- Estado final: reportagem com 6.197 palavras em 45 parágrafos e 18 figuras; postagem curta com 823 palavras em 18 parágrafos (850 com o intertítulo, a linha da revista e o «Saiba mais»). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros.
