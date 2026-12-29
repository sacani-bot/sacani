---
name: universe-today
description: Use quando o usuário pedir as matérias do Universe Today, o próximo lote, "continua o Universe Today", ou a newsletter a partir de links do universetoday.com; pega os próximos posts da fila do site, acha o artigo científico de cada um e produz uma edição inteira (newsletters, no mínimo 4 imagens por matéria, SEO, postagem do blog ilustrada), publica na seção Newsletter Astrobiologia do spacetoday.com.br e grava no repositório.
---

# Edição Universe Today

O editor quer percorrer o https://www.universetoday.com/ inteiro, do post mais novo ao mais antigo, transformando cada um em newsletter e postagem próprias. O acervo tem quase 25 mil posts e cresce uns cinco por dia: a rotina anda em **lotes de seis matérias**, cada lote é uma edição, e a fila nunca repete. Aqui está só o que muda; o resto vem de `edicao-diaria` ("diária") e `materia-avulsa` ("avulsa"), pelos passos citados. Valem a regra de ouro, as paradas e o "sem confirmações intermediárias" delas.

## Passo a — Preparar e escolher

1. Passo a da diária, sem "Ler a pauta": ferramentas, `git merge --ff-only`, ambiente, `TMP=<rascunho>/space-today-ut` com `fetch src fichas work`.
2. A fila:

```bash
python3 tools/pauta_ut.py situacao --cache "$TMP/cache"
python3 tools/pauta_ut.py proximas --cache "$TMP/cache" --n 14
```

3. Pegue os seis primeiros, na ordem. Saem da fila com `python3 tools/pauta_ut.py pular URL --motivo "…"`:
   - o que a listagem marca `JÁ COBERTO` (mesmo artigo de uma matéria publicada), citando a matéria; exceção: o post traz também um artigo novo, e a matéria é sobre ele;
   - guia de observação, calendário, aviso do site, promoção, vídeo sem texto;
   - assunto igual ao de outro post do mesmo lote (fica o mais completo).
   Se o editor mandar links, a pauta é a lista dele.

## Passo b — Fontes e fichas

Para cada matéria: `python3 tools/pauta_ut.py baixar URL "$TMP/src/NN-slug"` grava `original_editor.txt`, `links.json` e `fotos/` (com `LEIAME.txt`). Depois:

- **Com artigo** (`tipo: "artigo"`): baixe `paper.pdf` pelas receitas do passo b da diária. Confira título, estágio e licença em `https://api.crossref.org/works/<DOI>`. Testado em dezembro de 2026: a IOP entrega o PDF de acesso aberto em `https://iopscience.iop.org/article/<DOI>/pdf`; a Oxford (MNRAS) devolve verificação antirrobô, e o artigo está no arXiv. Baixe também o comunicado que o post cita (é de lá que saem as falas).
- **Sem artigo** (`tipo: "sem-artigo"`): a fonte principal é a primária a que o post leva (página da agência, resumo de congresso, relatório), em `original_<origem>.*`; o post é apoio. Entrevista dada ao próprio Universe Today: o post é a fonte, com crédito.
- **Artigo fechado**: não trave o lote. Procure outra cópia aberta; se não houver, a matéria sai do tipo `"resumo"` (decisão do editor para esta rotina: "caso não tenha o artigo, usar a própria postagem e procurar"), a partir do resumo, do comunicado e do post, e o PDF vai pedido no resumo final.

O Universe Today publica sob CC BY 4.0 (rodapé do site): texto e imagens podem ser usados com crédito, mas cada imagem segue o crédito da própria legenda, e o crédito dela às vezes está errado (imagem do ALMA creditada à NASA): confira na origem. Procure a versão maior de cada imagem na página de onde ela veio.

Hosts bloqueados: junte os que os posts do lote mostram necessários e peça todos numa chamada só de `update_environment`.

**Ficha** no molde da diária, mais: post de origem (endereço, autor, data) e os erros do post já notados. A matéria não é tradução do post.

## Passo c — Criar e produzir

```bash
python3 tools/nova_edicao.py --tipo universe-today --data AAAA-MM-DD --rotulo "Universe Today, lote N"
```

A data é a do dia no Brasil. Segundo lote no mesmo dia: `--nome universe-today-2`. O número do lote é o da última edição `*-universe-today*` mais um.

Uma execução de `tools/rotina/producao.workflow.js` por matéria, todas na mesma mensagem, com `pasta: "AAAA-MM-DD-universe-today"` e `pauta: "universetoday"`. São nove agentes por matéria: dossiê, **imagens** (`editor-de-imagens`: todas as da fonte e do post, no mínimo quatro), redação, checagem, revisão, kit, **SEO** (`editor-seo`), **postagem ilustrada** (`blog/postagem.html` com quatro imagens, por `tools/monta_postagem.py`) e auditoria.

## Passo d — Conferir

Passo d da diária, com a pasta da edição, `titulo_capa` e `olho_capa`, e mais:

```bash
for m in edicoes/$PASTA/[0-9]*/; do node tools/qa/confere_blog.js $m/blog/postagem.html --min 4; done
```

`confere_edicao.py` exige o crédito do post (`url_universetoday`, `titulo_universetoday`, `autor_universetoday`), quatro figuras ou mais e `blog/postagem.html`. Correção em `post-blog.md`, no SEO ou nas legendas pede `monta_postagem.py` de novo. Na revisão final, a lente de títulos e SEO também procura dois títulos do lote disputando a mesma palavra-chave.

## Passo e — Publicar e gravar

**Blog do spacetoday.com.br, sem perguntar, e só com assunto inédito** (decisão do editor). Outras rotinas publicam no mesmo blog, muitas vezes a partir do mesmo post: repetir assunto não pode. Depois do passo d inteiro, com a revisão final aplicada, publique cada matéria com `blog/postagem.html` aprovado, uma por vez, primeiro com `--simular` e depois sem:

```bash
python3 tools/publica_blog.py edicoes/$PASTA/NN-slug --so-inedito "termo 1; termo 2; termo 3" --simular
```

Os termos são dois a quatro nomes próprios do assunto: objeto, missão, empresa, sigla ou sobrenome do autor, também na grafia em inglês; sigla curta ou palavra comum traz resultado demais. `MESMA FONTE`: a postagem não vai ao blog (a exceção é o post que só cita a fonte numa lista, como um balanço do ano); a newsletter sai na seção do mesmo jeito. `MESMO TERMO`: abra os posts listados; se algum tratar da mesma notícia, não publique; se todos forem de outro assunto, repita com `--conferidos "slug; slug"`. O resumo final lista as postagens que ficaram fora e o endereço do texto que já existia.

As imagens são as da própria matéria, com crédito (não as ilustrações geradas da diária), e a produção continua completa, não no modo rápido. Cada endereço tem de responder 200 com as quatro imagens. `blog/publicado.json` entra no commit da edição, e os endereços abrem o resumo final. Erro de um post não para os outros. As postagens de lotes anteriores só vão ao blog a pedido do editor.

Passos e e f da diária: artefato "Space Today — edição Universe Today de D de mês de AAAA", documento das postagens, seção do site (é a seção Newsletter Astrobiologia), commit "Edição Universe Today de D de mês de AAAA: N matérias (lote N)", pull request e merge. `pautas/universe-today.json` entra no commit quando algo foi pulado.

No resumo final, além do molde da diária: posts pulados e por quê, matérias sem artigo, quantos posts faltam na fila (`situacao`) e onde está cada `blog/postagem.html`.
