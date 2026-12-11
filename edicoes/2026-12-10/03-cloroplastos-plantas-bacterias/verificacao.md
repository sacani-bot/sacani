# VERIFICAÇÃO — matéria 03 (ribossomos do cloroplasto e das cianobactérias) · edição de 10 de dezembro de 2026

Checagem adversarial feita em 11 de dezembro de 2026 contra o PDF completo do artigo de Pearce et al. na Nature Plants (33 páginas, com as figuras de dados estendidos e o Reporting Summary), contra o texto do comunicado do John Innes Centre republicado pelo Astrobiology.com e contra o dossiê da matéria; "p. N" é a página N desse PDF, e "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações checadas (números, unidades, datas, nomes, instituições, atribuições, relações de causa, citações entre aspas e verbos de certeza), parágrafo por parágrafo, nos 45 parágrafos.
- figuras.json: 15 legendas (cerca de 80 afirmações), 15 créditos e a posição dos 15 marcadores; cada legenda foi comparada com a legenda original e com a imagem extraída.
- editorial.json e fonte.json: cerca de 35 itens (título, linha fina, chamada, autores, instituições, veículo, DOI, licença, datas, fontes).
- Total aproximado: 460 afirmações.
- Saldo: 15 erros e imprecisões corrigidos (12 na matéria e 3 nas legendas), 5 suavizações, 9 acréscimos de completude, 3 itens de contexto externo acrescentados e confirmados, 1 metadado atualizado e 1 marcador de figura movido. Nenhum número da matéria estava trocado em relação à fonte; os erros eram de atribuição, de precisão de termos e de afirmações absolutas demais.
- Validadores ao fim da checagem: `materia` APROVADO (5.898 palavras, 45 parágrafos, 15 figuras, nenhum aviso); `editorial` APROVADO; `figuras` APROVADO (15 figuras); `fonte` APROVADO. A estimativa_palavras do editorial.json foi regravada com 5.898.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §3. Estava: "comparados com estruturas de outros grupos para os cloroplastos do espinafre e da alga verde *Chlamydomonas reinhardtii*". Ficou: "comparados com estruturas anteriores dos cloroplastos do espinafre, obtidas por outros grupos, e da alga verde *Chlamydomonas reinhardtii*". Motivo: a estrutura de *Chlamydomonas* (Waltz et al. 2026, ref. 13) tem como primeiro autor Florent Waltz, que assina o estudo novo; só as do espinafre são de outros grupos (p. 2, p. 16; ficha de apuração).
2. §16. Estava: "metade das partículas do conjunto sem detergente". Ficou: "metade das partículas do conjunto sem CHAPSO". Motivo: segundo os Métodos, uma das amostras da mostarda foi rompida com 2% de Triton X-100, um detergente; o que separa os conjuntos na figura é o CHAPSO (p. 13; Extended Data Fig. 1c, p. 21).
3. §16. Estava: "e um décimo tinha também o fator de reciclagem RRF", logo depois da frase sobre os ribossomos que traduziam, o que dava a entender que eram ribossomos em tradução. Ficou: "e um décimo era de ribossomos parados que traziam também o fator de reciclagem RRF". Motivo: a classe de 10% é de ribossomos parados com PSRP1, RNA transportador no sítio E e RRF (p. 2; p. 14; Extended Data Fig. 1h, p. 21).
4. §7. Estava: "o S é o svedberg, unidade de velocidade de sedimentação numa ultracentrífuga". Ficou: "o S é o svedberg, unidade que mede a rapidez com que a partícula sedimenta numa ultracentrífuga". Motivo: o svedberg é unidade de coeficiente de sedimentação (tempo, 10⁻¹³ s), não de velocidade (contexto externo consolidado).
5. §9. Estava: "Por volta de 2000, trabalhos de proteômica de Yamaguchi e Subramanian". Ficou: "Entre 2000 e 2003, trabalhos de proteômica de Yamaguchi e Subramanian". Motivo: os trabalhos citados são de 2000 (refs. 4 e 5) e de 2003 (ref. 7) (p. 1; p. 16).
6. §18. Estava: "*Gloeomargarita*, descrita em microbialitos do lago Alchichica". Ficou: "*Gloeomargarita*, isolada de microbialitos do lago Alchichica". Motivo: a cepa foi isolada de microbialitos do lago em 2007 e descrita formalmente em 2017 (contexto externo; confirmado por busca).
7. §25. Estava: "Nas Poales, ordem de gramíneas como o arroz e o milho". Ficou: "Nas Poales, ordem que reúne as gramíneas, como o arroz e o milho". Motivo: as Poales incluem outras famílias além das gramíneas; o artigo fala no "clado Poales das monocotiledôneas" (p. 12).
8. §30. Estava: "AlphaFold 3, programa de inteligência artificial do Google DeepMind". Ficou: "AlphaFold 3, programa de inteligência artificial do Google DeepMind e da Isomorphic Labs". Motivo: o AlphaFold 3 foi publicado por autores das duas empresas (Abramson et al., Nature, 2024; contexto externo confirmado por busca).
9. §31. Estava: "As pontas de cL38 que tocam bL21c se conservam nas plantas terrestres." Ficou: "Os aminoácidos da ponta final de cL38 que tocam bL21c são muito conservados nas plantas terrestres." Motivo: o artigo fala só dos resíduos C-terminais de cL38, "highly conserved among land plants" (p. 5; Fig. 4c, p. 8).
10. §33. Estava: "nasceu de uma duplicação do gene mitocondrial". Ficou: "nasceu de uma duplicação do gene de bTHXm". Motivo: o artigo propõe duplicação do gene da versão mitocondrial da proteína ("bTHXm gene duplication event"), não de um gene do genoma da mitocôndria (p. 6).
11. §34. Estava: "mas o esquema final a põe no ancestral das plantas terrestres". Ficou: "mas a discussão e o esquema final a põem no ancestral das plantas terrestres". Motivo: além da Fig. 8, a Discussão diz que cL37, cS22 e bTHXc surgiram no ancestral comum das plantas terrestres (p. 7; p. 12).
12. Legenda de fig02. Estava: "e a proteína bS24, exclusiva das cianobactérias". Ficou: "e a proteína bS24, típica das cianobactérias e ausente dos cloroplastos de plantas". Motivo: bS24 também aparece em clorófitas de ramificação precoce (ordem Pseudoscourfieldiales) (p. 2; Extended Data Fig. 3a, p. 25).
13. Legenda de fig06. Estava: "o fator equivalente, PSRP1, aparece com RRF (magenta) em sítio parecido". Ficou: "o fator equivalente, PSRP1, aparece com RRF (magenta), que ocupa um sítio parecido com o de Balon". Motivo: a frase deixava ambíguo a que sítio o RRF se parece; a Fig. 6a mostra RRF e Balon em sítios semelhantes (p. 10; p. 12).
14. Legenda de fig08. Estava: "na origem do cloroplasto (endossimbiose)". Ficou: "na origem do cloroplasto (endossimbiogênese)". Motivo: a figura e o artigo nomeiam a etapa "Endosymbiogenesis", a passagem da cianobactéria livre à organela (p. 12).
15. §14. Estava: "A mostarda rendeu dois conjuntos de dados, e a diferença entre eles foi o CHAPSO". Ficou: "e o contraste principal entre eles foi o CHAPSO". Motivo: segundo os Métodos, as duas amostras também diferiram na lise (com e sem Triton X-100) e no congelamento prévio (p. 13); a frase era absoluta demais.

### Suavização

16. §22. Estava: "sinal de que se danifica na superfície entre a água e o ar". Ficou: "sinal de que tende a se danificar na superfície entre a água e o ar". Motivo: o artigo diz "prone to damage" (p. 3).
17. §38. Estava: "de modo a impedir o duplex de Shine–Dalgarno". Ficou: "numa posição que deve impedir a formação do duplex de Shine–Dalgarno". Motivo: o artigo diz "in a way expected to prevent" e chama a hipótese de especulação (p. 7).
18. §45. Estava: "antes de haver folhas, flores ou qualquer coisa verde em terra firme". Ficou: "antes de haver folhas, flores ou plantas em terra firme". Motivo: afirmação absoluta sem respaldo; há indícios de comunidades microbianas fotossintéticas em terra firme muito antigas (contexto externo).
19. §45. Estava: "discute se a complexidade biológica depende de fusões raras como a que criou o cloroplasto". Ficou: "como as que deram origem à mitocôndria e ao cloroplasto". Motivo: o debate sobre a raridade da complexidade gira sobretudo em torno da origem da célula eucariótica e da mitocôndria; o artigo não trata do tema (contexto externo).
20. §28. Estava: a citação parafraseada terminava em "contra a sugestão anterior de que teria evoluído para ajudar no envio de proteínas aos tilacoides". Ficou: "... aos tilacoides ou para oferecer uma saída alternativa". Motivo: a frase original tem as duas hipóteses descartadas, "to support thylakoid targeting or to provide an alternative exit channel"; a paráfrase suprimia uma (p. 5).

### Completude

21. §7. Acrescentado "mais um pequeno 4,5S nos cloroplastos de plantas" na lista dos RNAs da subunidade maior. Motivo: o modelo da mostarda inclui o RNA 4,5S (p. 15).
22. §14. Acrescentado, para o conjunto sem CHAPSO, "18.138 de 18.788 micrografias" e o mapa de consenso de 2,68 ångström. Motivo: dados do fluxograma (Extended Data Fig. 1c, p. 21).
23. §17. Acrescentado que um gene de bS23c aparece no genoma do cloroplasto de *Mesostigma viride*, alga estreptófita de ramificação precoce. Motivo: Extended Data Fig. 3a, legenda (p. 25).
24. §27. Acrescentado que, na maioria das angiospermas, glutamatos conservados enfileirados num lado da hélice de uL29c podem tocar a proteína que emerge ou fatores que se prendem ali. Motivo: p. 5.
25. §30. Acrescentado que a previsão de interação tem confiança baixa na jojoba (*Simmondsia chinensis*) e em *Oxyria digyna*. Motivo: Extended Data Fig. 5f (p. 27).
26. §36. Acrescentado "o que sugere que Balon reconheça uma conformação do ribossomo estabilizada por LrtA". Motivo: p. 9.
27. §39. Acrescentado "apesar de indícios anteriores desses pares em cianobactérias em hibernação". Motivo: p. 9 (ref. 45).
28. §43. Acrescentado o depósito dos mapas, modelos, micrografias e dados de espectrometria em bancos públicos (EMDB, PDB, EMPIAR e PRIDE). Motivo: Data availability (p. 16) e Reporting Summary (p. 32).
29. Legenda de fig08. Acrescentado que, nas Caryophyllales, entra a troca de uL23c por uma versão de origem eucariótica e que os quadros registram marcas químicas do RNA ganhas e perdidas. Motivo: o que a Fig. 8 mostra (p. 12).
### Contexto externo acrescentado

30. §30. "e da Isomorphic Labs" (item 8). Confirmado por busca: o artigo do AlphaFold 3 (Abramson et al., Nature, 2024) é de autores do Google DeepMind e da Isomorphic Labs.
31. §30. Nome popular "jojoba" para *Simmondsia chinensis* (item 25). Conhecimento consolidado; a figura grafa "Simondsia".
32. §45. Menção à mitocôndria no debate sobre fusões raras (item 19). Conhecimento consolidado.

### Metadados

33. editorial.json: estimativa_palavras de 5729 para 5898, número do validador.
34. materia.md: marcador [[FIGURA:fig14]] movido de depois do §33 para depois do §34 (ver a seção 6).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado por busca nesta checagem:
- Mereschkowski propôs a origem simbiótica do cloroplasto em 1905, e Lynn Margulis (então Lynn Sagan) retomou e ampliou a ideia em 1967 (§4).
- *Gloeomargarita lithophora* foi isolada de microbialitos do lago Alchichica, no México (§18).
- Balon foi descrito em 2024 (Helena-Bueno et al., Nature) na bactéria *Psychrobacter urativorans*, adaptada ao frio (§36). O artigo dá a referência de 2024; o "adaptada ao frio" vem da busca.
- AlphaFold 3: Google DeepMind e Isomorphic Labs (§30).
- Luz solar plena por volta de 2.000 micromols de fótons por metro quadrado por segundo (faixa citada de 1.500 a 2.500), base da conta "uns 2,5% do sol a pino" (§12).

Confiança alta, conhecimento consolidado:
- Nobel de Química de 2017 para Dubochet, Frank e Henderson pela criomicroscopia (§14); sequência de Shine–Dalgarno descrita em 1974 (§21); Grande Evento de Oxidação há cerca de 2,4 bilhões de anos; oxigênio e ozônio como bioassinaturas, com a ressalva de falsos positivos (§8).
- Subunidade grande da rubisco e proteína D1 do fotossistema II codificadas no cloroplasto (§6, sinalizado no texto como fora do artigo).
- Composição das Caryophyllales (beterraba, quinoa, amaranto, cactos, cravos, *Nepenthes*, *Drosera*), saguaro (*Carnegiea gigantea*) e pitaia (*Selenicereus undatus*) (§29, §30); brássicas e repolho; eudicotiledôneas como maior grupo de angiospermas; briófitas como musgos e hepáticas (§10, §25).
- PCC como coleção de culturas do Instituto Pasteur; *Synechocystis* PCC 6803 de água doce (§12); Diamond Light Source como síncrotron nacional britânico (§2); acetato de uranila na coloração negativa; grades UltrAuFoil de ouro; gelo vítreo; detector K3 que conta elétrons (§13); Percoll como suspensão de sílica (§11).
- Ångström, ligação carbono–carbono de cerca de 1,5 Å, fio de cabelo de cerca de 80 micrômetros (§15); túnel de saída da ordem de 100 Å (§26); edição de RNA em organelas de plantas terrestres (§15); papel protetor dos fatores de hibernação (§36); domínio OB (§20); convenção de nomes das proteínas ribossômicas (§19, ref. 18 do artigo).

Confiança média:
- "uns 20 nanômetros de diâmetro" para o ribossomo (§1): o ribossomo bacteriano 70S mede cerca de 20 a 25 nm; ordem de grandeza segura, valor arredondado.
- "Boa parte da reposição sai do ribossomo do cloroplasto" (§1): inferência apoiada no comunicado ("responsible for producing many of the proteins that perform photosynthesis") e no papel do cloroplasto na síntese de D1.
- RNA 4,5S "nos cloroplastos de plantas" (§7): o artigo confirma para a mostarda; a generalização para as plantas terrestres é conhecimento da área.
- Colman's como a mostarda de Norwich (§10): o comunicado fala só na "longa associação" da cidade com o condimento.
- Debate sobre a raridade das fusões celulares (§45): pano de fundo da astrobiologia, sem atribuição ao artigo.

## 4. Pendências para o editor humano

1. Estágio de publicação e versão conferida: a camada de texto do PDF traz "Published online: xx xx xxxx", sem volume nem páginas; a data de 9 de dezembro de 2026 vem da ficha de apuração (página da revista) e não foi reaberta nesta checagem. Volume e páginas podem ser atribuídos depois.
2. Inconsistência da fonte sobre os conjuntos da mostarda: os Métodos chamam de "dataset 1, without CHAPSO" o conjunto de 1.116.911 partículas classificado por estados (p. 14), mas a Extended Data Fig. 1c e a legenda dela (p. 21 e p. 22) dão 1.116.911 partículas ao conjunto com CHAPSO (mapa de 1,85 Å) e 1.283.245 ao conjunto sem CHAPSO, usado nos estados. A matéria segue a figura, que bate com as porcentagens (seção 5). Os Métodos também dizem que a amostra do "dataset 2" foi rompida com Triton X-100 e que a do "dataset 1" foi congelada antes (p. 13); com a numeração trocada, não dá para saber com certeza qual amostra teve detergente na lise, e por isso a matéria passou a falar em "conjunto sem CHAPSO".
3. Inconsistências menores da fonte que não afetam a matéria: Balon com 33.746 partículas e 7% nos Métodos (p. 14) contra 36.746 na Extended Data Fig. 2h (p. 23) e "10%" no texto (p. 7); rótulos "EF-G" na Extended Data Fig. 2g (p. 23) contra EF-Tu no texto e na Fig. 1; legenda da Fig. 4b fala em nucleotídeos do 16S onde o texto fala da hélice 25 do 23S (p. 5 e p. 7); "bL37" no painel da Fig. 4e; "Cm1920" na legenda da Fig. 7 com numeração de *E. coli*; 2.377 contra 2.378 partículas na criotomografia (p. 15 e p. 30); RRF em "15%" dos ribossomos parados (p. 7) contra 17% pelas contagens de partículas (seção 5).
4. Origem de cS22: os Resultados dizem que ela "pode ter surgido" nas plantas com sementes (p. 7); a Discussão e a Fig. 8 a põem no ancestral das plantas terrestres (p. 12). A matéria registra a divergência no §34.
5. Largura da boca do túnel: o texto diz que a de *Synechocystis* e a dos cloroplastos são "cerca de 10 Å" mais largas que a de *E. coli* (p. 5); pelas distâncias da Extended Data Fig. 5a (p. 27), a diferença na menor medida é de 10 Å na mostarda e de 7 Å em *Synechocystis*. A matéria reproduz a frase do artigo.
6. Valores tirados de figuras, e não do texto corrido (todos são rótulos impressos; nenhum valor foi lido em eixo de gráfico): as distâncias 17/26/30, 24/27/31 e 27/29/33 Å (Extended Data Fig. 5a, p. 27); as 14 posições comuns às quatro espécies (Fig. 7a, p. 11); as versões de uL22c em 60% e 40% (Extended Data Fig. 3b, p. 25); micrografias, partículas e 2,68 Å (Extended Data Figs. 1c e 2c, p. 21 e p. 23); íons de magnésio e potássio (Extended Data Fig. 3e, p. 25); espécies e graus de confiança do AlphaFold 3 (Extended Data Fig. 5f, p. 27).
7. Contexto confirmado só por resumo de busca: Mereschkowski e Margulis; lago Alchichica; Balon e *Psychrobacter* adaptada ao frio; AlphaFold 3 e Isomorphic Labs; luz solar plena de cerca de 2.000 µmol m⁻² s⁻¹. A busca também mostrou que a posição de *Gloeomargarita* como parente mais próxima dos plastídios ainda é discutida na literatura; a matéria diz "é apontada como" e o artigo afirma a relação (p. 5).
8. Licença e direitos: o artigo é CC BY 4.0, "© The Author(s) 2026" (p. 19); as 15 figuras são do próprio PDF e levam o crédito da ficha; nenhuma traz linha de crédito de terceiros. Algumas reproduzem estruturas de outros grupos (por exemplo, PDB 6ERI do espinafre e 9TVU de *Chlamydomonas*), dentro das figuras licenciadas pelo artigo. A imagem de destaque do post do Astrobiology.com, sem crédito, não foi usada.
9. Inferências e contas da redação, todas sinalizadas no texto ou de baixo risco: "uns 2,5% do sol a pino", "cerca de 440 mil vezes", "26 por imagem", "uns 20 nanômetros", o nome popular "jojoba" e as analogias (empresa e filial, sotaque, tala, capa de carro).
10. Endereços: nenhum endereço foi aberto pela rede nesta etapa além das buscas. O comunicado do John Innes Centre foi conferido apenas pela republicação no Astrobiology.com (jic.ac.uk não está liberado). O material suplementar (Supplementary Tables 1 a 4, arquivos MOESM1 a MOESM7) não foi baixado, então os códigos EMDB e as tabelas de proteômica não foram conferidos.
11. Margem da postagem curta: o total que o editor cola no blog (corpo, intertítulo, linha da revista e “Saiba mais”) ficou em 848 palavras, a duas do teto de 850. Qualquer acréscimo na postagem exige corte equivalente.

## 5. Contas refeitas

- Fio de cabelo × 1,8 Å: 80 µm = 80 × 10⁻⁶ m = 8 × 10⁻⁵ m; 1,8 Å = 1,8 × 10⁻¹⁰ m; 8 × 10⁻⁵ ÷ 1,8 × 10⁻¹⁰ = 4,44 × 10⁵, ou seja, cerca de 444 mil vezes. O texto diz "cerca de 440 mil": correto.
- Ångström: 1 Å = 10⁻¹⁰ m = 0,1 nm. 60 Å = 60 × 0,1 nm = 6 nm (§24): correto.
- Partículas por micrografia (com CHAPSO): 1.116.911 ÷ 42.842 = 26,07, ou seja, 26 por imagem: correto.
- Luz de cultivo: 50 ÷ 2.000 = 0,025 = 2,5%; com a faixa de 1.500 a 2.500 de luz plena, 2,0% a 3,3%. "Uns 2,5%" é adequado.
- Classes da mostarda contra o conjunto sem CHAPSO: 627.439 ÷ 1.283.245 = 48,9% ("metade"); 318.285 ÷ 1.283.245 = 24,8% ("um quarto"); 129.252 ÷ 1.283.245 = 10,1% ("um décimo"). Contra 1.116.911 seriam 56,2%, 28,5% e 11,6%, o que confirma que a classificação é do conjunto sem CHAPSO.
- RRF entre os parados: 129.252 ÷ (627.439 + 129.252) = 129.252 ÷ 756.691 = 17,1% (o texto do artigo diz 15%; outras classes de baixa prevalência não modeladas podem explicar a diferença).
- *Synechocystis*, estado com LrtA e EF-Tu: 264.666 ÷ 510.191 = 51,9%, ou seja, "52% das partículas": correto.
- Balon entre os ribossomos em hibernação: com a figura, 36.746 ÷ (264.666 + 55.881 + 36.746) = 36.746 ÷ 357.293 = 10,3%; com os Métodos, 33.746 ÷ (264.666 + 33.746) = 11,3%. O "10%" do texto é coerente com a figura.
- Criotomografia: 2.303 ÷ 2.377 = 96,9% sem RNA transportador no sítio E; 74 ÷ 2.377 = 3,1% com ele ("97%" e "3%"): correto.
- Proteínas de *Synechocystis*: 53 equivalentes de *E. coli* + 2 próprias = 55: correto. Cloroplasto: 52 equivalentes + 5 PSRPs, além de PSRP1, que é fator de hibernação: correto.
- Modificações: 16 comuns a *Synechocystis* e à mostarda = 14 comuns às quatro espécies + 2 sem equivalente modificado em *E. coli* (23S Cm1904 e Gm2537 de *Synechocystis*), como no diagrama de Venn (p. 11); 12 só de *E. coli* = 3 no 16S + 9 no 23S: correto.
- Boca do túnel, diferenças em relação a *E. coli*: *Synechocystis* 24 − 17 = 7, 27 − 26 = 1, 31 − 30 = 1 Å; mostarda 27 − 17 = 10, 29 − 26 = 3, 33 − 30 = 3 Å (ver pendência 5).
- Extensão de bS18c: de cerca de 19 para 55 aminoácidos, 55 ÷ 19 = 2,9 vezes (a matéria não usa o fator; só os dois valores).
- Datas: recebido em 15 de julho, aceito em 21 de outubro e publicado on-line em 9 de dezembro de 2026, na ordem certa; endossimbiose há cerca de 2 bilhões de anos (artigo) contra "mais de um bilhão" (comunicado), registrada como arredondamento do comunicado.

## 6. Figuras

Cada uma das 15 legendas foi comparada com a legenda original e com a imagem extraída. Os recortes estão completos e correspondem às páginas 2, 4, 6, 8, 9, 10, 11 e 12 (Fig. 1 a 8) e 21, 23, 25, 26, 27, 29 e 30 (Extended Data Fig. 1 a 7). Todas levam o crédito "Crédito: Pearce et al. (2026), Nature Plants · CC BY 4.0", conforme a ficha, e nenhuma legenda cita outra figura pelo número do artigo. Foram corrigidas três (fig02, fig06 e fig08; itens 12, 13, 14 e 29); as outras doze conferem com a imagem e com a fonte (cores, números, nomes de proteínas, resoluções, 97% e 3%, 16,1 Å, 60% e 40%, magnésio e potássio).

Posição dos marcadores na matéria:
- fig01 (Fig. 1, as estruturas) depois do §3, que apresenta as estruturas: adequado.
- fig09 (Extended Data Fig. 1, fluxo de dados da mostarda) depois do §14, sobre os dois conjuntos e o CHAPSO: adequado.
- fig10 (Extended Data Fig. 2, *Synechocystis*) depois do §16, sobre os estados da cianobactéria: adequado.
- fig11 (Extended Data Fig. 3, composição, versões de uL22c, edição de RNA, quebras e íons) depois do §19, que fecha o bloco de composição (§17 a §19): adequado.
- fig02 (Fig. 2, início da tradução) depois do §21, sobre bS23 e bS1: adequado.
- fig12 (Extended Data Fig. 4, correção dos modelos do espinafre) depois do §22, que trata disso: adequado.
- fig03 (Fig. 3, túnel de saída) depois do §26, que abre o tema: adequado.
- fig13 (Extended Data Fig. 5, distâncias da boca do túnel e previsões nas Caryophyllales) depois do §30: adequado.
- fig04 (Fig. 4, proteínas exclusivas do cloroplasto) depois do §31, sobre cL38: adequado.
- fig14 (Extended Data Fig. 6, cauda de bTHXc presa a uS7c e RNA em volta de bTHX): estava depois do §33 (origem de bTHXc) e foi movido para depois do §34, que trata justamente do contato de bTHXc com uS7c e da forma do RNA 16S.
- fig05 (Fig. 5, canal de entrada) depois do §35: adequado.
- fig06 (Fig. 6, hibernação) depois do §36: adequado.
- fig15 (Extended Data Fig. 7, criotomografia) depois do §37: adequado.
- fig07 (Fig. 7, modificações do RNA) depois do §40: adequado.
- fig08 (Fig. 8, linha do tempo) depois do §42, que monta a cronologia: adequado.

## 7. Rodadas finais

Auditoria final feita em 11 de dezembro de 2026, depois da revisão de texto e do pacote de divulgação, contra o mesmo PDF do artigo e o texto do comunicado republicado pelo Astrobiology.com.

### Numeração

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem: 5.898 palavras, 45 parágrafos e 15 figuras. A revisão de texto redistribuiu e dividiu parágrafos, e a versão final tem 47. Correspondência: os §1 a §16 mantêm o número, com o conteúdo de §9 a §11 redistribuído (a comparação com o sotaque passou do fim do §9 para o começo do §10, e a frase sobre a mostarda Colman’s, do fim do §10 para o começo do §11); o antigo §17 virou os novos §17 e §18, e o novo §17 recebeu a explicação do código dos nomes das proteínas, que ficava no fim do antigo §19; os antigos §18 a §35 são os novos §19 a §36; o antigo §36 virou os novos §37 (fatores de hibernação) e §38 (Balon); os antigos §37 a §45 são os novos §39 a §47. Os marcadores de figura continuam junto dos mesmos trechos.

### O que a revisão de texto mudou e o resultado da conferência

A cópia da matéria guardada antes da revisão foi comparada com a versão final, parágrafo a parágrafo e palavra a palavra: cerca de 315 trechos alterados, quase todos os parágrafos retocados e 382 palavras a mais (de 5.898 para 6.280). A revisão trocou verbos, conectivos e atribuições ("escrevem os autores" por "explica o artigo", "reconhecem os autores", "concluem os autores", "ressalva o texto"); acrescentou explicações curtas para o leigo (códons, proteômica, plastídios, fotossistema II, tilacoides, microbialitos, evolução convergente, seleção positiva, motivo, domínio, alongamento, grupos metila, densidades ambíguas, as siglas HPF e RMF); ampliou o código dos nomes das proteínas, com o "m" final das versões mitocondriais, e o levou para o novo §17; e criou uma analogia nova, a das duas fotografias impressas na mesma folha, para as duas versões de uL22c (§20). Nas legendas, retocou a redação de fig01, fig02, fig06, fig09, fig12, fig14 e fig15 ("sequência anti-Shine–Dalgarno", CPN60 explicada como proteína que ajuda outras a se dobrar, folhas beta explicadas como tipo de dobra das proteínas, "tomogramas").

Cada trecho alterado que contém número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido com o PDF e com o comunicado. Números, unidades, nomes, datas e o texto das citações entre aspas ficaram intactos; as novas atribuições conferem com o tom do original (a de "ressalva o texto", no §41, introduz justamente uma ressalva do artigo, p. 12); as explicações acrescentadas são conhecimento consolidado. Quatro trechos mudaram de sentido e foram corrigidos:

1. §6. A revisão escreveu: "a proteína D1 do fotossistema II, o complexo que usa a luz para quebrar a molécula de água, peça tão castigada que precisa ser refeita continuamente". Ficou: "peça tão castigada pela própria luz que precisa ser refeita continuamente". Motivo: a revisão tirou a causa do desgaste (a luz) e deixou a aposição ambígua entre a D1 e o fotossistema II (contexto externo consolidado, seção 3).
2. §10. A revisão acrescentou "a mostarda, plantada no próprio instituto". Ficou: "plantada pelo próprio grupo". Motivo: o comunicado diz só que o grupo passou a cultivar as próprias plantas ("Growing our own plants"), e os Métodos dizem em que substrato as sementes foram semeadas, não onde (p. 13).
3. §38. A revisão escreveu que o Balon da cianobactéria "toca por outros pontos o RNA dos dois centros vitais da máquina". Ficou: "toca, com aminoácidos diferentes dos dela, o RNA dos dois centros vitais da máquina". Motivo: o artigo diz que o contato com o RNA dos centros de decodificação e de peptidil transferase se faz "through residues that are unlike the corresponding positions in Psychrobacter" (p. 9); "outros pontos" sugeria outros sítios do RNA.
4. §40. A revisão escreveu que o domínio inicial dos fatores toca o centro de decodificação "como ocorre em outras bactérias". Ficou: "como ocorre em bactérias". Motivo: um dos dois organismos é o cloroplasto da mostarda, e o artigo compara com "homologues in bacteria, Chlamydomonas chloroplasts and spinach chloroplasts" (p. 7).

Ajuste de precisão num trecho anterior à revisão: no §3, "Na conclusão, os autores escrevem" passou a "Na discussão dos resultados, os autores escrevem". Motivo: o artigo não tem seção de conclusão; as duas citações ("strikingly similar given the timespan since endosymbiosis" e "the extent of similarity is even greater than previously thought") estão na Discussão (p. 10 e p. 11).

Outras mudanças da revisão conferidas e mantidas, por equivalerem ao original: "Em números redondos" para 1,8 e 2,0 ångström (§3; o resumo do artigo dá 2,0 e 1,8 Å, p. 2); "mantidos em todas essas plantas" para os quatro aminoácidos da cauda de bS21c ("conserved across land plants", p. 3); "muitas cianobactérias" para bL25 ("diverse cyanobacteria", p. 2); "embora só 30% das posições das duas sequências coincidam" ("sequence identity of only 30%", p. 9); "Balon teria se perdido" ("appears to have been lost", p. 12); "o coração da máquina quase não mudou", menos absoluto que o "ficou intocado" da versão checada; "a cópia redirecionada", "tenha nascido" e "estabilize", que preservam o grau de hipótese do artigo.

### Auditoria da postagem curta e do kit

Cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, manchete, parágrafos do meta-texto, hashtags e briefing) foi conferido com a matéria e com a fonte: cerca de 2 bilhões de anos (artigo) e "mais de um bilhão" (comunicado), 1905 e Mereschkowski, 17 autores e as quatro instituições, 1,8 e 2,0 ångström, a conta do fio de cabelo, 809 espécies, os 13 aminoácidos da alça de uL23 no espinafre, cL38 em todas as plantas e algas examinadas, cL37, cS22 e bTHXc nas plantas terrestres, bS24 e bL25, a especulação sobre o duplex de Shine–Dalgarno. As duas citações do artigo são fiéis e curtas ("a extensão da semelhança é ainda maior do que se pensava", p. 11; "não é, portanto, um traço conservado", p. 5) e levam "escreveram os autores no artigo"; aspas curvas; estágio de publicação certo ("O estudo foi publicado na revista Nature Plants."); "Saiba mais" com o DOI de fonte.json; palavra-chave "ribossomo do cloroplasto" e as quatro secundárias presentes no texto; nenhuma promessa de aplicação; títulos, meta-descrição (146 caracteres) e manchete sem exagero; briefing nas posições reais (antes dos parágrafos 1, 8 e 17). Corrigido:

1. Postagem, parágrafo 7. Estava: "esse ribossomo era conhecido sobretudo pelo espinafre, que a equipe comprava em boa parte num supermercado de Eaton". Ficou: "esse ribossomo era conhecido sobretudo por estruturas do espinafre feitas por outros grupos; a equipe usava espinafre de um supermercado de Eaton". Motivo: a frase dava a entender que o espinafre comprado pela equipe era a fonte das estruturas conhecidas; segundo o comunicado, as estruturas do espinafre são de outros grupos ("solved by other groups"), e o espinafre do supermercado era o dos experimentos do próprio grupo.
2. Postagem, parágrafo 14. Estava: "Para os autores, a cL37 funcionaria como uma tala num galho que cresceu demais, segurando um trecho frouxo do RNA ribossômico". Ficou: "Para os autores, a cL37 seguraria um trecho frouxo do RNA ribossômico, o esqueleto da máquina, como uma tala num galho que cresceu demais". Motivo: a função proposta é dos autores (p. 6), mas a imagem da tala é da redação.
3. kit.json: seo.contagem_palavras de 830 para 833, número do validador depois das correções (18 parágrafos, sem mudança).
4. editorial.json: estimativa_palavras de 6280 para 6286, número do validador depois das correções.

Metadados conferidos sem correção: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição; veiculo_curto ("Nature Plants") e licenca_curta ("CC BY 4.0") presentes e publicáveis; os 15 créditos no formato da ficha de apuração, com autor, ano, veículo e licença; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta da matéria traz caminho de máquina ou anotação de trabalho.

### Alterado por último

As correções desta auditoria (os cinco trechos da matéria, os dois da postagem e as duas contagens) foram conferidas com a fonte no momento da troca e não passaram por outra leitura independente. Nada mais foi alterado depois delas. Pendência nova: item 11 da seção 4.

- Estado final: reportagem com 6.286 palavras em 47 parágrafos e 15 figuras; postagem curta com 833 palavras em 18 parágrafos no corpo (848 contando o intertítulo, a linha da revista e o “Saiba mais”). Os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos.
- Revisão final da edição (conferência entre as matérias): (1) figuras.json, fig04: a terceira frase da legenda, de 53 palavras, foi dividida em duas (“; e os dois domínios de cS22” → “. Os dois domínios de cS22”), sem mudança de conteúdo. (2) figuras.json, fig08: a frase da linha do tempo, de 75 palavras, foi dividida em duas (“Balon; na conquista da terra firme […] bTHXc; e, no grupo” → “Balon. Na conquista da terra firme […] bTHXc; no grupo”), sem mudança de conteúdo. (3) fonte.json: ganhou titulo_astrobiology, “Chloroplasts In Plants And Bacteria Have A Deep Similarity”, título do post que republica o comunicado do John Innes Centre (astrobiology_post.txt e post.html), para a linha “Pauta” do rodapé deixar de mostrar o título do artigo da Nature Plants. (4) kit.json, meta_texto.paragrafos[0]: “os ribossomos da mostarda-branca e da cianobactéria Synechocystis” → “o ribossomo do cloroplasto da mostarda-branca e o da cianobactéria Synechocystis” (33 palavras), porque o estudo isolou os ribossomos dos cloroplastos (“Ribosomes were isolated from chloroplasts of Sinapis”, p. 2; “Preparation of Sinapis chloroplasts”, p. 13) e não resolveu os do citoplasma. (5) kit.json, seo.linha_fina: “os ribossomos da mostarda-branca e de uma cianobactéria” → “o ribossomo do cloroplasto da mostarda-branca e o de uma cianobactéria”, pelo mesmo motivo. (6) materia.md, §45: “o que se diz de outras linhagens vem de buscas em genomas e de previsões do AlphaFold” → “vem de estruturas e dados publicados antes, de buscas em genomas e de previsões do AlphaFold”, porque a comparação usa as estruturas já publicadas do espinafre (refs. 8 a 12; PDB 6ERI) e de *Chlamydomonas* (ref. 13; PDB 9TVU) e a criotomografia de cloroplastos de espinafre com dados públicos (p. 7), como o próprio §3 diz; o §45 passou de 150 para 156 palavras. (7) post-blog.md, parágrafo das ressalvas: “o resto vem de buscas em genomas e de previsões de computador” → “o resto vem de estruturas anteriores, buscas genômicas e previsões de computador”, pelo mesmo motivo (12 palavras nos dois casos; corpo e total sem mudança). (8) editorial.json: estimativa_palavras de 6286 para 6292, número do validador depois da correção 6.
- Estado final: reportagem com 6.292 palavras em 47 parágrafos e 15 figuras; postagem curta com 833 palavras em 18 parágrafos no corpo (848 contando o intertítulo, a linha da revista e o “Saiba mais”). Os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos.
