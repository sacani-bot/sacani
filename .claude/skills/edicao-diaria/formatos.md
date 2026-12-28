# Formatos dos arquivos de uma edição e limites do validador

Complemento das skills `edicao-diaria` e `materia-avulsa`. Descreve cada arquivo de `edicoes/AAAA-MM-DD/` (a matéria avulsa e a edição especial usam os mesmos arquivos, numa pasta `AAAA-MM-DD-<nome>/`: ver §13), com exemplos reais e enxutos da edição de 5 de dezembro de 2026 (`edicoes/2026-12-05/`, que pode ser aberta como referência, só para leitura), os limites que `tools/validar.py` impõe e o que nenhum programa confere.

Três categorias de regra aparecem aqui: **validador** (`tools/validar.py` reprova com ERRO ou alerta com AVISO), **montador** (`tools/build_site.py` lê o campo para montar as páginas) e **convenção** (regra da redação, conferida pela etapa de auditoria e por `tools/qa/confere_edicao.py`).

## 1. Onde fica cada coisa

```
edicoes/AAAA-MM-DD/
  edicao.json            dados da edição (criado por tools/nova_edicao.py)
  index.html             capa da edição (gerado)
  edicao-completa.html   a edição inteira em um arquivo só; é o que vira o artefato (gerado; leva no <head> o
                         <meta name="claude:search"> que o serviço de artefatos pede, escrito pelo montador)
  edicao-completa-parte1.html, -parte2.html…   só na edição dividida (campo partes, §2): uma página única
                         por parte, no lugar de edicao-completa.html; cada uma vira um artefato (gerado)
  NN-slug/
    dossie.md            etapa 1: inventário da fonte (uso interno, mas vai para o repositório)
    fonte.json           etapa 1: ficha bibliográfica da fonte
    figuras.json         etapa 1: legendas, textos alternativos e créditos
    imagens/figNN.png    etapa 1: uma figura por arquivo, só as versões finais
    materia.md           etapa 2: reportagem integral
    editorial.json       etapa 2: metadados editoriais
    verificacao.md       etapa 3: relatório da checagem; a etapa 6 acrescenta "7. Rodadas finais"
    kit.json             etapa 5: tags, meta-texto, bloco de SEO, briefing de imagens
    post-blog.md         etapa 5: postagem curta
    index.html, kit.html páginas da matéria (geradas)
    blog/postagem.html   etapas 2 e 3 do prompt 03, só quando o usuário envia as imagens do briefing
    origem.json          só em matéria copiada para uma edição especial (§13)
```

- A pasta da edição diária tem exatamente o formato `AAAA-MM-DD`; a da avulsa e a da especial, `AAAA-MM-DD-<nome>` (§13). As matérias são ordenadas pelo nome da pasta: o prefixo `NN-` decide a posição. O resto do nome é curto, em português, minúsculas, sem acento, com hífens (`04-vento-solar-marte-maven`); não é o `seo.slug` de `kit.json`.
- Uma matéria só entra na montagem quando tem as seis entregas: `materia.md`, `editorial.json`, `fonte.json`, `figuras.json`, `kit.json` e `post-blog.md`. Edição sem nenhuma matéria pronta fica fora das capas.
- Os JSON são gravados em UTF-8, com acentos literais e recuo de dois espaços (`json.dumps(dados, ensure_ascii=False, indent=2)`).
- Tudo o que está em `edicoes/` é publicável: nenhum arquivo traz caminho da máquina, nome de pasta temporária nem anotação de trabalho. Cite arquivos só pelo nome.

## 2. `edicao.json`

```json
{
  "data": "2026-12-05",
  "pauta_url": "https://x.com/astrobiology/status/2129297105747320903",
  "pauta_descricao": "Resumo diário do @astrobiology no X: Today (5 December 2026) on Astrobiology.com",
  "titulo_capa": "Seis histórias da Lua a Marte, das estrelas aos vírus",
  "olho_capa": "Da promessa da NASA de abrir os dados científicos do programa Artemis à madeira suíça que vai passar seis meses do lado de fora da Estação Espacial, passando por (…): as newsletters do dia, cada uma com o texto integral, as figuras originais da fonte e o kit de divulgação.",
  "artefato_url": "https://claude.ai/artifact/…",
  "artefato_slug": "…",
  "doc_url": "https://claude.ai/artifact/…"
}
```

Os três primeiros campos são gravados por `tools/nova_edicao.py`. `titulo_capa` e `olho_capa` são escritos por quem coordena a edição, depois da revisão final e antes da montagem: o título (h1) e o olho da capa e da página única, sobre as matérias do dia (o exemplo acima é o de 6 de dezembro de 2026, com o olho cortado). O título segue o molde "<Número> histórias …", com o número de matérias por extenso; o olho cita cada matéria em poucas palavras, sem prometer mais do que os títulos, e termina com "as newsletters do dia, cada uma com o texto integral, as figuras originais da fonte e o kit de divulgação." Sem eles a montagem avisa e usa um texto genérico; a edição de 5 de dezembro, anterior aos campos, tem o texto guardado no próprio montador. Os três últimos são acrescentados à mão depois de publicar (endereço e identificador do artefato da edição; endereço do documento das postagens curtas). O montador lê `pauta_url` (frase "Pauta do dia" da capa, que, quando não há resumo no X, cita também, com a quantidade, os posts de outros dias que o editor pôs na edição, pela data do endereço /AAAA/MM/DD/ em `url_astrobiology`) e, das edições **anteriores** (ou da mesma data), `artefato_url`, para montar a lista "Edições anteriores" na capa da página única; por isso gravar os links da própria edição não pede remontar nem republicar (a exceção é `artefatos_partes`, da edição dividida, abaixo), e edição anterior sem `artefato_url` fica fora dessa lista. A data exibida vem do nome da pasta (os 10 primeiros caracteres).

**Edição dividida em partes.** Quando a página única passa do teto de 16 MiB de um artefato, a montagem recusa e mostra quanto daria cada parte; o editor decide a divisão, e ela é gravada à mão em `edicao.json`, antes de montar de novo:

```json
{
  "partes": [5, 4],
  "artefato_url": "https://claude.ai/artifact/…",
  "artefato_slug": "…",
  "artefatos_partes": [
    {"url": "https://claude.ai/artifact/…", "slug": "…"},
    {"url": "https://claude.ai/artifact/…", "slug": "…"}
  ]
}
```

- `partes` (montador, `confere_edicao.py` e `secao_doc.py`): um inteiro de 2 em diante (o número de páginas; as matérias seguem a ordem da edição, e o montador escolhe os cortes que deixam a maior parte menor, em bytes) ou a lista do número de matérias de cada parte, na ordem, somando as matérias da edição (`[5, 4]`: as cinco primeiras na parte 1, as quatro seguintes na parte 2). A lista é a forma preferida: a divisão não muda sozinha se uma correção mexer no tamanho das matérias, e o "Como usar" do documento diz quais postagens estão em cada parte. Ausente, ou `1`, a edição sai numa página só, como sempre; valor inválido encerra a montagem com a explicação (e é erro no `confere_edicao.py`).
- Com `partes`, a montagem grava `edicao-completa-parte1.html`, `edicao-completa-parte2.html`… no lugar de `edicao-completa.html` (que, se sobrou de uma montagem anterior, não é apagado: a montagem avisa). Cada parte é uma página única completa, com a capa, as newsletters e os kits só das matérias dela: o mesmo título e o mesmo olho da edição, a faixa "Parte 1 de 2" com o título das matérias das outras partes, o sumário com a numeração da edição (a parte 2 começa no número seguinte ao da última matéria da parte 1), a linha de números com os totais da parte e "(parte 1 de 2)" no título da página. Parte acima de 16 MiB encerra a montagem, que sugere mais partes.
- `artefatos_partes` (montador e `confere_edicao.py --publicada`): uma entrada por parte, na ordem, com `url` e `slug` do artefato da parte, gravada depois de publicar as partes (skill `edicao-diaria`, passo e). Com ela, a faixa de cada parte leva o link das outras, e a última matéria de cada parte, menos a da última parte, termina com o botão "Continua na parte 2" (3…), com o link da parte seguinte; por isso, depois de gravá-la, a edição é remontada e cada parte republicada sobre o próprio artefato. `artefato_url` e `artefato_slug` continuam a existir e são os da parte 1: as edições seguintes citam `artefato_url` em "Edições anteriores". `secao_doc.py` usa `artefatos_partes` no "Como usar" do documento, com o link de cada parte (e, com `partes` em lista, as postagens de cada uma).

O `edicao.json` da diária não tem `tipo` (`"tipo": "diaria"` também é aceito). A matéria avulsa, criada por `nova_edicao.py --tipo avulsa`:

```json
{
  "data": "2026-12-09",
  "tipo": "avulsa",
  "fonte_editor": "o artigo “Title” (Nature Astronomy, 2026), enviado pelo editor pelo link do DOI",
  "fonte_editor_url": "https://doi.org/10.xxxx/…",
  "rotulo": "Gelo de Europa"
}
```

- `fonte_editor` (obrigatório; `--fonte`): frase curta e publicável que diz o que o editor enviou. A capa a usa na frase "Pauta: fonte primária enviada pelo editor do Space Today — {fonte_editor} (link)".
- `fonte_editor_url` (`--fonte-url`): o link enviado, ou `""` (PDF ou texto colado). Preenchido, começa por http.
- `rotulo` (opcional; `--rotulo`): até 60 caracteres, para as listas de edições, o título do documento e a mensagem do commit; sem ele, vale o título da matéria.
- `titulo_capa` e `olho_capa` são opcionais: sem eles, a capa usa o título e a linha fina da matéria, sem aviso.
- Depois de publicar entram `artefato_url`, `artefato_slug` e `doc_url`, como na diária.

A edição especial, criada por `tools/juntar.py`:

```json
{
  "data": "2026-12-15",
  "tipo": "especial",
  "titulo_capa": "…",
  "olho_capa": "…",
  "rotulo": "Especial Marte",
  "origem": [
    {"pasta": "01-gelo-de-europa", "de": "2026-12-09-gelo-de-europa/01-gelo-de-europa"},
    {"pasta": "02-roman-primeiras-imagens", "de": "2026-12-07/03-roman-primeiras-imagens"}
  ]
}
```

- `origem` (obrigatória): uma entrada por matéria copiada, com a pasta da cópia e a matéria de onde ela veio (`<pasta da edição>/<NN-slug>`). Cada `pasta` tem de existir.
- `titulo_capa` e `olho_capa` funcionam como na diária: sem eles, a montagem avisa e usa texto genérico.
- `rotulo` é opcional; nas listas de edições, vale `rotulo`, senão `titulo_capa`, senão "edição especial".
- Os campos de publicação entram depois, como na diária.

## 3. `fonte.json`

| Campo | Regra | Observação |
|---|---|---|
| `titulo_original` | validador: obrigatório | título na língua da fonte |
| `autores` | validador: obrigatório, lista | nomes completos como na fonte; sem artigo, quem assina o texto |
| `autores_nota` | opcional, texto | só quando `autores` é lista resumida (colaboração com centenas de nomes); a ficha da página mostra o primeiro nome seguido da nota, por exemplo "Gaia Collaboration e outros (453 nomes no registro do arXiv)" |
| `instituicoes` | convenção | lista resumida das afiliações |
| `veiculo` | validador: obrigatório | periódico ou site, com o estágio exatamente como consta |
| `veiculo_curto` | montador (recomendado) | até 60 caracteres, para a ficha e a capa |
| `ano` | validador: obrigatório, número | |
| `volume_paginas` | convenção | texto ou `""` |
| `doi` | montador | só o identificador (`10.xxxx/…`): o DOI do periódico; trabalho que só existe no arXiv pode levar o DOI do arXiv (`10.48550/arXiv.<número>`); `""` quando não há nenhum dos dois |
| `doi_arxiv` | montador | opcional, para artigo aceito ou no prelo ainda sem DOI de periódico; usado quando `doi` está vazio |
| `arxiv` | montador | só o número (`2612.03616`) ou `""` |
| `url_principal` | validador: obrigatório | página da fonte (sem artigo: o texto original) |
| `url_astrobiology` | validador: obrigatório, salvo com `origem_pauta: "editor"` | post do Astrobiology.com que originou a pauta; na matéria avulsa fica ausente ou `""` |
| `titulo_astrobiology` | montador (opcional) | título do post do Astrobiology.com, quando difere de `titulo_original` (compilação ou texto republicado com outro título); vai na linha "Pauta" do rodapé; não se aplica à matéria avulsa |
| `origem_pauta` | validador: `"astrobiology"` ou `"editor"` (outro valor é ERRO) | opcional; ausente vale `"astrobiology"`; `"editor"` na matéria avulsa, cuja fonte o editor mandou |
| `licenca` | validador: obrigatório | licença das figuras, redigida para o leitor |
| `licenca_curta` | montador (recomendado) | até 80 caracteres |
| `licenca_url` | montador | link da licença ou `""` |
| `citacao_completa` | validador: obrigatório | uma linha: Autores (ano). Título. Veículo, volume, páginas. DOI/arXiv |
| `n_paginas`, `n_figuras` | convenção | números |

`veiculo` e `licenca` vão impressos na página: nada de anotação de trabalho neles. Valores reais de `veiculo_curto` conforme o estágio: "The Journal of Physical Chemistry Letters" (publicado), "Astronomy & Astrophysics (aceito)", "The Astrophysical Journal (no prelo)", "arXiv (preprint, sem revisão por pares)", "Astrobiology.com · relato de campo", "ETH Zurich · notícia institucional".

Exemplo real (preprint só no arXiv, cortado):

```json
{
  "titulo_original": "Intermittency in Solar Wind Turbulence Upstream of Mars: A Statistical Study based on MAVEN Observations",
  "autores": ["Inés Llorca", "Norberto Romanelli", "Nahuel Andrés"],
  "veiculo": "preprint no arXiv (arXiv:2612.03616v1 [physics.plasm-ph], enviado em 2 de dezembro de 2026); …",
  "veiculo_curto": "arXiv (preprint, sem revisão por pares)",
  "ano": 2026,
  "doi": "10.48550/arXiv.2612.03616",
  "arxiv": "2612.03616",
  "url_principal": "https://arxiv.org/abs/2612.03616",
  "url_astrobiology": "https://astrobiology.com/2026/12/05/intermittency-in-solar-wind-turbulence-upstream-of-mars-…/",
  "licenca": "Licença não exclusiva de distribuição do arXiv 1.0 — direitos reservados aos autores (não é Creative Commons)",
  "licenca_curta": "licença não exclusiva do arXiv; direitos reservados aos autores",
  "licenca_url": "http://arxiv.org/licenses/nonexclusive-distrib/1.0/",
  "citacao_completa": "Llorca, I., Romanelli, N., & Andrés, N. (2026). Intermittency in Solar Wind Turbulence Upstream of Mars: … Preprint no arXiv, arXiv:2612.03616v1 [physics.plasm-ph]. https://doi.org/10.48550/arXiv.2612.03616",
  "n_paginas": 22,
  "n_figuras": 6
}
```

Matéria sem artigo (real, o relato de campo de 5 de dezembro): `autores: ["Dale T. Andersen"]`, `veiculo: "Astrobiology.com (relato de campo editado por Keith Cowing)"`, `doi` e `arxiv` vazios, `url_principal` com o endereço do texto de origem, `licenca: "Fotos e texto: direitos reservados aos autores; reprodução jornalística com crédito"`, `n_paginas: 1`.

Preprint e versão de revista do mesmo trabalho: uma matéria só; `veiculo` diz qual texto foi lido e qual é a versão publicada, `doi` leva o DOI da revista e `arxiv` o número do preprint. Artigo "no prelo" sem DOI: `doi` vazio, sem inventar volume nem páginas.

## 4. `figuras.json` e `imagens/`

Lista na ordem em que as figuras aparecem na fonte. Campos, todos obrigatórios no validador salvo indicação: `id` (`fig01`, `fig02`…, sem repetição), `arquivo` (`imagens/figNN.png`, tem de existir e abrir), `rotulo_original` ("Figure 1", "Scheme 1", "Fig. C.4", "Graphical abstract", "Foto 1"), `pagina` (convenção; 1 para página da web), `legenda_original` (integral, na língua da fonte), `legenda_pt` (menos de 12 palavras gera AVISO; a convenção é de 40 a 100 palavras em artigo e de uma a três frases em foto), `alt` (o que se vê, sem interpretar), `credito` (começa por "Crédito:").

O validador abre cada imagem: largura abaixo de 500 px gera AVISO (recorte que não saiu a 300 dpi) e mais de 40 milhões de pixels gera AVISO.

```json
{
  "id": "fig01",
  "arquivo": "imagens/fig01.png",
  "rotulo_original": "Figure 1",
  "pagina": 6,
  "legenda_original": "Figure 1. Illustration of the interval selection procedure. (a) Time series of the normalized magnetic field fluctuations … (integral)",
  "legenda_pt": "Como a equipe isolou o vento solar não perturbado. Em (a) e (b), a passagem da MAVEN em 17 de dezembro de 2014: entre as travessias do choque de proa t1 e t2 (linhas tracejadas), a flutuação relativa do campo magnético fica abaixo do limite de 0,15 … cores claras indicam mais travessias.",
  "alt": "Dois gráficos de série temporal do campo magnético com um trecho calmo entre duas linhas tracejadas e, ao lado, um mapa de hexágonos coloridos em forma de arco em torno de um disco vermelho que representa Marte.",
  "credito": "Crédito: Llorca, Romanelli & Andrés (2026), arXiv:2612.03616 · reprodução para fins jornalísticos, direitos reservados aos autores"
}
```

Regras que mudam a forma de escrever:

- A página numera as figuras pela ordem em que entram **no texto da reportagem**, não pela numeração do artigo. Nem a legenda nem o texto citam "Figura 3" do artigo; use "a figura anterior" ou descreva o conteúdo.
- `fig01` é a miniatura da matéria na capa.
- "Todas as figuras" são todas as do PDF principal: numeradas, esquemas, apêndices e resumo gráfico. Tabelas não entram, salvo quando o artigo não tem figura alguma e a ficha manda recortá-las como imagem.
- Crédito em formato fixo: `Crédito: Autores (ano), veículo e estágio, identificador · licença`. A licença citada é a da versão de onde a imagem saiu. Exemplos reais:
  - "Crédito: Foitzik et al. (2026), J. Phys. Chem. A · CC BY 4.0"
  - "Crédito: Hildebrandt, Fedele & Wolf (2026), Astronomy & Astrophysics (aceito), arXiv:2612.04001 · CC BY 4.0"
  - "Crédito: Nesvorný et al. (2026), ApJ (no prelo), arXiv:2608.28548 · reprodução para fins jornalísticos, direitos reservados aos autores"
  - "Crédito: Dale T. Andersen (2026), via Astrobiology.com · direitos reservados, reprodução jornalística com crédito"
  - "Crédito: NASA (2026), via ETH Zurich · domínio público"
- Licença com NC ou ND (CC BY-NC, CC BY-ND, CC BY-NC-ND): a figura entra inteira, sem separar painéis nem retocar (isolar a figura da página do PDF é permitido); o crédito traz a licença exata; a restrição vai às pendências, porque NC pode impedir o uso comercial. Sem licença aberta, a prática é o crédito "reprodução para fins jornalísticos" e a pendência (decisão em aberto do editor; ver a skill).
- Figuras de artigo são recortadas do PDF a 300 dpi com `tools/figtool.py` (`captions`, `auto`, `page`, `clip`, `join`, `sheet`; rode `python3 tools/figtool.py -h`). O recorte automático é só ponto de partida: cada PNG final é aberto e conferido (figura inteira, com eixos e rótulos, sem texto do corpo nem a legenda). Fotos de página da web são convertidas para RGB e salvas em PNG na largura original, na ordem da fonte.

## 5. `dossie.md`

Markdown livre, ponte entre a fonte e as etapas seguintes; nem o validador nem o montador o leem. Estrutura: 1. fato central em uma frase; 2. inventário de dados na ordem das seções da fonte, com página; 3. pelo menos oito citações possíveis, no original, com página; 4. ressalvas e limitações da própria fonte; 5. mapa de contexto; 6. lacunas para o leitor leigo, separando "FONTE" de "CONTEXTO" e escrevendo "não confirmado" na dúvida; 7. analogias e cenas de abertura; 8. inventário visual. Vale pedir uma nona seção de dúvidas de apuração e alertas para a redação. Quando a checagem descobre que o dossiê está errado, acrescenta ao fim um "Adendo e errata da checagem".

## 6. `materia.md`

Texto puro em UTF-8: um parágrafo por linha, linha em branco entre parágrafos. Citações entre aspas duplas curvas (“ ”) ou retas, que o montador converte em curvas; aspas dentro de aspas com ‘ ’; nada de « ». Sem título, subtítulo, lista, negrito, HTML nem bloco de metadados. Itálico só com `*asteriscos simples*` (termos em inglês indispensáveis, explicados em seguida; nomes de periódicos e naves). Fórmulas e unidades em Unicode (C₆H₅, 10⁻¹² cm³ s⁻¹, M☉, µm); números à brasileira (1,39; 1.045). Cada figura entra exatamente uma vez, sozinha num bloco `[[FIGURA:fig03]]`, entre dois parágrafos, junto do trecho que trata dela.

| Item | Limite do validador | Consequência |
|---|---|---|
| Total de palavras | mínimo de 4.000 (reportagem curta do tipo resumo, com `--curta` ou `"extensao": "curta"` em `fonte.json`: de 2.000 a 3.000) | ERRO |
| Número de parágrafos | de 32 a 50 (reportagem curta: de 16 a 30) | AVISO fora da faixa |
| Cada parágrafo | de 55 a 185 palavras | ERRO |
| Parágrafo acima de 165 palavras | | AVISO |
| Primeiro parágrafo | mínimo de 100 palavras | ERRO |
| Último parágrafo | mínimo de 80 palavras | ERRO |
| Figura | cada `id` uma vez; não abre nem fecha o texto; três seguidas | ERRO (duas seguidas: AVISO) |
| Dois parágrafos seguidos com as mesmas duas primeiras palavras | | AVISO |
| Linha começada por `#`, hífen, asterisco ou número com ponto; `**`; marca HTML; asteriscos em número ímpar | | ERRO |

Expressões proibidas em qualquer posição (ERRO): "além disso", "no entanto", "por outro lado", "vale ressaltar", "é importante destacar", "nesse/neste contexto", "sendo assim", "dessa/desta forma", "em suma", "por fim", "cabe destacar", "vale destacar", "vale lembrar"; "navegar por/pelo/pela"; "explorar o tema"; "fascinante", "incrível", "surpreendente", "revolucionário", "impressionante" e flexões; "mergulhar em/no/na/fundo" (com `--mergulho-literal` vira AVISO, só para matéria sobre mergulho de verdade).

Alvos que passam de primeira: 4.400 a 5.500 palavras, 36 a 46 parágrafos de 70 a 150 palavras, abertura com 110 ou mais e fechamento com 90 ou mais. A checagem de fatos acrescenta dados e precisa dessa folga. As oito reportagens de 5 de dezembro ficaram entre 5.729 e 6.433 palavras, em 45 a 50 parágrafos.

```
Às 9h58 do tempo universal de 18 de janeiro de 2017, a sonda MAVEN estava do lado de fora. Tinha deixado para trás a fronteira invisível em que Marte começa a perturbar o espaço ao redor e voava em pleno vento solar […] Nenhuma tempestade, nenhuma erupção. Calmaria.

A passagem de 17 de dezembro de 2014 ilustra o procedimento. No começo do registro, o campo medido pela sonda oscila com violência entre uns 10 e quase 30 nanoteslas, valores lidos no gráfico pela reportagem. […]

[[FIGURA:fig01]]

O critério é uma versão enxuta do proposto em 2017 por Jasper Halekas e colegas, que impunham ainda condições às medidas de plasma e à altitude da sonda. […]
```

## 7. `editorial.json`

| Campo | Limite do validador | Convenção |
|---|---|---|
| `cartola` | obrigatório | duas ou três palavras em maiúsculas: "HELIOFÍSICA · MARTE" |
| `titulo` | acima de 110 caracteres ou com maiúscula em quase toda palavra: AVISO | direto, sem trocadilho, sem prometer mais que a fonte |
| `linha_fina` | acima de 170 caracteres: AVISO | uma frase de até 150 caracteres que amplia o título |
| `chamada_redes` | no máximo 5 linhas e de 1 a 5 hashtags (ERRO); acima de 400 caracteres ou sem emoji: AVISO | até 340 caracteres em três ou quatro linhas; a última só com 3 a 5 hashtags |
| `tags_blog` | exatamente 30, sem repetição (ERRO) | a mesma lista de `kit.json`, em maiúsculas |
| `estimativa_palavras` | obrigatório | igual à contagem do validador para `materia.md` |
| `nivel_tecnico` | "Iniciante", "Intermediário" ou "Avançado" | |
| `fontes` | lista | objetos `{titulo, url, papel}` com o que foi de fato consultado |

```json
{
  "cartola": "HELIOFÍSICA · MARTE",
  "titulo": "Cinco anos de dados da MAVEN mostram como a turbulência do vento solar se concentra em rajadas diante de Marte",
  "linha_fina": "Preprint analisa 1.045 trechos de medidas magnéticas e conclui que a intermitência depende da escala, sem tendência robusta com a distância ao Sol",
  "chamada_redes": "🌬️ O vento solar que chega a Marte parece calmo, mas esconde rajadas.\n🛰️ Um preprint, ainda sem revisão por pares, analisou 1.045 trechos de medidas da sonda MAVEN e mostra que essa turbulência muda de caráter conforme a escala observada.\n#VentoSolar #Marte #MAVEN #SolarWind #Mars",
  "tags_blog": ["VENTO SOLAR", "TURBULÊNCIA", "INTERMITÊNCIA", "MARTE", "… (30 no total)"],
  "estimativa_palavras": 5953,
  "nivel_tecnico": "Avançado",
  "fontes": [{"titulo": "Llorca, I.; Romanelli, N.; Andrés, N. (2026). Intermittency in Solar Wind Turbulence Upstream of Mars …", "url": "https://arxiv.org/abs/2612.03616", "papel": "texto integral lido para a reportagem e origem das figuras"}]
}
```

## 8. `verificacao.md`

Relatório da checagem, publicado num painel recolhido da página do kit. Desenho fixo:

```
# VERIFICAÇÃO — matéria 04 (vento solar, Marte, MAVEN) · edição de 5 de dezembro de 2026
(uma linha: quando a checagem foi feita, contra que material, o que significa "p. N")
## 1. Quanto foi conferido
## 2. Correções (como estava → como ficou)      itens numerados: parágrafo, "Estava:", "Ficou:", "Motivo:" e página
## 3. Contexto externo mantido (não está na fonte)      por grau de confiança e como foi confirmado
## 4. Pendências para o editor humano
## 5. Contas refeitas
## 6. Figuras
## 7. Rodadas finais      acrescentada pela auditoria, com a linha "Estado final:"
```

Vai para as pendências (seção 4) tudo o que o editor precisa olhar antes de publicar: contexto confirmado só por resumo de busca; valores lidos em gráficos; inconsistências da fonte; estágio de publicação que pode mudar; licença e direitos das figuras; inferências da redação; endereços que não abriram; versão conferida; o que mudou depois da checagem e não voltou a ser conferido. Exemplo real de item de correção: "2. Data (parágrafo 2). Estava: «Um estudo divulgado em 2 de dezembro de 2026 no repositório arXiv». Ficou: «enviado em 2 de dezembro de 2026 ao repositório arXiv». Motivo: 2 de dezembro é a data de envio («Submitted on 2 Dec 2026»)."

## 9. `kit.json`

| Campo | Limite do validador (ERRO) | Convenção |
|---|---|---|
| `tags_maiusculas` | exatamente 30, em maiúsculas, sem vírgula dentro, sem repetição | idêntica a `tags_blog` |
| `meta_texto.chamada` | não vazia (sem emoji: AVISO) | uma frase chamativa com emoji |
| `meta_texto.manchete` | começa e termina com 🚨; miolo todo em maiúsculas | "🚨 TEXTO 🚨" |
| `meta_texto.paragrafos` | exatamente 3, cada um de 12 a 48 palavras | 20 a 40 palavras, com emoji, dizendo o que **o vídeo** mostra |
| `meta_texto.hashtags` | de 5 a 12, no formato `#Palavra` | 6 a 10 |
| `seo.titulo` | de 55 a 75 caracteres | 60 a 72; palavra-chave no começo; analogia entre aspas simples retas (' '), aceitas pelo blog; havendo artigo, pode fechar com "aponta estudo" ou "diz estudo" |
| `seo.alternativos` | exatamente 2 | |
| `seo.linha_fina` | não vazia | uma frase |
| `seo.meta_descricao` | até 155 caracteres | mire em 150 |
| `seo.slug` | minúsculas sem acento, dígitos e hífens | |
| `seo.palavra_chave` | não vazia (fora do começo do título: AVISO) | aparece literalmente na postagem |
| `seo.secundarias` | exatamente 4 | ao menos duas aparecem na postagem |
| `seo.contagem_palavras`, `seo.contagem_paragrafos` | não validados | números do validador para o corpo da postagem, depois da última edição |
| `briefing_imagens` | exatamente 3 itens com `n`, `posicao`, `cena`, `paragrafo` | `posicao`: "abertura", "meio", "parte final"; `cena` começa por "Em formato 16:9, "; `paragrafo`: "antes do parágrafo N", igual à posição real de `[IMAGEM n]` |

```json
{
  "tags_maiusculas": ["VENTO SOLAR", "TURBULÊNCIA", "INTERMITÊNCIA", "MARTE", "… (30 no total)"],
  "meta_texto": {
    "chamada": "🌬️ O vento que sopra do Sol chega a Marte com cara de calmaria, mas cinco anos de dados de uma sonda da NASA mostram rajadas escondidas nele.",
    "manchete": "🚨 CALMARIA SÓ NA APARÊNCIA: DADOS DA MAVEN MOSTRAM RAJADAS ESCONDIDAS NO VENTO SOLAR QUE CHEGA A MARTE 🚨",
    "paragrafos": ["🛰️ O vídeo mostra como três pesquisadores vasculharam 1.045 trechos de 90 minutos medidos pela sonda MAVEN, da NASA, entre 2014 e 2019, em busca de rajadas na turbulência do vento solar diante de Marte.", "…", "…"],
    "hashtags": ["#VentoSolar", "#Marte", "#MAVEN", "#NASA", "#Turbulência", "#Heliofísica", "#Astronomia", "#Ciência", "#SpaceToday"]
  },
  "seo": {
    "titulo": "Vento solar diante de Marte esconde turbulência em 'pancadas', diz estudo",
    "alternativos": ["Turbulência do vento solar em Marte depende da escala, mostra a sonda MAVEN", "Sonda MAVEN revela rajadas escondidas no vento solar que chega a Marte"],
    "linha_fina": "Preprint com cinco anos de dados da sonda MAVEN analisa 1.045 trechos de 90 minutos e conclui que …",
    "meta_descricao": "Vento solar diante de Marte: preprint com dados da sonda MAVEN analisa 1.045 trechos e não vê tendência robusta da turbulência com a distância ao Sol.",
    "slug": "vento-solar-marte-turbulencia-intermitencia-maven",
    "palavra_chave": "vento solar",
    "secundarias": ["Marte", "sonda MAVEN", "turbulência", "intermitência"],
    "contagem_palavras": 828,
    "contagem_paragrafos": 18
  },
  "briefing_imagens": [
    {"n": 1, "posicao": "abertura", "cena": "Em formato 16:9, Marte em primeiro plano à direita, com o Sol pequeno e brilhante ao fundo à esquerda, e o vento solar representado como filamentos tênues … ", "paragrafo": "antes do parágrafo 1"},
    {"n": 2, "posicao": "meio", "cena": "Em formato 16:9, …", "paragrafo": "antes do parágrafo 9"},
    {"n": 3, "posicao": "parte final", "cena": "Em formato 16:9, …", "paragrafo": "antes do parágrafo 16"}
  ]
}
```

A cena do briefing é cientificamente plausível, não copia foto real de terceiros e não mostra pessoas identificáveis. Título SEO, alternativos, meta-descrição e manchete não prometem mais que a fonte: simulação não é observação, modelo não é medida, anúncio não é resultado, porcentagem vem com a base a que se refere.

## 10. `post-blog.md`

Postagem curta no estilo Universe Today / Space.com (só a ETAPA 1 de `prompts/03-postagem-universe-today-space.md`). Texto puro, um parágrafo por linha, sem título (o título fica em `kit.json`). Ordem dos blocos: `[IMAGEM 1]`; lide de uma frase; corpo, com `[IMAGEM 2]`, `[IMAGEM 3]` e um único intertítulo `## `; parágrafo de ressalvas; fecho de uma frase; linha da revista; `Saiba mais: <endereço>`.

O validador separa o **corpo** dos blocos especiais (intertítulo, marcadores de imagem, bloco começado por "O estudo foi/está/será " e bloco começado por "Saiba mais:"). Os limites valem para o corpo:

| Item | Limite (ERRO) |
|---|---|
| Palavras do corpo | de 700 a 850 |
| Parágrafos do corpo | de 16 a 20 |
| Cada parágrafo | de 25 a 60 palavras e no máximo 3 frases |
| Lide | uma frase, com "segundo um novo estudo" |
| Fecho (último parágrafo do corpo) | uma frase |
| Intertítulo | exatamente um, entre 45% e 65% do texto |
| `[IMAGEM 1]`, `[IMAGEM 2]`, `[IMAGEM 3]` | cada um uma vez, sozinho no bloco |
| Citações | "escreveram os autores no artigo" uma ou duas vezes (autor único: "escreveu o autor no artigo", "escreveu a autora no artigo" ou "escreveu Sobrenome no artigo") |
| Linha da revista | existe e vem imediatamente antes de "Saiba mais:" |
| "Saiba mais:" | último bloco, com endereço http |
| Expressões proibidas, emoji, listas, negrito, HTML, outros títulos | proibidos |

Com `--sem-artigo` o validador dispensa "segundo um novo estudo", a linha da revista e a atribuição "escreveram os autores no artigo"; o resto continua valendo.

Convenções que o validador não confere: o total **contando tudo** o que o editor cola no blog (corpo, intertítulo, linha da revista e "Saiba mais") não passa de 850 palavras; por isso o corpo fica entre 790 e 830 palavras, em 18 parágrafos de 40 a 50 palavras (o número exato depende do tamanho do intertítulo e da linha da revista; o que manda é o total contando tudo, até 850). Aspas sempre curvas (“ ”, e ‘ ’ dentro de aspas), apóstrofo curvo (’), nada de « ». Fora do lide e do fecho, nenhum parágrafo de uma frase só com mais de 45 palavras. Termo técnico explicado em meia frase na primeira vez, inclusive no lide. O fecho é leve e olha para o que vem a seguir.

Linha da revista conforme o estágio:

- Publicado: "O estudo foi publicado na revista The Journal of Physical Chemistry Letters."
- Aceito ou no prelo: "O estudo foi aceito para publicação na revista Astronomy & Astrophysics e está disponível no arXiv."
- Preprint: "O estudo está disponível no repositório de preprints arXiv, ainda sem revisão por pares."

"Saiba mais:" leva, nesta ordem de preferência (o prompt 03 pede "o link do DOI"): o DOI do periódico (`https://doi.org/…`); senão, o DOI do arXiv (`https://doi.org/10.48550/arXiv.<número>`); a página do arXiv só se nenhum DOI existir; sem artigo, o endereço do texto de origem (`url_principal`).

Exemplo real (matéria 04, com cortes marcados):

```
[IMAGEM 1]

O vento solar que chega a Marte carrega uma turbulência que muda de caráter conforme a escala observada e não mostra tendência robusta com a distância ao Sol, segundo um novo estudo baseado em 1.045 trechos de 90 minutos medidos pela sonda MAVEN, da NASA.

[… sete parágrafos …]

[IMAGEM 2]

[… dois parágrafos …]

## Onde as rajadas se escondem

[… cinco parágrafos …]

[IMAGEM 3]

[… parágrafo com citação …]

O trabalho é um preprint, ainda sem revisão por pares, e a faixa coberta, de cerca de 0,3 au, pode ser curta demais para revelar uma tendência. […]

O próximo capítulo deve sair do arquivo da MAVEN e da ESCAPADE, dupla de sondas da NASA a caminho de Marte, cujas medidas em mais de um ponto podem mostrar, segundo os autores, como as estruturas turbulentas evoluem perto do planeta.

O estudo está disponível no repositório de preprints arXiv, ainda sem revisão por pares.

Saiba mais: https://doi.org/10.48550/arXiv.2612.03616
```

Matéria sem artigo (real, o relato de campo): lide com o fato em uma frase, sem "segundo um novo estudo"; citações curtas do próprio texto de origem, atribuídas a quem falou ("escreveu Andersen no relato de campo"; "disse Kornfeld no comunicado da ETH"); sem linha da revista; no lugar das ressalvas, um parágrafo sobre o que ainda não se sabe; última linha "Saiba mais:" com o endereço do texto de origem.

## 11. O validador

```
python3 tools/validar.py materia   PASTA [--mergulho-literal]
python3 tools/validar.py figuras   PASTA
python3 tools/validar.py fonte     PASTA
python3 tools/validar.py editorial PASTA
python3 tools/validar.py kit       PASTA
python3 tools/validar.py post      PASTA [--sem-artigo]
python3 tools/validar.py tudo      PASTA [--mergulho-literal] [--sem-artigo]
```

`PASTA` é a pasta da matéria. `tudo` roda `fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`. Cada arquivo termina em `-> APROVADO` ou `-> REPROVADO (N erro(s), M aviso(s))`; o programa sai com código 1 se houver ERRO. Avisos não reprovam, mas a meta é terminar sem nenhum. Depois de qualquer edição, mesmo de uma palavra, rode de novo o subcomando do arquivo. Saída aprovada, real:

```
== materia.md
   info : palavras: 6385 | parágrafos: 50 | figuras no texto: 6
   -> APROVADO (0 erro(s), 0 aviso(s))
== post-blog.md
   info : palavras: 841 | parágrafos: 18
   info : intertítulo aos 56% do texto
   -> APROVADO (0 erro(s), 0 aviso(s))
```

Como ele conta, e as armadilhas que decorrem disso:

- **Palavras**: qualquer sequência separada por espaço, só nos parágrafos (reportagem) ou no corpo (postagem). `wc -w` dá outro número (de 38 a 94 palavras a menos nas reportagens de 5 de dezembro). Vale a contagem do validador; é ela que vai em `estimativa_palavras` e em `seo.contagem_*`.
- **Frases**: sinais de fim de frase seguidos de espaço ou do fim do parágrafo. O validador ignora o ponto de "et al.", "Fig.", "Dr.", "etc." e semelhantes, o ponto entre dígitos e a inicial do meio de um nome ("Daniel A. Yahalomi"). Duas iniciais seguidas ("J. S. Halekas") contam como fins de frase: escreva o prenome ou omita as iniciais. Citação que termina com ponto dentro das aspas, no meio do parágrafo, conta uma frase a mais: feche as aspas e ponha vírgula antes da atribuição.
- Asterisco literal no texto (nome de fonte de rádio com asterisco) reprova como itálico desbalanceado.
- O símbolo ☉ é tratado como emoji: na postagem curta, escreva "massas solares". O símbolo ⊕ passa.
- Parágrafo do corpo da postagem que comece por "O estudo foi", "O estudo está" ou "O estudo será" é tomado pela linha da revista e some da contagem **sem erro nem aviso**. Não comece parágrafos assim.
- Sinal de menor seguido de letra e, adiante, sinal de maior ("a<b e c>d") é tomado por HTML: escreva "menor que" e "maior que".
- Parágrafo começado por travessão ou hífen e espaço é tomado por item de lista.

O que nenhum subcomando confere fica com `python3 tools/qa/confere_edicao.py edicoes/AAAA-MM-DD`: total da postagem contando tudo (teto de 850), contagens gravadas, tags idênticas, aspas retas (e, como aviso, aspas angulares e apóstrofo reto), endereço do "Saiba mais", posições do briefing, palavras-chave presentes, formato do crédito, legenda que cita figura pelo número, caminhos de máquina nos arquivos e, como aviso, a linha "Estado final:" de `verificacao.md` desatualizada.

## 12. Falhas de validação mais frequentes e o ajuste que resolve

| Mensagem | Ajuste |
|---|---|
| "a postagem deve ter de 700 a 850 palavras (tem 870–1.106)" | cortar parágrafos inteiros e comparações secundárias até 18 parágrafos; aparar palavra por palavra não resolve |
| "parágrafo N com 61–68 palavras (o intervalo é 25 a 60)" | dividir em dois ou tirar uma oração; escrever já mirando de 40 a 50 |
| "parágrafo N com 4 frases (máximo 3)" | quase sempre iniciais de nomes contadas como fim de frase |
| "seo.meta_descricao deve ter até 155 caracteres (tem 156)" | encurtar; mirar em 150 |
| "parágrafo N longo demais (189 palavras)" na reportagem | dividir onde a ideia muda; acontece quando a checagem acrescenta dados |
| AVISO "parágrafo N próximo do limite de doze linhas" | redistribuir frases para o vizinho ou dividir, sem passar de 50 parágrafos |
| AVISO "dois parágrafos consecutivos começam igual" | reescrever a abertura de um dos dois |

## 13. Tipos de edição, nomes de pasta e `origem.json`

| Tipo | Pasta | Data | Matérias | Como nasce |
|---|---|---|---|---|
| diária | `AAAA-MM-DD` | a das notícias | as do dia no Astrobiology.com | `nova_edicao.py --data … --pauta-url …` (skill `edicao-diaria`) |
| avulsa | `AAAA-MM-DD-<nome>` | o dia em que o editor mandou a fonte | uma só, `01-<assunto>` | `nova_edicao.py --tipo avulsa --data … --nome … --fonte …` (skill `materia-avulsa`) |
| universe-today | `AAAA-MM-DD-universe-today` (`-2`, `-3`… no mesmo dia) | o dia da produção | lote da fila do Universe Today; `fonte.json` com `url_universetoday`, `titulo_universetoday` e `autor_universetoday`; no mínimo quatro figuras e `blog/postagem.html` | `nova_edicao.py --tipo universe-today --data …` (skill `universe-today`) |
| especial | `AAAA-MM-DD-<nome>` | o dia da junção | cópias, renumeradas `01-…`, `02-…` | `juntar.py --data … --nome … MATERIA …` (skill `materia-avulsa`) |

- `<nome>` tem duas a quatro palavras sem acento, em minúsculas, com hífens: `2026-12-09-gelo-de-europa`, `2026-12-15-especial-marte`.
- Toda pasta de edição casa com `^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$`. A data são os 10 primeiros caracteres; o resto é o nome.
- A ordem das edições é a do nome da pasta: `2026-12-07` < `2026-12-07-x` < `2026-12-08`. O `index.html` da raiz é a capa da última pasta nessa ordem. A lista "Edições anteriores" da página única traz as outras edições já publicadas (com `artefato_url`) da mesma data ou de datas anteriores, qualquer que seja a ordem do nome. Pasta com nome além da data sem `tipo` avulsa ou especial em `edicao.json` (ou sem o arquivo) fica fora da montagem, com aviso.
- O tipo vem do campo `tipo` de `edicao.json` (§2); ausente quer dizer diária.
- Na página, o tipo muda o rótulo da barra ("Newsletter diária", "Matéria avulsa", "Edição especial"), a cartola, o título da página, a frase de pauta da capa e o rótulo da edição nas listas "Outras edições" e "Edições anteriores" (diária: a data por extenso; avulsa e especial: a data e o rótulo). Com uma matéria só, a linha de números da capa fica no singular.
- Avulsas e especiais seguem a regra de ouro como as diárias: nenhuma pasta existente é sobrescrita nem apagada.

`origem.json` é gravado por `tools/juntar.py` em cada matéria copiada para uma especial, e só nela:

```json
{"edicao": "2026-12-09-gelo-de-europa", "materia": "01-gelo-de-europa", "tipo": "avulsa", "data": "2026-12-09"}
```

- `edicao` e `materia`: a pasta da edição e a da matéria de onde veio a cópia; `data`: a data dessa edição.
- `tipo` é o da edição de origem: `diaria`, `avulsa` ou `especial`.
- Matéria que já tinha `origem.json` (veio de outra especial) mantém o original: vale a primeira publicação.
- Montador: o rodapé da newsletter ganha a linha "Publicada antes {onde}.", em que `{onde}` é "na edição de {data}" (origem diária), "como matéria avulsa em {data}" (avulsa) ou "na edição especial de {data}" (especial); a linha "Pauta: Astrobiology.com, edição de {data}", que só aparece com `url_astrobiology`, usa a data de `origem.json`; fora das especiais, usa a data do endereço do post (`/AAAA/MM/DD/` em `url_astrobiology`), que pode ser anterior à da edição.
- `tools/qa/confere_edicao.py` exige `origem.json` legível em toda matéria de uma especial.
