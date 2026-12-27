// node captura.js <pasta de saída> [larguras] [temas] [visões] [período]
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const D = require('./dados-falsos'), sim = require('./simulador-claude');
const [, , out, ls = '1440,720,390', ts = 'light,dark', vs = 'visao,conteudo,origens,dinheiro,coleta', per = '7d'] = process.argv;
(async () => { fs.mkdirSync(out, { recursive: true }); const b = await chromium.launch(), cache = {};
  for (const l of ls.split(',')) for (const t of ts.split(',')) { const p = await b.newPage({ viewport: { width: +l, height: l > 1000 ? 900 : 844 }, colorScheme: t === 'dark' ? 'dark' : 'light' });
    p.on('pageerror', e => console.log('ERRO', e.message)); p.on('console', m => m.type() === 'error' && console.log('CONSOLE', m.text()));
    await p.route(/^https?:/, r => { const u = r.request().url(); cache[u] = cache[u] || execFileSync('curl', ['-s', '-A', 'Mozilla/5.0 Chrome/130.0', u]); r.fulfill({ body: cache[u], contentType: u.includes('css2') ? 'text/css' : 'font/woff2', headers: { 'access-control-allow-origin': '*' } }); });
    await p.addInitScript(`(${sim})(${JSON.stringify({ docs: D.todos() })});try{localStorage.setItem('st-periodo','${per}')}catch(e){}`);
    for (const v of vs.split(',')) { await p.goto('about:blank'); await p.goto('file://' + path.resolve(__dirname, '../index.html') + '#' + v); await p.waitForTimeout(700);
      const s = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (s > 0) console.log('LARGURA', l, v, s);
      await p.screenshot({ path: `${out}/${v}-${l}-${t}.png`, fullPage: true }); } await p.close(); }
  await b.close(); })();
