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
edicoes/AAAA-MM-DD/edicao.json     dados da edição (link da pauta)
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
```

## Como montar o site de novo

```
pip install pymupdf pillow
python3 tools/build_site.py
```

O comando lê as matérias de `edicoes/` e regrava as páginas `index.html` e `kit.html` de cada
matéria, a capa de cada edição, a capa do site e a edição em arquivo único.

## Duas formas de publicar

- **Site em várias páginas** (`index.html` na raiz e as páginas de cada matéria): para hospedagem
  comum, em que o servidor entrega todos os arquivos. Cada página é leve e abre sozinha.
- **Edição em arquivo único** (`edicoes/AAAA-MM-DD/edicao-completa.html`): a capa, as newsletters
  e os kits são vistas da mesma página, trocadas pela âncora (`#materia-3`, `#kit-3`, `#sumario`).
  É a versão publicada como artefato no Claude, cujo visualizador, em alguns navegadores (Safari
  e aplicativos do iPhone e do iPad, por exemplo), só entrega a página principal: os demais
  arquivos são recusados e as matérias não abririam. As figuras entram em WebP (1400 px) para a
  página caber no teto de 16 MiB; os PNG originais, em 300 dpi, ficam em `imagens/`.

## Controle de qualidade

```
python3 tools/validar.py tudo edicoes/AAAA-MM-DD/NN-slug
```

Confere o mínimo de 4000 palavras, as expressões proibidas, o tamanho dos parágrafos, o uso de
todas as figuras, as 30 tags, o meta-texto e as medidas da postagem curta.

Critérios de medida adotados pelo validador:

- Parágrafos da reportagem: a regra "de quatro a doze linhas" é medida em linhas de original
  (cerca de 15 palavras por linha), o que dá de 45 a 185 palavras por parágrafo. Na página, em
  coluna de 680 px, os parágrafos mais longos ocupam mais de doze linhas de tela.
- Postagem curta: o corpo tem de 700 a 850 palavras em 16 a 20 parágrafos de 25 a 60 palavras;
  o intertítulo, a linha da revista e o "Saiba mais" ficam fora dessa conta, mas as postagens
  desta edição somam no máximo 850 palavras mesmo com eles.
- Iniciais de nomes próprios ("Daniel A. Yahalomi") não contam como fim de frase.

Para extrair figuras de um PDF novo: `python3 tools/figtool.py auto artigo.pdf saida/` e, para
ajustes, `figtool.py page` e `figtool.py clip` (rode `tools/figtool.py -h`).
