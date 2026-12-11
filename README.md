# Space Today — newsletter diária

Site estático com as newsletters de astronomia e exploração espacial do Space Today.
Cada edição reúne as matérias do dia, escritas em português do Brasil a partir do artigo
científico original (ou do relato de campo) de cada item da pauta.

Abra `index.html` para ver a edição mais recente.

## Como o site está organizado

```
index.html                         capa: edição mais recente e lista das demais
edicoes/AAAA-MM-DD/index.html      capa da edição
edicoes/AAAA-MM-DD/edicao-completa.html   a edição inteira em um só arquivo (capa, newsletters e kits)
edicoes/AAAA-MM-DD/edicao-completa-parte1.html …   só na edição dividida em partes, no lugar do anterior
edicoes/AAAA-MM-DD/edicao.json     dados da edição (link da pauta)
edicoes/AAAA-MM-DD-nome/           matéria avulsa ou edição especial, com os mesmos arquivos
edicoes/AAAA-MM-DD/NN-slug/
    index.html      newsletter em arquivo único (texto integral, figuras e fontes embutidas)
    kit.html        pacote de divulgação: metadados, 30 tags, meta-texto, postagem curta, SEO, imagens
    materia.md      texto integral da reportagem (um parágrafo por linha; [[FIGURA:figNN]] marca cada figura)
    editorial.json  cartola, título, linha fina, chamada para redes, tags e fontes
    fonte.json      ficha da fonte: autores, periódico, DOI/arXiv, licença
    figuras.json    legenda original, legenda em português, texto alternativo e crédito de cada figura
    imagens/        figuras originais extraídas da fonte (PNG, 300 dpi)
    kit.json        30 tags em maiúsculas, meta-texto, bloco SEO e briefing de imagens
    post-blog.md    postagem curta no estilo Universe Today / Space.com
    dossie.md       inventário de dados da fonte usado na redação
    verificacao.md  relatório da checagem de fatos, com pendências para o editor
prompts/            os prompts editoriais usados na produção
tools/              ferramentas: extração de figuras, validação e montagem do site
tools/nova_edicao.py    cria a pasta de uma edição nova ou de uma matéria avulsa (recusa edição que já existe)
tools/juntar.py         copia matérias prontas para uma edição especial nova
tools/secao_doc.py      gera o markdown do documento das postagens curtas
tools/rotina/           roteiro de produção das matérias para a ferramenta Workflow, com LEIAME.md
tools/qa/               conferências de fechamento e testes de navegador da edição
CLAUDE.md               instruções permanentes para o Claude: rotina, regra de ouro e Git
.claude/skills/edicao-diaria/   a rotina diária passo a passo (SKILL.md) e o formato de cada arquivo (formatos.md)
.claude/skills/materia-avulsa/  a matéria avulsa e a edição especial, passo a passo (SKILL.md)
```

## Rotina diária

Para pedir a edição de amanhã, abra uma sessão do Claude Code neste repositório, no ambiente de
nuvem "Space Today newsletter (X, astrobiology.com, arXiv)", e cole o link do post do dia do
@astrobiology no X (`https://x.com/astrobiology/status/…`), ou escreva `/edicao-diaria` seguido do
link. Não é preciso dizer mais nada: o Claude segue a skill `edicao-diaria` do começo ao fim. As
paradas são: a edição daquele dia já existe (ou existe com outra pauta); a sessão abriu em outro
ambiente (o Claude pede a troca, aprovada num clique) ou um site novo precisa ser liberado no
ambiente (também um clique); a edição em página única passa de 16 MiB; o próprio sistema pede a
aprovação de uma ferramenta. Artigo sem cópia aberta não para a edição: só aquela matéria fica
parada, e o PDF é pedido no resumo final.

O que é gerado:

- a pasta `edicoes/AAAA-MM-DD/`, com uma reportagem de 4.000 palavras ou mais para cada matéria do
  dia, as figuras da fonte, o relatório de checagem, o kit de divulgação e a postagem curta;
- o site remontado: a capa da raiz passa a ser a da última pasta na ordem do nome (em geral, a
  edição nova; uma avulsa ou especial da mesma data fica na frente) e, das edições anteriores, só
  muda a capa, que ganha o link da nova;
- um artefato novo no Claude com a edição inteira em página única (ou um por parte, quando o
  editor pede a divisão) e um documento novo com as postagens curtas para o blog;
- commit, pull request e merge na `main`, feitos pelo próprio Claude;
- um resumo com os links, a tabela das matérias e as pendências que pedem decisão.

Os links de cada edição ficam em `edicoes/AAAA-MM-DD/edicao.json`: `pauta_url` (o post do X),
`titulo_capa` e `olho_capa` (o título e o olho da capa, escritos a cada dia), `artefato_url` e `artefato_slug` (o site da edição), `doc_url` (o documento das postagens curtas) e, só na edição dividida, `partes` e `artefatos_partes` (a divisão e o artefato de cada parte).
As etapas 2 e 3 do prompt de postagem (distribuir as imagens e gerar o HTML do blog) esperam as
imagens geradas a partir do briefing de cada kit: envie-as numa sessão, dizendo de que matéria são,
e o Claude grava o HTML em `edicoes/AAAA-MM-DD/NN-slug/blog/` e entrega o ZIP das imagens.

## Matérias avulsas e edições especiais

Fora da pauta do @astrobiology, o editor pode mandar uma fonte primária (link de artigo, DOI, arXiv,
comunicado, PDF anexado ou texto colado) e pedir a newsletter dela. O Claude segue a skill
`materia-avulsa` e produz uma **matéria avulsa** em `edicoes/AAAA-MM-DD-nome/` (a data é a do dia em
que a fonte chegou), com o mesmo pacote de uma matéria da edição diária: reportagem, figuras, kit,
postagem curta, artefato novo e documento novo. Além das paradas da rotina diária, ele só pergunta
pelo PDF, pelo link ou por uma imagem, quando a fonte não tem cópia aberta ou imagem real. Depois,
se o editor pedir para juntar matérias, `tools/juntar.py` copia as escolhidas para uma **edição
especial** nova (`edicoes/AAAA-MM-DD-especial-nome/`), com artefato e documento próprios; as
originais nunca mudam.

## Como montar o site de novo

```
pip install pymupdf pillow
python3 tools/build_site.py --edicao AAAA-MM-DD
```

O comando lê as matérias de `edicoes/AAAA-MM-DD/` e regrava as páginas `index.html` e `kit.html` de
cada matéria, a capa da edição e a edição em arquivo único, além da capa do site e das capas das
outras edições (que listam as demais). Sem `--edicao`, as páginas de todas as edições são refeitas, o
que altera edições anteriores: só a pedido explícito do editor (por exemplo, depois de uma mudança no
montador), conferindo com `git diff` o que mudou.

## Duas formas de publicar

- **Site em várias páginas** (`index.html` na raiz e as páginas de cada matéria): para hospedagem
  comum, em que o servidor entrega todos os arquivos. Cada página é leve e abre sozinha.
- **Edição em arquivo único** (`edicoes/AAAA-MM-DD/edicao-completa.html`): a capa, as newsletters
  e os kits são vistas da mesma página, trocadas pela âncora (`#materia-3`, `#kit-3`, `#sumario`).
  É a versão publicada como artefato no Claude, cujo visualizador, em alguns navegadores (Safari
  e aplicativos do iPhone e do iPad, por exemplo), só entrega a página principal: os demais
  arquivos são recusados e as matérias não abririam. As figuras entram em WebP (1400 px) para a
  página caber no teto de 16 MiB; os PNG originais ficam em `imagens/`. Edição grande demais para
  esse teto sai dividida, se o editor pedir (campo `partes` de `edicao.json`), em
  `edicao-completa-parte1.html`, `edicao-completa-parte2.html`…: uma página única por parte, cada
  uma num artefato, com uma faixa na capa que cita as matérias das outras partes.

## Controle de qualidade

```
python3 tools/validar.py tudo edicoes/AAAA-MM-DD/NN-slug
```

Confere o mínimo de 4000 palavras, as expressões proibidas, o tamanho dos parágrafos, o uso de
todas as figuras, as 30 tags, o meta-texto e as medidas da postagem curta.

Critérios de medida adotados pelo validador:

- Parágrafos da reportagem: a regra "de quatro a doze linhas" é medida em linhas de original
  (cerca de 15 palavras por linha), o que dá de 55 a 185 palavras por parágrafo (o ideal é de 70 a
  150). Na página, em coluna de 680 px, os parágrafos mais longos ocupam mais de doze linhas de tela.
- Postagem curta: o corpo tem de 700 a 850 palavras em 16 a 20 parágrafos de 25 a 60 palavras;
  o intertítulo, a linha da revista e o "Saiba mais" ficam fora dessa conta, mas a rotina exige que
  a postagem, contando tudo, não passe de 850 palavras (conferido por `tools/qa/confere_edicao.py`).
- Iniciais de nomes próprios ("Daniel A. Yahalomi") não contam como fim de frase.

Para extrair figuras de um PDF novo: `python3 tools/figtool.py auto artigo.pdf saida/` e, para
ajustes, `figtool.py page` e `figtool.py clip` (rode `tools/figtool.py -h`).
