#!/usr/bin/env node
// confere_site_publico — confere a seção pública da newsletter (a exportação de tools/exporta_site.py) num
// navegador sem interface, servida como o plugin do WordPress a serve: /newsletter-astrobiologia/<caminho>.
//
// Uso:
//   node tools/qa/confere_site_publico.js PASTA [--porta 8782] [--todas] [--capturas DIR]
//   node tools/qa/confere_site_publico.js --url-base URL [PASTA] [--todas] [--capturas DIR]
//   node tools/qa/confere_site_publico.js PASTA --servir [--porta 8782]
//
//   PASTA            a pasta da exportação (a --saida do tools/exporta_site.py). Sem --url-base, o teste sobe
//                    um servidor local em 127.0.0.1:PORTA que a serve sob /newsletter-astrobiologia/, com as
//                    regras do plugin: "" e caminhos terminados em "/" entregam o index.html da pasta, pasta
//                    sem barra final recebe 301 para a versão com barra, caminho fora da regra ou inexistente
//                    dá 404 (manifesto.json, por exemplo); as páginas saem com a mesma Content-Security-Policy
//                    sandbox do plugin e as fontes com Access-Control-Allow-Origin: *. Com --url-base e PASTA, o teste ainda compara o
//                    sha256 de cada página e recurso baixado com o manifesto.json da exportação.
//   --url-base URL   testa outro servidor (o WordPress de teste, por exemplo): o endereço da seção, com barra
//                    final, como http://127.0.0.1:8780/newsletter-astrobiologia/
//   --porta N        porta do servidor local (padrão: 8782)
//   --todas          confere todas as capas e matérias citadas pelas capas (padrão: a capa do site, as capas
//                    de 3 edições — a mais antiga, uma do meio e a mais recente — e 5 matérias de 5 edições
//                    diferentes, escolhidas a partir dos links das capas)
//   --capturas DIR   grava ali uma captura do alto de cada página, em cada largura
//   --servir         só sobe o servidor local e espera (Ctrl+C para sair); não confere nada
//
// O que confere, em 390 px e em 1280 px de largura, em cada página escolhida:
//   status 200 sem redirecionamento; Content-Security-Policy sandbox (sem allow-same-origin); nenhuma imagem quebrada (naturalWidth > 0 depois de carregar todas);
//   todas as fontes da página carregadas (cada FontFace com status "loaded"); nenhum erro no console nem
//   erro de script; nenhuma resposta com erro e nenhum pedido para fora do servidor testado (os pedidos
//   externos são bloqueados e contam como falha); nada transbordando na horizontal; a faixa com o link para
//   https://spacetoday.com.br/ visível; nenhum link ou botão para o kit de divulgação (link da própria seção
//   terminado em kit.html ou data-leitor="kit-N"; link externo como .../press-kit.html pode); link canônico igual a
//   <base canônica><caminho da página>; og:image que existe no servidor; todos os links internos da página
//   (dentro da seção) no formato de pasta (sem "index.html") e respondendo 200 sem redirecionamento.
//   Em cada matéria, aberta com #embed (o modo do leitor da capa), a faixa tem de sumir.
//   Antes das páginas, confere as regras do servidor: seção e pasta sem barra final -> 301 para a versão com
//   barra; caminho inexistente -> 404; manifesto.json -> 404; HEAD na capa -> 200 em text/html.
//   Nunca segue o link da faixa nem qualquer link externo.
//
// Saída: uma linha por página e largura e, no fim, "tudo certo" ou "N problema(s)".
// Código de saída: 0 só se tudo passou; 1 se houve problema; 2 se os argumentos são inválidos.
// Requer o Playwright com o Chromium já instalado (require('playwright')); não instala nada.
const { chromium } = require('playwright');
const crypto = require('crypto');
const fs = require('fs');
const http = require('http');
const path = require('path');

const PREFIXO = '/newsletter-astrobiologia/';
const FAIXA_URL = 'https://spacetoday.com.br/';
const LARGURAS = [390, 1280];
const TIPOS = {
  html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', png: 'image/png', jpg: 'image/jpeg',
  jpeg: 'image/jpeg', webp: 'image/webp', gif: 'image/gif', woff2: 'font/woff2',
};
const SEGMENTO = /^[a-z0-9][a-z0-9._-]*$/;
// a mesma Content-Security-Policy que o plugin manda nas páginas .html
const CSP_PAGINAS = 'sandbox allow-scripts allow-popups allow-popups-to-escape-sandbox allow-top-navigation-by-user-activation';
// href/src relativo cujo último segmento é kit.html (o kit de divulgação não vai para a seção)
const KIT_RELATIVO = /\b(?:href|src)\s*=\s*(["'])(?![a-zA-Z][a-zA-Z0-9+.-]*:|\/)(?:[^"'?#]*\/)?kit\.html(?:[?#][^"']*)?\1/i;
const EDICAO_RE = /^edicoes\/(\d{4}-\d{2}-\d{2}(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?)\/$/;
const MATERIA_RE = /^edicoes\/(\d{4}-\d{2}-\d{2}(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?)\/([a-z0-9][a-z0-9._-]*)\/$/;

function uso(msg) {
  if (msg) console.error(msg);
  console.error('Uso: node tools/qa/confere_site_publico.js PASTA [--porta 8782] [--todas] [--capturas DIR]\n'
    + '     node tools/qa/confere_site_publico.js --url-base URL [PASTA] [--todas] [--capturas DIR]\n'
    + '     node tools/qa/confere_site_publico.js PASTA --servir [--porta 8782]');
  process.exit(2);
}

const opcoes = { 'url-base': '', porta: '8782', capturas: '', todas: false, servir: false };
const livres = [];
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a === '--url-base' || a === '--porta' || a === '--capturas') {
    if (i + 1 >= process.argv.length) uso(`falta o valor de ${a}`);
    opcoes[a.slice(2)] = process.argv[++i];
  } else if (a === '--todas' || a === '--servir') opcoes[a.slice(2)] = true;
  else if (a.startsWith('--')) uso(`opção desconhecida: ${a}`);
  else livres.push(a);
}
if (livres.length > 1) uso('informe no máximo uma pasta');
const pasta = livres[0] ? path.resolve(livres[0]) : '';
if (pasta && !(fs.existsSync(pasta) && fs.statSync(pasta).isDirectory())) uso(`pasta não encontrada: ${pasta}`);
if (!pasta && !opcoes['url-base']) uso('informe a pasta da exportação ou --url-base');
if (opcoes.servir && (opcoes['url-base'] || !pasta)) uso('--servir precisa da pasta e não se combina com --url-base');
const porta = Number(opcoes.porta);
if (!Number.isInteger(porta) || porta < 1 || porta > 65535) uso(`porta inválida: ${opcoes.porta}`);
let urlBase = opcoes['url-base'];
if (urlBase) {
  let u;
  try { u = new URL(urlBase); } catch (_) { uso(`--url-base inválida: ${urlBase}`); }
  if (!/^https?:$/.test(u.protocol) || u.search || u.hash) uso(`--url-base tem de ser http(s), sem ? nem #: ${urlBase}`);
  if (!urlBase.endsWith('/')) urlBase += '/';
} else urlBase = `http://127.0.0.1:${porta}${PREFIXO}`;
const origem = new URL(urlBase).origin;

let manifesto = null;
if (pasta && fs.existsSync(path.join(pasta, 'manifesto.json'))) {
  manifesto = JSON.parse(fs.readFileSync(path.join(pasta, 'manifesto.json'), 'utf8')).arquivos;
}

// ---------------------------------------------------------------- servidor local (imita o plugin)
function servidor(dir) {
  return http.createServer((req, res) => {
    const nao = (codigo) => { res.writeHead(codigo, { 'Content-Type': 'text/plain; charset=utf-8' }); res.end(req.method === 'HEAD' ? undefined : `${codigo}\n`); };
    if (req.method !== 'GET' && req.method !== 'HEAD') { res.setHeader('Allow', 'GET, HEAD'); return nao(405); }
    const u = new URL(req.url, 'http://servidor');
    let p;
    try { p = decodeURIComponent(u.pathname); } catch (_) { return nao(404); }
    const redir = (destino) => { res.writeHead(301, { Location: destino + u.search }); res.end(); };
    if (p === PREFIXO.slice(0, -1)) return redir(PREFIXO);
    if (!p.startsWith(PREFIXO)) return nao(404);
    const rel = p.slice(PREFIXO.length);
    const ehPasta = rel === '' || rel.endsWith('/');
    const segs = rel === '' ? [] : (ehPasta ? rel.slice(0, -1) : rel).split('/');
    if (segs.some((s) => !SEGMENTO.test(s)) || segs.length > 6) return nao(404);
    let arq;
    if (ehPasta) arq = path.join(dir, ...segs, 'index.html');
    else {
      const alvo = path.join(dir, ...segs);
      if (fs.existsSync(alvo) && fs.statSync(alvo).isDirectory()) {
        return fs.existsSync(path.join(alvo, 'index.html')) ? redir(PREFIXO + rel + '/') : nao(404);
      }
      arq = alvo;
    }
    const ext = path.extname(arq).slice(1);
    if (!TIPOS[ext] || !fs.existsSync(arq) || !fs.statSync(arq).isFile()) return nao(404);
    const dados = fs.readFileSync(arq);
    const extra = ext === 'html' ? { 'Content-Security-Policy': CSP_PAGINAS } : (ext === 'woff2' ? { 'Access-Control-Allow-Origin': '*' } : {});
    res.writeHead(200, { 'Content-Type': TIPOS[ext], 'Content-Length': dados.length, 'X-Content-Type-Options': 'nosniff', ...extra });
    res.end(req.method === 'HEAD' ? undefined : dados);
  });
}

// ---------------------------------------------------------------- utilidades
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const semAncora = (u) => u.split('#')[0];
const relDe = (u) => semAncora(u).split('?')[0].slice(urlBase.length);
const arquivoDe = (rel) => (rel === '' || rel.endsWith('/') ? rel + 'index.html' : rel);

async function baixar(url, metodo = 'GET') {
  const r = await fetch(url, { method: metodo, redirect: 'manual' });
  const corpo = metodo === 'HEAD' ? Buffer.alloc(0) : Buffer.from(await r.arrayBuffer());
  return { status: r.status, local: r.headers.get('location') || '', tipo: r.headers.get('content-type') || '', corpo };
}

function linksInternos(htmlTexto, urlPagina) {
  const out = [];
  for (const m of htmlTexto.matchAll(/\bhref\s*=\s*"([^"]*)"/g)) {
    let u;
    try { u = new URL(m[1].replace(/&amp;/g, '&'), urlPagina).href; } catch (_) { continue; }
    if (u.startsWith(urlBase)) out.push(semAncora(u));
  }
  return [...new Set(out)];
}

const verificados = new Map(); // url -> status (cache dos links internos)
async function statusDe(url) {
  if (!verificados.has(url)) verificados.set(url, baixar(url).then((r) => r.status, (e) => `erro ${e.message}`));
  return verificados.get(url);
}

// ---------------------------------------------------------------- escolha das páginas
async function escolherPaginas(problemas) {
  const capa = await baixar(urlBase);
  if (capa.status !== 200) { problemas.push(`capa da seção: status ${capa.status}`); return []; }
  const links = linksInternos(capa.corpo.toString('utf8'), urlBase).map(relDe);
  const edicoes = new Set();
  for (const r of links) {
    const me = r.match(EDICAO_RE) || r.match(MATERIA_RE);
    if (me) edicoes.add(me[1]);
  }
  const lista = [...edicoes].sort();
  if (!lista.length) { problemas.push('a capa da seção não cita nenhuma edição'); return ['']; }
  const espalhar = (n, k) => [...new Set(Array.from({ length: Math.min(k, n) }, (_, i) => Math.round((i * (n - 1)) / Math.max(1, Math.min(k, n) - 1))))];
  const idxCapas = opcoes.todas ? lista.map((_, i) => i) : espalhar(lista.length, 3);
  const idxMat = opcoes.todas ? lista.map((_, i) => i) : espalhar(lista.length, 5);
  const paginas = [''];
  for (const i of idxCapas) paginas.push(`edicoes/${lista[i]}/`);
  let k = 0;
  for (const i of idxMat) {
    const r = await baixar(`${urlBase}edicoes/${lista[i]}/`);
    if (r.status !== 200) { problemas.push(`capa da edição ${lista[i]}: status ${r.status}`); continue; }
    const mats = [...new Set(linksInternos(r.corpo.toString('utf8'), `${urlBase}edicoes/${lista[i]}/`).map(relDe)
      .filter((x) => { const m = x.match(MATERIA_RE); return m && m[1] === lista[i]; }))].sort();
    if (!mats.length) { problemas.push(`a capa da edição ${lista[i]} não cita nenhuma matéria`); continue; }
    if (opcoes.todas) paginas.push(...mats);
    else paginas.push(mats[(2 * k) % mats.length]);
    k++;
  }
  return [...new Set(paginas)];
}

// ---------------------------------------------------------------- regras do servidor
async function conferirServidor(problemas, umaEdicao) {
  // [endereço, status esperado, destino esperado do 301]
  const testes = [
    [urlBase.slice(0, -1), 301, urlBase],
    [umaEdicao ? `${urlBase}${umaEdicao.slice(0, -1)}` : '', 301, umaEdicao ? `${urlBase}${umaEdicao}` : ''],
    [`${urlBase}nao-existe/`, 404, ''],
    [`${urlBase}edicoes/nao-existe.html`, 404, ''],
    [`${urlBase}manifesto.json`, 404, ''],
  ];
  for (const [url, esperado, destino] of testes) {
    if (!url) continue;
    const r = await baixar(url);
    let ok = r.status === esperado;
    if (ok && destino) ok = new URL(r.local, url).href === destino;
    console.log(`${ok ? 'ok ' : 'XX '} servidor ${url.slice(origem.length)} -> ${r.status}${r.local ? ' ' + r.local : ''}`);
    if (!ok) problemas.push(`servidor: ${url} deu ${r.status}${r.local ? ' -> ' + r.local : ''} (esperado ${esperado}${destino ? ' -> ' + destino : ''})`);
  }
  const h = await baixar(urlBase, 'HEAD');
  const ok = h.status === 200 && /^text\/html/.test(h.tipo);
  console.log(`${ok ? 'ok ' : 'XX '} servidor HEAD ${urlBase.slice(origem.length)} -> ${h.status} ${h.tipo}`);
  if (!ok) problemas.push(`servidor: HEAD na capa deu ${h.status} ${h.tipo}`);
}

// ---------------------------------------------------------------- conferência de uma página
async function conferirPagina(contexto, rel, largura, baseCanonica, problemas) {
  const url = urlBase + rel;
  const p = await contexto.newPage();
  await p.setViewportSize({ width: largura, height: 900 });
  const erros = [];
  const externos = [];
  const hashes = [];
  p.on('console', (m) => { if (m.type() === 'error') erros.push(m.text().slice(0, 200)); });
  p.on('pageerror', (e) => erros.push(String(e).slice(0, 200)));
  p.on('requestfailed', (r) => { if (r.url().startsWith(origem)) erros.push(`falhou ${r.url().slice(origem.length)}: ${r.failure() && r.failure().errorText}`); });
  p.on('response', (r) => {
    const u = r.url();
    if (!u.startsWith(origem) || /\/favicon\.ico$/.test(u)) return;
    if (r.status() >= 400) erros.push(`${r.status()} ${u.slice(origem.length)}`);
    if (manifesto && r.status() === 200 && u.startsWith(urlBase)) {
      hashes.push(r.body().then((b) => {
        const cam = arquivoDe(relDe(u));
        const m = manifesto[cam];
        if (!m) return `${cam} não está no manifesto`;
        if (m.sha256 !== sha256(b)) return `${cam}: sha256 diferente do local`;
        return '';
      }, () => ''));
    }
  });
  await p.route('**/*', (route) => {
    const u = route.request().url();
    if (u.startsWith(origem + '/')) return route.continue();
    externos.push(u.slice(0, 120));
    return route.abort();
  });
  const resp = await p.goto(url, { waitUntil: 'load', timeout: 90000 });
  const status = resp ? resp.status() : 0;
  const redirecionou = resp ? resp.url() !== url : false;
  const texto = resp ? await resp.text() : '';
  const csp = resp ? (resp.headers()['content-security-policy'] || '') : '';
  await p.evaluate(async () => {
    for (const i of document.images) i.loading = 'eager';
    await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
    await Promise.all([...document.fonts].map((f) => f.load().catch(() => null)));
    await document.fonts.ready;
  });
  const r = await p.evaluate((faixaUrl) => {
    const faixa = document.getElementById('faixa-spacetoday');
    const a = faixa && faixa.querySelector(`a[href="${faixaUrl}"]`);
    const caixa = a && a.getBoundingClientRect();
    const og = document.querySelector('meta[property="og:image"]');
    const can = document.querySelector('link[rel="canonical"]');
    return {
      imgs: document.images.length,
      quebradas: [...document.images].filter((i) => !(i.complete && i.naturalWidth > 0)).map((i) => i.getAttribute('src')).slice(0, 3),
      fontes: [...document.fonts].length,
      fontesOk: [...document.fonts].filter((f) => f.status === 'loaded').length,
      fontesRuins: [...document.fonts].filter((f) => f.status !== 'loaded').map((f) => `${f.family} ${f.style} ${f.weight}: ${f.status}`),
      transborda: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      faixa: !!(a && caixa.width > 0 && caixa.height > 0 && getComputedStyle(faixa).display !== 'none' && /spacetoday\.com\.br/.test(a.textContent)),
      kits: [...document.querySelectorAll('a[href]')].filter((x) => x.href.startsWith(location.origin + '/') && /\/kit\.html(?:[?#]|$)/.test(x.href)).length
        + document.querySelectorAll('a[data-leitor^="kit-"]').length,
      canonica: can ? can.getAttribute('href') : '',
      ogImagem: og ? og.getAttribute('content') : '',
      links: [...document.querySelectorAll('a[href]')].map((x) => x.href),
    };
  }, FAIXA_URL);
  const falhas = [];
  if (status !== 200 || redirecionou) falhas.push(`status ${status}${redirecionou ? ' com redirecionamento para ' + resp.url() : ''}`);
  if (!/^sandbox\b/.test(csp) || /allow-same-origin/.test(csp)) falhas.push(`Content-Security-Policy sem sandbox (ou com allow-same-origin): ${csp || '(nenhuma)'}`);
  if (r.quebradas.length) falhas.push(`imagens quebradas: ${r.quebradas.join(', ')}`);
  if (!r.fontes || r.fontesOk !== r.fontes) falhas.push(`fontes: ${r.fontesOk}/${r.fontes} ${r.fontesRuins.slice(0, 3).join('; ')}`);
  if (r.transborda > 0) falhas.push(`transborda ${r.transborda}px`);
  if (!r.faixa) falhas.push('falta a faixa visível com o link para spacetoday.com.br');
  if (r.kits || KIT_RELATIVO.test(texto)) falhas.push('link para o kit de divulgação');
  if (r.canonica !== baseCanonica + rel) falhas.push(`canônico ${r.canonica || '(nenhum)'} (esperado ${baseCanonica + rel})`);
  if (r.ogImagem) {
    if (!r.ogImagem.startsWith(baseCanonica)) falhas.push(`og:image fora da seção: ${r.ogImagem}`);
    else {
      const st = await statusDe(urlBase + r.ogImagem.slice(baseCanonica.length));
      if (st !== 200) falhas.push(`og:image ${r.ogImagem.slice(baseCanonica.length)}: status ${st}`);
    }
  }
  const internos = [...new Set(r.links.filter((u) => u.startsWith(urlBase)).map(semAncora))];
  for (const u of internos) {
    if (/\/index\.html$/.test(u)) falhas.push(`link fora do formato de pasta: ${u.slice(urlBase.length)}`);
    const st = await statusDe(u);
    if (st !== 200) falhas.push(`link interno ${u.slice(urlBase.length) || '(capa)'}: status ${st}`);
  }
  for (const h of await Promise.all(hashes)) if (h) falhas.push(h);
  if (erros.length) falhas.push(`erros: ${JSON.stringify(erros.slice(0, 3))}`);
  if (externos.length) falhas.push(`pedidos externos bloqueados: ${JSON.stringify(externos.slice(0, 3))}`);
  const nome = rel || '(capa da seção)';
  console.log(`${falhas.length ? 'XX ' : 'ok '} ${String(largura).padStart(4)}px ${nome} status=${status} imgs=${r.imgs} quebradas=${r.quebradas.length} `
    + `fontes=${r.fontesOk}/${r.fontes} links=${internos.length} faixa=${r.faixa ? 'sim' : 'não'} kit=${r.kits} erros=${erros.length} externos=${externos.length}`
    + (falhas.length ? '\n      ' + falhas.join('\n      ') : ''));
  for (const f of falhas) problemas.push(`${nome} ${largura}px: ${f}`);
  if (opcoes.capturas) {
    await p.evaluate(() => window.scrollTo(0, 0));
    const arq = (rel.replace(/\/$/, '').replace(/[\\/]/g, '__') || 'capa') + `-${largura}.png`;
    await p.screenshot({ path: path.join(path.resolve(opcoes.capturas), arq) });
  }
  await p.close();
}

async function conferirEmbutido(contexto, rel, problemas) {
  const p = await contexto.newPage();
  await p.setViewportSize({ width: 1280, height: 900 });
  await p.route('**/*', (route) => (route.request().url().startsWith(origem + '/') ? route.continue() : route.abort()));
  await p.goto(urlBase + rel + '#embed', { waitUntil: 'load', timeout: 90000 });
  const r = await p.evaluate(() => {
    const f = document.getElementById('faixa-spacetoday');
    return { embed: document.documentElement.classList.contains('embed'), display: f ? getComputedStyle(f).display : '(sem faixa)' };
  });
  const ok = r.embed && r.display === 'none';
  console.log(`${ok ? 'ok ' : 'XX '}  #embed ${rel} classe embed=${r.embed ? 'sim' : 'não'} faixa display=${r.display}`);
  if (!ok) problemas.push(`${rel}#embed: a faixa não some no modo embutido (embed=${r.embed}, display=${r.display})`);
  await p.close();
}

// ---------------------------------------------------------------- principal
(async () => {
  let srv = null;
  if (!opcoes['url-base']) {
    srv = servidor(pasta);
    await new Promise((ok, falha) => { srv.once('error', falha); srv.listen(porta, '127.0.0.1', ok); })
      .catch((e) => { console.error(`não consegui abrir a porta ${porta}: ${e.message}`); process.exit(1); });
    console.log(`servidor local: ${urlBase} -> ${pasta}`);
    if (opcoes.servir) {
      console.log('servindo; Ctrl+C para sair');
      const sair = () => srv.close(() => process.exit(0));
      process.on('SIGINT', sair);
      process.on('SIGTERM', sair);
      return;
    }
  }
  const problemas = [];
  const paginas = await escolherPaginas(problemas);
  const capaTxt = (await baixar(urlBase)).corpo.toString('utf8');
  const mc = capaTxt.match(/<link rel="canonical" href="([^"]+)">/);
  const baseCanonica = mc ? mc[1] : urlBase;
  if (!mc) problemas.push('a capa da seção não tem link canônico');
  console.log(`seção: ${urlBase} (canônica ${baseCanonica}); ${paginas.length} página(s): ${paginas.map((x) => x || '(capa)').join(', ')}`);
  await conferirServidor(problemas, paginas.find((x) => EDICAO_RE.test(x)));
  if (opcoes.capturas) fs.mkdirSync(path.resolve(opcoes.capturas), { recursive: true });
  const navegador = await chromium.launch();
  const contexto = await navegador.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  for (const largura of LARGURAS) {
    for (const rel of paginas) await conferirPagina(contexto, rel, largura, baseCanonica, problemas);
  }
  for (const rel of paginas.filter((x) => MATERIA_RE.test(x))) await conferirEmbutido(contexto, rel, problemas);
  await navegador.close();
  if (srv) srv.close();
  const links = [...verificados.keys()].length;
  console.log(`${paginas.length} página(s) em ${LARGURAS.length} larguras; ${links} endereço(s) internos conferidos`
    + (manifesto ? '; sha256 comparado com o manifesto local' : '')
    + (opcoes.capturas ? `; capturas em ${path.resolve(opcoes.capturas)}` : ''));
  console.log(problemas.length ? `${problemas.length} problema(s)` : 'tudo certo');
  process.exit(problemas.length ? 1 : 0);
})().catch((e) => { console.error('ERRO do teste:', e); process.exit(1); });
