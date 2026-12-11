#!/usr/bin/env node
// teste_lento — entrega a edição em arquivo único devagar e confere que a página responde antes de terminar de chegar.
//
// Uso:
//   node tools/qa/teste_lento.js CAMINHO/edicao-completa.html
//   node tools/qa/teste_lento.js CAMINHO/edicao-completa-parte1.html      (edição dividida: uma vez por parte)
//
//   CAMINHO/edicao-completa.html   o arquivo único de uma edição: edicoes/AAAA-MM-DD/edicao-completa.html ou, numa
//                                  matéria avulsa ou edição especial, edicoes/AAAA-MM-DD-nome/edicao-completa.html;
//                                  na edição dividida pelo campo "partes" de edicao.json, cada arquivo de parte
//                                  (edicoes/AAAA-MM-DD/edicao-completa-parte1.html, …-parte2.html…)
//
// O arquivo único tem vários megabytes e, no celular, chega aos poucos. Este teste sobe um servidor local
// (127.0.0.1, porta livre escolhida pelo sistema) que entrega o arquivo em pedaços, de modo que a carga dure
// pelo menos uns oito segundos, e confere:
//   1. clicar numa matéria da capa enquanto a página ainda chega abre a matéria, e ela continua aberta ao fim;
//      a ampliação de figura funciona;
//   2. abrir direto na âncora do último kit mostra o aviso de carga e a capa enquanto o kit não chegou; depois
//      o kit aparece, o aviso some e a galeria fica completa;
//   3. âncora inexistente cai na capa, sem aviso preso;
//   4. com a área de transferência recusada pelo navegador, o botão "Copiar" copia o texto preparado pelo plano B
//      e só então diz "Copiado"; o rótulo volta a "Copiar";
//   5. o relatório de checagem do kit, quando tem listas numeradas, preserva a numeração.
//
// As matérias são lidas do próprio arquivo: o teste serve para qualquer edição, inclusive a de uma matéria só
// (matéria avulsa), em que a matéria clicada, o último kit e o kit dos testes 4 e 5 são todos o 1. Numa parte da
// edição dividida, as matérias são as da parte, com a numeração da edição (a parte 2 começa no número seguinte ao
// da última matéria da parte 1), e as posições (terceira matéria, último kit) valem dentro da parte.
// Não acessa a internet. Saída: "X/Y verificações passaram" e uma linha por verificação.
// Código de saída: 0 se tudo passou; 1 se houve falha; 2 se os argumentos são inválidos.
// Requer o Playwright com o Chromium já instalado (require('playwright')); não instala nada.
const { chromium } = require('playwright');
const http = require('http');
const fs = require('fs');
const path = require('path');

function uso(msg) {
  if (msg) console.error(msg);
  console.error('Uso: node tools/qa/teste_lento.js CAMINHO/edicao-completa.html (ou CAMINHO/edicao-completa-parteN.html)');
  process.exit(2);
}
if (process.argv.length !== 3 || process.argv[2].startsWith('--')) uso();
const arq = path.resolve(process.argv[2]);
if (!fs.existsSync(arq) || !fs.statSync(arq).isFile()) uso(`arquivo não encontrado: ${arq}`);
const dados = fs.readFileSync(arq);

// números das matérias, lidos das vistas do arquivo (1 a N; numa parte, os da parte, com a numeração da edição)
const numeros = [...new Set(Array.from(dados.toString('utf8').matchAll(/id="v-materia-(\d+)"/g), (x) => Number(x[1])))].sort((a, b) => a - b);
const Q = numeros.length;
if (Q < 1) uso('o arquivo não parece ser uma edição em arquivo único (nenhuma vista "v-materia-N")');
const N = numeros[Q - 1];                               // a última matéria (o último kit) do arquivo
const M = numeros[Math.min(3, Math.max(1, Q - 1)) - 1]; // matéria clicada durante a carga (a 1, se só houver uma)
const K = numeros[Math.min(3, Q) - 1];                  // kit usado no teste de copiar e no do relatório (o 1, se só houver um)

// pedaços a cada 60 ms: cerca de 1 MB/s nos arquivos grandes; nos menores, pedaços menores para a carga durar uns 8 s
const passo = Math.min(64 * 1024, Math.max(4 * 1024, Math.ceil(dados.length / 133)));
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
  let i = 0;
  const t = setInterval(() => { if (i >= dados.length) { clearInterval(t); res.end(); return; } res.write(dados.subarray(i, i + passo)); i += passo; }, 60);
  req.on('close', () => clearInterval(t));
});

srv.listen(0, '127.0.0.1', async () => {
  const url = `http://127.0.0.1:${srv.address().port}/`;
  const res = []; const ok = (n, c, x) => res.push({ n, ok: !!c, x });
  let b;
  try {
    b = await chromium.launch();
    const vis = (p) => p.evaluate(() => Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id).join());
    // 1. clique na capa durante a carga
    let p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
    const erros = []; p.on('pageerror', (e) => erros.push(String(e).slice(0, 150)));
    const t0 = Date.now();
    p.goto(url).catch(() => {});
    await p.waitForSelector(`#materia-${M}-item a.botao`, { timeout: 15000 });
    await p.locator(`#materia-${M}-item a.botao:not(.vazado)`).click();
    const tClique = Date.now() - t0;
    await p.waitForFunction((m) => { const v = document.getElementById('v-materia-' + m); return v && !v.hidden; }, M, { timeout: 30000 });
    const tAbre = Date.now() - t0;
    const estado = await p.evaluate(() => document.readyState);
    ok(`matéria ${M} abre com a página ainda chegando`, estado === 'loading', { tClique, tAbre, estado });
    await p.waitForFunction(() => document.readyState !== 'loading', null, { timeout: 120000 });
    ok(`continua na matéria ${M} ao fim da carga`, (await vis(p)) === `v-materia-${M}`, { total: Date.now() - t0 });
    // zoom por delegação
    await p.locator(`#v-materia-${M} figure.fig button.amplia`).first().click();
    ok('zoom abre', await p.locator('#zoom.aberto img').count() === 1);
    await p.keyboard.press('Escape');
    ok('sem erros (clique durante a carga)', erros.length === 0, erros);
    await p.context().close();
    // 2. abertura direta no último kit (a última vista do arquivo): aviso enquanto espera, depois a vista e a galeria completa
    p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
    p.goto(url + `#kit-${N}`).catch(() => {});
    await p.waitForSelector('#v-capa', { timeout: 15000 });
    await p.waitForTimeout(600);
    const meio = await p.evaluate(() => ({ aviso: !document.getElementById('carregando').hidden, vis: Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id).join(), rs: document.readyState }));
    ok(`aviso de carga e capa visível enquanto o kit ${N} não chega`, meio.aviso && meio.vis === 'v-capa' && meio.rs === 'loading', meio);
    await p.waitForFunction(() => document.readyState !== 'loading', null, { timeout: 120000 });
    await p.waitForTimeout(300);
    const fim = await p.evaluate((n) => ({
      aviso: !document.getElementById('carregando').hidden,
      vis: Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id).join(),
      sem_imagem: Array.from(document.querySelectorAll('#v-kit-' + n + ' .galeria img')).filter((i) => !i.getAttribute('src')).length,
      na_galeria: document.querySelectorAll('#v-kit-' + n + ' .galeria img').length,
      na_materia: document.querySelectorAll('#v-materia-' + n + ' figure.fig').length,
    }), N);
    ok(`kit ${N} aparece, aviso some e a galeria fica completa`, !fim.aviso && fim.vis === `v-kit-${N}` && fim.sem_imagem === 0 && fim.na_galeria === fim.na_materia, fim);
    // 3. âncora inexistente: fica na capa, sem aviso preso
    await p.goto(url + '#materia-9999'); await p.waitForTimeout(300);
    const inex = await p.evaluate(() => ({ aviso: !document.getElementById('carregando').hidden, vis: Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id).join() }));
    ok('âncora inexistente cai na capa sem aviso preso', !inex.aviso && inex.vis === 'v-capa', inex);
    // 4. copiar com a área de transferência recusada: copia o texto preparado e só então diz "Copiado"
    await p.goto(url + `#kit-${K}`); await p.waitForTimeout(300);
    await p.waitForFunction(() => document.readyState !== 'loading', null, { timeout: 120000 });
    await p.evaluate(() => { Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => Promise.reject(new Error('recusado')) }, configurable: true }); window.__copiado = null; document.addEventListener('copy', () => { const ta = document.activeElement; window.__copiado = ta && ta.value !== undefined ? ta.value : getSelection().toString(); }); });
    const seletor = `#v-kit-${K} button.copiar[data-alvo="k${K}-tags"]`;
    const bot = p.locator(seletor);
    await bot.click(); await p.waitForTimeout(200);
    const cop = await p.evaluate(([k, s]) => ({ igual: window.__copiado === document.getElementById('k' + k + '-tags').getAttribute('data-texto'), rot: document.querySelector(s).textContent, n: (window.__copiado || '').length }), [K, seletor]);
    ok('plano B copia o texto preparado', cop.igual && cop.rot === 'Copiado', cop);
    await p.waitForTimeout(1900);
    ok('rótulo do botão volta', (await bot.textContent()) === 'Copiar');
    // 5. relatório de checagem com listas numeradas
    const rel = await p.evaluate((k) => {
      const r = document.getElementById('k' + k + '-checagem');
      return r ? { existe: true, ol: r.querySelectorAll('ol').length, li: r.querySelectorAll('ol > li[value]').length } : { existe: false };
    }, K);
    if (rel.existe) ok('relatório de checagem preserva a numeração das listas', rel.ol === 0 || rel.li > 0, rel);
    else console.log(`aviso: o kit ${K} não tem relatório de checagem (verificacao.md ausente); verificação 5 não se aplica`);
  } catch (e) {
    ok('o teste chegou ao fim', false, String(e).slice(0, 300));
  }
  if (b) await b.close();
  srv.close();
  const f = res.filter((r) => !r.ok);
  console.log(`${path.basename(path.dirname(arq))}/${path.basename(arq)}: ${Q} matéria(s), ${(dados.length / 1048576).toFixed(1)} MiB em pedaços de ${Math.round(passo / 1024)} KiB`);
  console.log(`${res.length - f.length}/${res.length} verificações passaram`);
  for (const r of res) console.log(r.ok ? 'ok   ' : 'FALHOU', r.n, JSON.stringify(r.x || ''));
  process.exit(f.length ? 1 : 0);
});
