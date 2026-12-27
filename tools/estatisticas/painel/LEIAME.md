# Painel de estatísticas do Space Today

`index.html` é a página privada do dono: um arquivo só, HTML, CSS e JavaScript puros, sem etapa de montagem. Edite-o direto.

- Só lê: assina uma vez a coleção `painel` do banco do artefato (`estado`, `hoje`, `7d`, `28d`, `90d`, `12m`). Nunca chama o site, nunca escreve no banco e nunca pede a chave.
- Declaração do artefato: `{"db":{"rules":[{"path":"","read":"owner","write":"owner"}]},"downloads":true}`.
- Única rede externa: Google Fonts. Não há dado de exemplo no arquivo.
- Com `demonstracao: true` no documento `estado`, o topo avisa que os números são fictícios. A sincronização real substitui o documento e o aviso some.
- No navegador ficam guardados só os campos do simulador (`st-simulador-v1`) e o último período escolhido (`st-periodo`; na falta dele, 7 dias).

## Testes

Precisam de Node e Playwright com Chromium. Os dados em `testes/dados-falsos.js` são fictícios e o `window.claude` é imitado por `testes/simulador-claude.js`, injetado de fora.

```
node testes/testa.js
node testes/captura.js <pasta> 1440,720,390 light,dark visao,conteudo,origens,dinheiro,coleta 7d
```

`testa.js` cobre estados (vazio, carregando, sem banco, falha, sem dia fechado, parcial, formato desconhecido, dado quebrado), texto hostil, avisos, conta do simulador, busca, CSV, teclado, toque, contraste e rede.

## Escolhas onde o contrato deixava aberto

- O título de cada seção é o achado do período (dia de pico, página mais lida, canal principal), calculado dos dados.
- O gráfico do topo troca de medida (visualizações, visitantes, sessões, ações). A linha do período anterior só existe para visualizações, a única série anterior que o site envia.
- Barras são HTML, não SVG; série e mapa de calor são SVG.
- No simulador, cada fonte é arredondada para o real inteiro e o total é a soma desses valores, para a tabela fechar.
- Quando a data de início e a de fim caem em anos diferentes, as duas mostram o ano.
- "Hoje" só leva esse nome se o dia dos dados for o de hoje no fuso do site; senão, mostra a data e "ainda sem dados de hoje".
- CSV com todos os campos entre aspas; texto que começaria uma fórmula ganha um apóstrofo, também na cópia.
- Período de 91 dias aparece como "3 meses".
- A tabela de páginas não mostra a taxa por página; ela está em Dinheiro.
