#!/usr/bin/env node
// qa_site — confere as páginas separadas do site (capas, newsletters e kits) num navegador sem interface.
//
// Uso:
//   node tools/qa/qa_site.js [RAIZ] [--edicao AAAA-MM-DD[-nome]] [--edicoes NOME] [--capturas PASTA]
//
//   RAIZ               raiz do repositório (padrão: duas pastas acima deste arquivo)
//   --edicao EDICAO    confere só essa edição (e a capa do site), pelo nome da pasta: AAAA-MM-DD (edição
//                      diária) ou AAAA-MM-DD-nome (matéria avulsa ou edição especial); sem a opção, confere todas
//   --edicoes NOME     nome da pasta das edições dentro da raiz (padrão: edicoes)
//   --capturas PASTA   se informada, grava ali uma captura do alto de cada página, em cada largura
//
// O que confere, em 1280 px e em 390 px de largura, abrindo cada arquivo direto do disco:
//   index.html da raiz, index.html de cada edição e, de cada matéria, index.html (newsletter) e kit.html.
//   A página é reprovada se tiver imagem quebrada, transbordamento horizontal, erro de script ou
//   pedido de recurso externo (as páginas têm de ser autossuficientes).
//
// Segue a mesma regra do montador (tools/build_site.py): a matéria que ainda não tem todas as entregas
// e a edição sem nenhuma matéria pronta ficam de fora, com um aviso. Matéria pronta sem página montada
// é falha: rode antes "python3 tools/build_site.py --edicao <pasta da edição>".
// A edição em arquivo único (edicao-completa.html ou, na edição dividida em partes, edicao-completa-parte1.html,
// edicao-completa-parte2.html…) não é conferida aqui: use tools/qa/teste_unico.js e tools/qa/teste_lento.js.
//
// Saída: uma linha por página e, no fim, "todas as páginas passaram" ou "N página(s) com problema".
// Código de saída: 0 se tudo passou; 1 se houve problema; 2 se os argumentos são inválidos.
// Requer o Playwright com o Chromium já instalado (require('playwright')); não instala nada.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ENTREGAS = ['materia.md', 'editorial.json', 'fonte.json', 'figuras.json', 'kit.json', 'post-blog.md'];

function uso(msg) {
  if (msg) console.error(msg);
  console.error('Uso: node tools/qa/qa_site.js [RAIZ] [--edicao AAAA-MM-DD[-nome]] [--edicoes NOME] [--capturas PASTA]');
  process.exit(2);
}

const opcoes = { edicao: '', edicoes: 'edicoes', capturas: '' };
const livres = [];
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a === '--edicao' || a === '--edicoes' || a === '--capturas') {
    if (i + 1 >= process.argv.length) uso(`falta o valor de ${a}`);
    opcoes[a.slice(2)] = process.argv[++i];
  } else if (a.startsWith('--')) uso(`opção desconhecida: ${a}`);
  else livres.push(a);
}
if (livres.length > 1) uso('informe no máximo uma raiz');
const raiz = path.resolve(livres[0] || path.join(__dirname, '..', '..'));
const base = path.join(raiz, opcoes.edicoes);
if (!fs.existsSync(base) || !fs.statSync(base).isDirectory()) uso(`pasta das edições não encontrada: ${base}`);
// pasta de edição: AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (avulsa ou especial), a mesma regra do montador
const PASTA_RE = /^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$/;
if (opcoes.edicao && !PASTA_RE.test(opcoes.edicao)) uso('--edicao deve ser AAAA-MM-DD ou AAAA-MM-DD-nome');

const ehPasta = (p) => fs.existsSync(p) && fs.statSync(p).isDirectory();
const ehArquivo = (p) => fs.existsSync(p) && fs.statSync(p).isFile();

// páginas a conferir, pela mesma regra do montador
const paginas = [];
const faltando = [];
let pastas = fs.readdirSync(base).filter((d) => PASTA_RE.test(d) && ehPasta(path.join(base, d))).sort();
if (opcoes.edicao) {
  if (!pastas.includes(opcoes.edicao)) uso(`edição ${opcoes.edicao} não encontrada em ${base}`);
  pastas = [opcoes.edicao];
}
let edicoesProntas = 0;
const pastaDe = new Map(); // página que falta → pasta da edição a montar
for (const d of pastas) {
  const pastaEd = path.join(base, d);
  const subs = fs.readdirSync(pastaEd).filter((x) => /^\d{2}-/.test(x) && ehPasta(path.join(pastaEd, x))).sort();
  const prontas = subs.filter((x) => ENTREGAS.every((a) => ehArquivo(path.join(pastaEd, x, a))));
  for (const x of subs) if (!prontas.includes(x)) console.log(`fora ${d}/${x}: ainda não tem todas as entregas (${ENTREGAS.join(', ')})`);
  if (!prontas.length) { console.log(`fora edição ${d}: nenhuma matéria pronta`); continue; }
  edicoesProntas++;
  const esperadas = [path.join(pastaEd, 'index.html')];
  for (const x of prontas) esperadas.push(path.join(pastaEd, x, 'index.html'), path.join(pastaEd, x, 'kit.html'));
  for (const f of esperadas) { (ehArquivo(f) ? paginas : faltando).push(f); pastaDe.set(f, d); }
  pastaDe.set(path.join(raiz, 'index.html'), d);
}
if (edicoesProntas) {
  const capa = path.join(raiz, 'index.html');
  (ehArquivo(capa) ? paginas : faltando).unshift(capa);
}
if (!paginas.length && !faltando.length) {
  console.log('nenhuma página a conferir (nenhuma edição com matéria pronta)');
  process.exit(1);
}
if (opcoes.capturas) fs.mkdirSync(path.resolve(opcoes.capturas), { recursive: true });

(async () => {
  let ruins = 0;
  for (const f of faltando) {
    ruins++;
    console.log(`XX  ${path.relative(raiz, f)} não foi montada (rode python3 tools/build_site.py --edicao ${pastaDe.get(f)})`);
  }
  const navegador = await chromium.launch();
  for (const largura of [1280, 390]) {
    for (const f of paginas) {
      const p = await navegador.newPage({ viewport: { width: largura, height: 900 }, deviceScaleFactor: 1 });
      const erros = [];
      const externos = [];
      p.on('console', (m) => { if (m.type() === 'error') erros.push(m.text().slice(0, 200)); });
      p.on('pageerror', (e) => erros.push(String(e).slice(0, 200)));
      p.on('request', (r) => { if (/^https?:/i.test(r.url())) externos.push(r.url().slice(0, 120)); });
      await p.goto('file://' + f, { waitUntil: 'load' });
      await p.evaluate(async () => {
        for (const i of document.images) i.loading = 'eager';
        await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
      });
      const r = await p.evaluate(() => ({
        imgs: document.images.length,
        quebradas: [...document.images].filter((i) => !(i.complete && i.naturalWidth > 0)).length,
        transborda: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        fontes: new Set([...document.fonts].filter((x) => x.status === 'loaded').map((x) => x.family)).size,
        figuras: document.querySelectorAll('figure.fig').length,
      }));
      const ok = r.quebradas === 0 && r.transborda <= 0 && erros.length === 0 && externos.length === 0;
      if (!ok) ruins++;
      const rel = path.relative(raiz, f);
      console.log(`${ok ? 'ok ' : 'XX '} ${largura}px ${rel} imgs=${r.imgs} quebradas=${r.quebradas} figuras=${r.figuras} transborda=${r.transborda} fontes=${r.fontes} externos=${externos.length} erros=${erros.length}`
        + (erros.length ? ' ' + JSON.stringify(erros.slice(0, 3)) : '') + (externos.length ? ' ' + JSON.stringify(externos.slice(0, 3)) : ''));
      if (opcoes.capturas) {
        const nome = rel.replace(/[\\/]/g, '__').replace(/\.html$/, '') + `-${largura}.png`;
        await p.screenshot({ path: path.join(path.resolve(opcoes.capturas), nome) });
      }
      await p.close();
    }
  }
  await navegador.close();
  console.log(`${paginas.length} página(s) em 2 larguras` + (opcoes.capturas ? `; capturas em ${path.resolve(opcoes.capturas)}` : ''));
  console.log(ruins ? `${ruins} página(s) com problema` : 'todas as páginas passaram');
  process.exit(ruins ? 1 : 0);
})().catch((e) => { console.error('ERRO do teste:', e); process.exit(1); });
