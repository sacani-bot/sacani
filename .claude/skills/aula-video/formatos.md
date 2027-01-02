# Formatos da aula em vídeo

## `$S/aula.json`

```json
{
 "titulo": "até 28 caracteres, de preferência", "subtitulo": "uma frase",
 "publico": "Aula de pós-graduação em astronomia",
 "fonte": "palestra “Título”, de Nome (Instituição)",
 "credito_padrao": "Reprodução: palestra de Nome, Instituição",
 "via": "palestra de N. Sobrenome, Instituição",
 "arquivo": "Nome_sem_acento_nem_espaco",
 "capa_fig": "f2164", "final_fig": "f2426",
 "titulo_mapa": "título do slide 2, o mapa da aula",
 "notas_capa": "notas do professor", "notas_mapa": "notas do professor",
 "final": {"titulo": "frase de síntese", "topicos": ["4 itens"], "notas": "notas do professor"},
 "modulos": [{"n": 1, "nome": "até 28 caracteres", "inicio": "mm:ss"}]
}
```

Até 12 módulos, numerados de 1 em diante. `capa_fig` e `final_fig`: imagens bonitas que aceitem corte vertical.

## `$S/base.md`

1. **Cabeçalho**: fonte, onde está a transcrição, público, regras (português do Brasil, rigor, reescrever e aprofundar em vez de copiar a fala, separar o que é da palestra do que é complemento, não inventar referência nem número, sem emoji).
2. **Nomes que a transcrição errou**: a grafia certa.
3. **Correções e precisões obrigatórias**: uma linha por item, com o valor certo, a referência quando souber e o que a fala disse.
4. **Catálogo de figuras**, por módulo: `M1: f0020 o que é | f0040 o que é …`. Diga o que a imagem mostra e o crédito escrito nela; identificação incerta vai marcada como incerta.

## O que os agentes gravam

| Arquivo | Conteúdo |
|---|---|
| `fig/<id>.png` | recorte do quadro `raw/<id sem letra>.png` |
| `out/cat/c*.json` | lista de `{id, legenda, credito, tempo, alt}` |
| `out/sl/s*.json` | slides em ordem: `{modulo, tipo, titulo, topicos, destaque, equacao, figs, tabela, notas}`; tipos `cheia`, `lado`, `duas`, `tabela` |
| `out/cap/NN.html`, `gNN.html` | capítulo e gabarito resumido |
| `out/cap/00, 90, 91, 92, 93.html` | como usar, formulário, glossário, linha do tempo, seminários |
| `out/prof/enunNN.txt`, `enun.json` | saída de `enunciados.py` |
| `out/prof/rNN.html` | um `<div class="sol" data-n="N">` por exercício |

O formato completo de cada um está nos pedidos de `tools/aula/aula.workflow.js`.
