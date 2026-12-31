# Space Today — newsletter diária

Site estático com as newsletters diárias de astronomia e astrobiologia do Space Today, de Sérgio Sacani, em português do Brasil. Cada edição (`edicoes/AAAA-MM-DD/`) traz uma reportagem de 4.000 palavras ou mais para cada matéria publicada naquele dia pelo Astrobiology.com, a partir do resumo diário do perfil @astrobiology no X, com todas as figuras da fonte, o kit de divulgação e a postagem curta de blog.

- Responda sempre em português do Brasil.
- Quando o usuário colar um link do X do @astrobiology, mandar os links das matérias do dia do Astrobiology.com ou pedir a edição do dia, siga a skill `edicao-diaria` (`.claude/skills/edicao-diaria/SKILL.md`) do começo ao fim, sem pedir confirmações intermediárias. As paradas são: a edição do dia já existe (código 3 de `nova_edicao.py`) ou existe com outra pauta (código 4); a sessão abriu em outro ambiente de nuvem (troca com `switch_environment`) ou um host precisa ser liberado; a página única passa de 16 MiB; a aprovação de ferramentas que o próprio sistema pede. Artigo sem cópia aberta não para a edição: só aquela matéria fica parada, e o PDF é pedido no resumo final.
- Quando o usuário mandar uma fonte primária (artigo, PDF, link, DOI, comunicado ou texto colado) pedindo a newsletter ou a matéria dela, ou pedir para juntar matérias numa newsletter só, siga a skill `materia-avulsa` (`.claude/skills/materia-avulsa/SKILL.md`) do começo ao fim, sem pedir confirmações intermediárias. As paradas são as da diária e mais uma: falta a fonte aberta (cópia aberta do artigo, endereço público do texto ou imagem real), pedida ao editor. Exceção: o PDF que a edição diária pediu para uma matéria parada não é avulsa; segue o passo b, item 4, da `edicao-diaria`, na própria edição.
- Quando o usuário pedir as matérias do Universe Today, o próximo lote ou mandar links do universetoday.com, siga a skill `universe-today` (`.claude/skills/universe-today/SKILL.md`) do começo ao fim, do mesmo jeito: lote de seis matérias da fila do site, com no mínimo quatro imagens cada e a postagem do blog já ilustrada, publicada no spacetoday.com.br por `tools/publica_blog.py --so-inedito`, sem perguntar, só quando o blog ainda não tem o assunto (decisão do editor; outras rotinas também publicam lá). A produção é a completa, não o modo rápido. Artigo fechado não para o lote.
- Quando o usuário mandar um link de episódio do Astronomy Daily (astronomydaily.io/episodes/…), mesmo sem dizer mais nada, siga a skill `astronomy-daily` (`.claude/skills/astronomy-daily/SKILL.md`) do começo ao fim, com alvo de 15 minutos: decupagem, notícias sem as de observação do céu e de lançamento de foguetes, reportagem e postagem com quatro ilustrações geradas por matéria, portal único e roteiro de podcast de 20 a 30 minutos.
- Quando o usuário mandar um artigo científico e pedir **roteiro** (vídeo ou podcast), artigo destrinchado ou animações, siga a skill `roteiro-artigo` (`.claude/skills/roteiro-artigo/SKILL.md`) do começo ao fim, em até 15 minutos. Não é edição da newsletter: nada do artigo nem das entregas vai para o repositório.
- Quando o usuário pedir um **vídeo especial**, um roteiro longo, de documentário ou "o mais completo possível" (missão, pessoa, objeto, descoberta, acidente), com ou sem transcrição, PDF ou link para servir de base, siga a skill `video-especial` (`.claude/skills/video-especial/SKILL.md`) do começo ao fim, sem confirmações intermediárias e sem encerrar a vez enquanto os agentes trabalham: pesquisa profunda, roteiro inteiro, revisão independente, versão de 1 hora e dossiê de apoio, em Word e PDF. Texto de outro autor é só base de tema. Nada do vídeo vai para o repositório.
- Host recusado pelo proxy: chame `get_environment`; se a sessão não estiver no ambiente "Space Today newsletter (X, astrobiology.com, arXiv)", troque de ambiente (skill, passo a); se estiver, diga numa frase qual host exato falta e para quê e use `update_environment` com esse host. O usuário aprova num clique. Nunca contorne o proxy.
- **Modo rápido e blog no ar (decisão do editor):** a edição diária roda no modo rápido, com alvo de 15 minutos (`tools/rotina/rapida.workflow.js`, sem checagem, revisão e auditoria separadas). Cada postagem de blog sai com quatro ilustrações geradas (Gamma) e é publicada no spacetoday.com.br por `tools/publica_blog.py`, sem perguntar. Se o usuário enviar imagens do briefing depois, siga a seção "Imagens do briefing" da skill `edicao-diaria`, que troca as imagens do post já publicado.
- Sem ferramenta de documentos na sessão, as postagens curtas vão no chat e em arquivo, e `doc_url` fica vazio (skill, passo e).

## Regra de ouro

Uma edição que já existe nunca é sobrescrita nem apagada. A edição nova vai numa pasta nova; das anteriores, a montagem só pode mudar a capa `edicoes/<pasta>/index.html` (o `index.html` da raiz muda sempre). Vale igual para matérias avulsas e edições especiais: a especial copia as matérias, e as correções da junção ficam só nas cópias. Cada edição ganha um artefato novo e um documento novo: o artefato ou o documento de outra edição nunca é passado a uma ferramenta de escrita (republicar o da própria edição, depois de correções, pode). Achados sobre edições anteriores vão para o resumo final; só se mexe nelas a pedido explícito do usuário (enviar as imagens do briefing é esse pedido, só para o HTML do blog da matéria).

## Onde fica cada coisa

| Caminho | O que é |
|---|---|
| `prompts/01..03` | pedidos editoriais do usuário; valem acima de tudo |
| `.claude/skills/edicao-diaria/` | a rotina (`SKILL.md`) e o formato de cada arquivo (`formatos.md`) |
| `.claude/skills/materia-avulsa/` | matéria avulsa a partir de uma fonte enviada pelo editor e junção numa edição especial (`SKILL.md`) |
| `.claude/skills/universe-today/` | edição Universe Today: fila do site em lotes (`SKILL.md`) |
| `.claude/skills/astronomy-daily/`, `tools/episodio.py`, `tools/rotina/episodio.workflow.js`, `tools/rotina/podcast.workflow.js`, `tools/roteiro/podcast_docx.py` | edição Astronomy Daily: a rotina, o baixador do episódio, a produção por notícia, o roteiro do podcast e a conferência dele; cada edição guarda também `decupagem.md` e `roteiro-podcast.md` |
| `.claude/skills/roteiro-artigo/`, `tools/roteiro/` | artigo científico em roteiros de vídeo e podcast, PDF grifado e animações (`grifar.py`, `roteiro_docx.py`, `render_anim.js`) |
| `.claude/skills/video-especial/`, `tools/especial/`, `tools/rotina/especial-*.workflow.js` | vídeo especial: a rotina e os formatos; as ferramentas (pasta de trabalho, conferência do texto, versão curta, dossiê, Word e PDF); os agentes de pesquisa, revisão e prova final. Testes: `tools/qa/teste_especial.py` (ferramentas) e `tools/qa/tarefas_especial.js` (confere os roteiros dos agentes e monta as tarefas do plano B) |
| `leitor-artigos/` | aplicativo local à parte (não é edição da newsletter): lê um PDF e entrega grifos, história, mapa mental, roteiros, animações e slides; `LEIAME.md` explica. `dados/` e `.venv/` nunca vão para o repositório |
| `tools/pauta_ut.py`, `pautas/universe-today.json` | fila do Universe Today (o que falta, o que já foi, posts pulados e o motivo) |
| `tools/monta_postagem.py`, `tools/publica_blog.py` | HTML do blog com as imagens da própria matéria; publicação dele no WordPress do spacetoday.com.br (grava `blog/publicado.json`) |
| `tools/rotina/rapida.workflow.js` | modo rápido da edição (padrão): dossiê com ilustrações em paralelo, reportagem e kit lado a lado, fechamento com o HTML do blog |
| `tools/rotina/` | roteiro de produção para a ferramenta Workflow (`producao.workflow.js`) e o `LEIAME.md` dele |
| `.claude/agents/` | os especialistas do roteiro: `leitor-artigo-cientifico` (leitura da fonte e checagem) e `redator-newsletter` (redação, revisão, kit e postagem); na edição Universe Today, também `editor-de-imagens` e `editor-seo`; na Astronomy Daily, `ilustrador` e `roteirista-podcast` |
| `tools/nova_edicao.py` | cria `edicoes/<pasta>/edicao.json` (diária ou, com `--tipo avulsa`, avulsa); recusa edição que já existe |
| `tools/juntar.py` | junta matérias prontas, em cópia, numa edição especial nova; `--listar` mostra o que há |
| `tools/validar.py`, `tools/figtool.py` | validador das matérias; extração de figuras de PDF |
| `tools/build_site.py` | montador do site (`--edicao <pasta>`); para testar, use `--raiz` numa cópia temporária |
| `tools/secao_doc.py` | markdown do documento das postagens curtas |
| `tools/exporta_site.py`, `tools/envia_site.py` | versão pública do site (sem kit, recursos separados) e envio dela para a seção https://spacetoday.com.br/newsletter-astrobiologia/ (só o que mudou) |
| `tools/wordpress/` | plugin WordPress que serve a seção e recebe os arquivos (`space-today-newsletter/`) e o empacotador do zip (`empacota.py`) |
| `tools/qa/` | testes: `confere_edicao.py`, `qa_site.js`, `teste_unico.js`, `teste_lento.js`, `confere_site_publico.js` (versão pública, no disco ou no site); `textos_tarefa.js` (confere o roteiro e monta as tarefas do plano B); `confere_blog.js` (HTML do blog) |
| `edicoes/<pasta>/` | `AAAA-MM-DD` na diária (data das notícias); `AAAA-MM-DD-<nome>` na avulsa (dia em que o editor mandou a fonte) e na especial (dia da junção) |
| `edicoes/<pasta>/edicao.json` | tipo, pauta (ou fonte do editor, ou origem das cópias) e links da edição publicada (`artefato_url`, `artefato_slug`, `doc_url`; na edição dividida em partes, também `partes` e `artefatos_partes`) |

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

- Matéria avulsa: commit, título do pull request e do merge "Matéria avulsa de D de mês de AAAA: <rótulo>"; edição especial: "Edição especial de D de mês de AAAA: <rótulo>" (o merge acrescenta " (#N)"). Ramo novo, se a sessão estiver na `main`: `claude/edicao-<pasta>`.
- Antes do commit final, `git status --short` não pode mostrar arquivo de edição anterior além das capas.
- Edição Astronomy Daily: "Edição Astronomy Daily de D de mês de AAAA: N matérias".
- Edição Universe Today: "Edição Universe Today de D de mês de AAAA: N matérias (lote N)".
- `mergeable_state` igual a `unknown` logo depois de abrir: consulte de novo em alguns segundos. Qualquer outro valor diferente de `clean` (`dirty`, `blocked`, `behind`, `unstable`…): não force nada; entregue o link do pull request e diga o que impediu o merge. Se `N` sair vazio, não siga: leia a resposta do `POST`.
- No começo da sessão a skill roda `git fetch origin main && git merge --ff-only origin/main`. Se falhar, não force (nada de reset, rebase ou push forçado): siga no ramo como está e diga isso no resumo final.
- `git push` recusado com 403: o usuário precisa conectar o GitHub e instalar o aplicativo do Claude no repositório; diga isso e mantenha os commits locais.
