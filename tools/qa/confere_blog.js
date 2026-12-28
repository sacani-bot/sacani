#!/usr/bin/env node
// confere_blog — confere o HTML do blog das etapas 2 e 3 de prompts/03-postagem-universe-today-space.md.
//
// Uso: node tools/qa/confere_blog.js ARQUIVO.html [--min N]      (--min: mínimo de figuras; o padrão é 1)
//
// Abre o arquivo no Chromium sem interface (Playwright já instalado; não instala nada) e confere:
//   - as marcas <!-- INÍCIO DO POST --> e <!-- FIM DO POST -->, nessa ordem, com comentários antes delas;
//   - no trecho a copiar: um <h1>, um <h2>, de 1 a 4 <figure class="wp-block-image"> com <img> e <figcaption>,
//     nenhum marcador [IMAGEM n] e a linha "Saiba mais" com link;
//   - cada imagem embutida em base64 como JPEG, com alt, width e height, e carregada de fato no navegador
//     (largura diferente de 1400 px gera AVISO).
// Código de saída: 0 sem erros (avisos não reprovam); 1 com erro; 2 se os argumentos são inválidos.
'use strict';
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const arq = process.argv[2];
const comMin = process.argv.length === 5 && process.argv[3] === '--min' && /^[1-4]$/.test(process.argv[4]);
const MIN = comMin ? Number(process.argv[4]) : 1;
if ((process.argv.length !== 3 && !comMin) || !fs.existsSync(arq)) {
  console.error('uso: node tools/qa/confere_blog.js ARQUIVO.html [--min N]');
  process.exit(2);
}
const html = fs.readFileSync(arq, 'utf8');
const erros = [];
const avisos = [];
const ini = html.indexOf('<!-- INÍCIO DO POST -->');
const fim = html.indexOf('<!-- FIM DO POST -->');
if (ini < 0 || fim < 0 || fim < ini) erros.push('faltam as marcas <!-- INÍCIO DO POST --> e <!-- FIM DO POST --> (nessa ordem)');
if (!/<!--[\s\S]*?-->/.test(html.slice(0, ini < 0 ? 0 : ini))) erros.push('faltam os comentários iniciais (título, slug e meta-descrição) antes do trecho a copiar');
const post = ini >= 0 && fim > ini ? html.slice(ini, fim) : html;
const conta = (re) => (post.match(re) || []).length;
if (conta(/<h1[\s>]/g) !== 1) erros.push('o trecho a copiar deve ter exatamente um <h1> (tem ' + conta(/<h1[\s>]/g) + ')');
if (conta(/<h2[\s>]/g) !== 1) avisos.push('o trecho a copiar tem ' + conta(/<h2[\s>]/g) + ' <h2> (a postagem tem um intertítulo)');
const figs = post.match(/<figure[^>]*class="[^"]*wp-block-image[^"]*"[^>]*>[\s\S]*?<\/figure>/g) || [];
if (figs.length < MIN || figs.length > 4) erros.push('o trecho a copiar deve ter de ' + MIN + ' a 4 <figure class="wp-block-image"> (tem ' + figs.length + ')');
figs.forEach((f, i) => {
  const img = (f.match(/<img\b[^>]*>/) || [''])[0];
  if (!/<figcaption[\s>]/.test(f)) erros.push('figura ' + (i + 1) + ' sem <figcaption>');
  if (!/\ssrc="data:image\/jpeg;base64,/.test(img)) erros.push('figura ' + (i + 1) + ': a imagem não está embutida em base64 como JPEG');
  if (!/\salt="[^"]+"/.test(img)) erros.push('figura ' + (i + 1) + ': <img> sem alt');
  if (!/\swidth="\d+"/.test(img) || !/\sheight="\d+"/.test(img)) erros.push('figura ' + (i + 1) + ': <img> sem width e height');
});
if (/\[IMAGEM \d\]/.test(post)) erros.push('sobrou marcador [IMAGEM n] no texto');
if (!/Saiba mais:?[\s\S]{0,40}<a\s[^>]*href="https?:\/\//.test(post)) erros.push('falta a linha "Saiba mais" com link');

(async () => {
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage();
  await pagina.goto('file://' + path.resolve(arq), { waitUntil: 'load' });
  const imgs = await pagina.$$eval('figure.wp-block-image img', (lista) => lista.map((i) => ({ ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth })));
  await navegador.close();
  imgs.forEach((r, i) => {
    if (!r.ok) erros.push('figura ' + (i + 1) + ': a imagem não carregou no navegador');
    else if (r.w !== 1400) avisos.push('figura ' + (i + 1) + ': a imagem tem ' + r.w + ' px de largura (o pedido é 1400 px)');
  });
  console.log('== ' + path.basename(arq) + ': ' + figs.length + ' figura(s), ' + imgs.filter((r) => r.ok).length + ' carregada(s) no Chromium');
  avisos.forEach((a) => console.log('   AVISO: ' + a));
  erros.forEach((e) => console.log('   ERRO : ' + e));
  console.log(erros.length ? '-> REPROVADO (' + erros.length + ' erro(s))' : '-> APROVADO');
  process.exit(erros.length ? 1 : 0);
})().catch((e) => {
  console.error('ERRO ao abrir no navegador: ' + e.message);
  process.exit(1);
});
