---
name: astronomy-daily
description: Use quando o usuário mandar um link de episódio do podcast Astronomy Daily (astronomydaily.io/episodes/…), com ou sem outras instruções; lê a transcrição, faz a decupagem, separa as notícias, tira as de observação do céu e de lançamento de foguetes e produz a edição inteira (reportagem, quatro ilustrações ultrarrealistas geradas, kit e postagem ilustrada por notícia, portal único e roteiro de podcast de 20 a 30 minutos), publica e grava no repositório.
---

# Edição Astronomy Daily

O editor manda só o link do episódio; a rotina vai do começo ao fim sem confirmações, com alvo de 15 minutos. Vale a regra de ouro de `CLAUDE.md`. O que não está aqui vem de `edicao-diaria` ("diária"), pelos passos citados.

## a. Baixar e decupar (até 3 minutos)

1. `git fetch origin main && git merge --ff-only origin/main`. `TMP=<rascunho>/ad`, fora do repositório, com `src` e `work`.
2. `python3 tools/episodio.py URL "$TMP/src"` grava `transcricao.txt`, `blog_episodio.txt` (traz a lista de fontes de cada notícia) e `episodio.json` (data e título). Host recusado: `update_environment`, como em `CLAUDE.md`.
3. `python3 tools/nova_edicao.py --tipo astronomy-daily --data <data do episódio> --pauta-url URL --rotulo "Astronomy Daily, S5ENNN"`. Código 3: a edição já existe; pare e pergunte.
4. Leia a transcrição inteira e grave `edicoes/<pasta>/decupagem.md` (molde: a edição `2026-12-28-astronomy-daily`): trecho, assunto, o que é dito, decisão e motivo.
   - **Sai**: observação do céu (o que ver, chuva de meteoros, conjunção, eclipse para assistir) e lançamento de foguete (notícia cujo fato é o lançamento, o adiamento ou a contagem).
   - **Sai também**: notícia que uma edição posterior já superou (diga qual) e lembrança histórica sem fato novo.
   - **Assunto que o Space Today já publicou** (procure com `grep` em `edicoes/*/*/materia.md`): entra com texto inteiramente novo; copie o dossiê e a matéria antigos para `$TMP/src` e diga isso em `notas`.
   - **Fica**: experimento ou missão que por acaso acabou de subir, com foco no que ela faz; teste de solo; plano de missão. Na dúvida, fica, e o resumo final diz.
5. Baixe para `$TMP/src`, com `curl`, as fontes primárias citadas no blog do episódio (NASA, artigo em PDF mais `pdftotext`, comunicado) e confira por busca o que mudou depois da gravação: o episódio envelhece em horas. Peça de uma vez só os hosts que faltarem. Site que responde 403 por conta própria não é contornado (testado: spaceflightnow.com e aerospaceamerica.aiaa.org recusam; www.science.org pede verificação de navegador: use os resumos oficiais de `api.crossref.org` e a cobertura, e diga isso no texto). DOI que ainda não responde: o “Saiba mais” da postagem leva ao arXiv.

## b. Produzir

Uma execução de `tools/rotina/episodio.workflow.js` por notícia, **todas na mesma mensagem** (cinco agentes cada: apuração e ilustrações juntas, reportagem e kit juntos, checagem). `args` no comentário do arquivo; em `notas` vão as armadilhas da notícia: o que é plano, o que mudou, nome que a transcrição automática grafou errado, divergência entre fontes, o que a ilustração não pode mostrar. `slug`: `NN-assunto`.

As ilustrações saem do gerador do Gamma (`mcp__Gamma__generate_image`, cerca de 70 créditos cada). Sem o Gamma na sessão, diga ao usuário e entregue os textos com o briefing. Nesta edição, e só nela, imagem gerada por inteligência artificial entra na newsletter, a pedido do editor, sempre com esse crédito.

Quando todas as reportagens existirem, rode `tools/rotina/podcast.workflow.js` com `slugs` na ordem que conta melhor a história e um `fio` em uma frase.

## c. Conferir, montar e publicar

1. `titulo_capa` e `olho_capa` em `edicao.json`; `python3 tools/validar.py tudo` em cada matéria (`--sem-artigo` se for o caso); `python3 tools/qa/confere_edicao.py edicoes/<pasta>`; `python3 tools/build_site.py --edicao <pasta>`; `node tools/qa/qa_site.js --edicao <pasta>` e `node tools/qa/teste_unico.js edicoes/<pasta>/edicao-completa.html`. Veja as ilustrações numa folha de contato.
2. Passo e da diária: artefato "Space Today — edição Astronomy Daily de D de mês de AAAA", documento das postagens e seção do site. O DOCX do roteiro (`$TMP/roteiro-podcast.docx`) vai ao usuário com `SendUserFile`; o texto fica em `edicoes/<pasta>/roteiro-podcast.md`.
3. Git como em `CLAUDE.md`: "Edição Astronomy Daily de D de mês de AAAA: N matérias".
4. Resumo final curto: links, tabela das matérias, o que saiu e por quê, o que mudou depois do episódio, pendências e o tempo gasto.
