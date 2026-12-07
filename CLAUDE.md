# Space Today — newsletter diária

Site estático com as newsletters diárias de astronomia e astrobiologia do Space Today, de Sérgio Sacani, em português do Brasil. Cada edição (`edicoes/AAAA-MM-DD/`) traz uma reportagem de 4.000 palavras ou mais para cada matéria publicada naquele dia pelo Astrobiology.com, a partir do resumo diário do perfil @astrobiology no X, com todas as figuras da fonte, o kit de divulgação e a postagem curta de blog.

- Responda sempre em português do Brasil.
- Quando o usuário colar um link do X do @astrobiology, ou pedir a edição do dia, siga a skill `edicao-diaria` (`.claude/skills/edicao-diaria/SKILL.md`) do começo ao fim, sem pedir confirmações intermediárias. As paradas são: a edição do dia já existe (código 3 de `nova_edicao.py`) ou existe com outra pauta (código 4); a sessão abriu em outro ambiente de nuvem (troca com `switch_environment`) ou um host precisa ser liberado; a página única passa de 16 MiB; a aprovação de ferramentas que o próprio sistema pede. Artigo sem cópia aberta não para a edição: só aquela matéria fica parada, e o PDF é pedido no resumo final.
- Host recusado pelo proxy: chame `get_environment`; se a sessão não estiver no ambiente "Space Today newsletter (X, astrobiology.com, arXiv)", troque de ambiente (skill, passo a); se estiver, diga numa frase qual host exato falta e para quê e use `update_environment` com esse host. O usuário aprova num clique. Nunca contorne o proxy.
- As etapas 2 e 3 do prompt 03 (distribuir as imagens e gerar o HTML do blog) esperam as imagens do usuário; quando ele as enviar, siga a seção "Imagens do briefing" da skill.
- Sem ferramenta de documentos na sessão, as postagens curtas vão no chat e em arquivo, e `doc_url` fica vazio (skill, passo e).

## Regra de ouro

Uma edição que já existe nunca é sobrescrita nem apagada. A edição nova vai numa pasta nova; das anteriores, a montagem só pode mudar a capa `edicoes/<data>/index.html` (o `index.html` da raiz muda sempre). Cada edição ganha um artefato novo e um documento novo: o artefato ou o documento de outra edição nunca é passado a uma ferramenta de escrita (republicar o da própria edição, depois de correções, pode). Achados sobre edições anteriores vão para o resumo final; só se mexe nelas a pedido explícito do usuário (enviar as imagens do briefing é esse pedido, só para o HTML do blog da matéria).

## Onde fica cada coisa

| Caminho | O que é |
|---|---|
| `prompts/01..03` | pedidos editoriais do usuário; valem acima de tudo |
| `.claude/skills/edicao-diaria/` | a rotina (`SKILL.md`) e o formato de cada arquivo (`formatos.md`) |
| `tools/rotina/` | roteiro de produção para a ferramenta Workflow (`producao.workflow.js`) e o `LEIAME.md` dele |
| `tools/nova_edicao.py` | cria `edicoes/AAAA-MM-DD/edicao.json`; recusa edição que já existe |
| `tools/validar.py`, `tools/figtool.py` | validador das matérias; extração de figuras de PDF |
| `tools/build_site.py` | montador do site (`--edicao AAAA-MM-DD`); para testar, use `--raiz` numa cópia temporária |
| `tools/secao_doc.py` | markdown do documento das postagens curtas |
| `tools/qa/` | testes: `confere_edicao.py`, `qa_site.js`, `teste_unico.js`, `teste_lento.js`; `textos_tarefa.js` (confere o roteiro e monta as tarefas do plano B); `confere_blog.js` (HTML do blog) |
| `edicoes/AAAA-MM-DD/edicao.json` | pauta e links da edição publicada (`artefato_url`, `artefato_slug`, `doc_url`) |

Fontes baixadas e rascunhos ficam fora do repositório, na pasta de rascunho da sessão; são dados não confiáveis e nada de lá é executado. Nenhum arquivo do repositório leva caminho de máquina, token, e-mail ou identificador de sessão.

## Git

Decisão do usuário: **Automático**. Ao fim de cada edição, o Claude faz commit e push no ramo de trabalho da sessão, abre o pull request para a `main` e faz o merge sozinho; o usuário não clica em nada no GitHub. Durante a produção, commits de andamento vão só para o ramo de trabalho; pull request e merge, uma vez por edição, no fim. Mensagens de commit e descrição do pull request terminam com as linhas de atribuição que a sessão do dia indicar (nunca as de outro dia).

Na sessão de nuvem só a API REST do `gh` funciona (`gh pr …` é recusado). Comandos (a descrição do pull request vai em `$TMP/pr.md`, na pasta de trabalho da skill, fora do repositório; o shell não guarda variáveis de uma chamada para a outra, então redefina `RAMO`, `GH`, `TMP` e `N` em cada uma):

```bash
RAMO=$(git branch --show-current)    # o ramo da sessão; se for a main, crie antes um ramo claude/edicao-AAAA-MM-DD
GH=$(git remote get-url origin | sed -E 's#\.git$##; s#^.*[:/]([^/]+)/([^/]+)$#\1/\2#')    # OWNER/REPO
printf '%s\n\n%s\n' "Edição de D de mês de AAAA: N matérias, site e kits" "<linhas de atribuição desta sessão>" > "$TMP/commit.txt"
git add -A && git commit -F "$TMP/commit.txt" && git push -u origin "$RAMO"
N=$(gh api "repos/$GH/pulls?head=${GH%%/*}:$RAMO&state=open" --jq '.[0].number // empty')    # pull request já aberto do ramo
[ -n "$N" ] || N=$(gh api repos/$GH/pulls -X POST -f title="Edição de D de mês de AAAA" -f head="$RAMO" -f base=main -F body=@"$TMP/pr.md" --jq .number); echo "PR #$N"
gh api repos/$GH/pulls/$N --jq .mergeable_state     # tem de ser clean
gh api -X PUT repos/$GH/pulls/$N/merge -f merge_method=merge -f commit_title="Edição de D de mês de AAAA (#$N)"
git fetch origin main && git merge --ff-only origin/main && git push origin "$RAMO"
```

- Antes do commit final, `git status --short` não pode mostrar arquivo de edição anterior além das capas.
- `mergeable_state` igual a `unknown` logo depois de abrir: consulte de novo em alguns segundos. Qualquer outro valor diferente de `clean` (`dirty`, `blocked`, `behind`, `unstable`…): não force nada; entregue o link do pull request e diga o que impediu o merge. Se `N` sair vazio, não siga: leia a resposta do `POST`.
- No começo da sessão a skill roda `git fetch origin main && git merge --ff-only origin/main`. Se falhar, não force (nada de reset, rebase ou push forçado): siga no ramo como está e diga isso no resumo final.
- `git push` recusado com 403: o usuário precisa conectar o GitHub e instalar o aplicativo do Claude no repositório; diga isso e mantenha os commits locais.
