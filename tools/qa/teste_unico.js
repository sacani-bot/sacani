#!/usr/bin/env node
// teste_unico — teste de comportamento da edição em arquivo único (edicao-completa.html).
//
// Uso:
//   node tools/qa/teste_unico.js CAMINHO/edicao-completa.html [PASTA_DE_CAPTURAS]
//
//   CAMINHO/edicao-completa.html   o arquivo único de uma edição (por exemplo edicoes/AAAA-MM-DD/edicao-completa.html
//                                  ou, numa matéria avulsa ou edição especial, edicoes/AAAA-MM-DD-nome/edicao-completa.html)
//   PASTA_DE_CAPTURAS              opcional; onde gravar seis capturas de tela (capa, matéria e kit em 1280 e 390 px).
//                                  Sem ela, as capturas vão para uma pasta temporária do sistema, informada no fim.
//
// Abre o arquivo direto do disco (sem servidor) em três telas (1280×800, 390×844 e 320×640) e confere,
// para cada matéria: abertura pelo botão da capa, início no topo, ausência de transbordamento horizontal,
// figuras que carregam, título da aba, ida ao kit, galeria do kit completa, volta à newsletter e volta à capa
// no item de origem. Em duas matérias confere também a ampliação de figura, a tecla Esc e a barra de progresso;
// em dois kits, a ampliação pela galeria, o tamanho real e o botão de copiar. Por fim, a navegação por âncora
// (#materia-N, #kit-N, âncora desconhecida), "Próxima matéria", o botão voltar do navegador e a barra fixa.
//
// O número de matérias é lido da própria capa: o teste serve para qualquer edição, inclusive a de uma matéria só
// (matéria avulsa). Nela, a ampliação, a galeria e o copiar são conferidos na matéria 1 e no kit 1; não há
// "Próxima matéria", e o botão voltar do navegador é conferido na volta do kit à matéria. Se o arquivo estiver
// na pasta da edição, o teste confere também que a capa lista todas as matérias prontas dessa pasta.
//
// Caso esperado, que não conta como falha: ao voltar de uma das últimas matérias (ou da única), a capa não tem
// como rolar até pôr o item no topo da tela porque a página acaba antes. O teste aceita o item visível com a
// página rolada até o fim e lista esses casos como "esperado".
//
// Saída: "X/Y verificações passaram", os casos esperados e, se houver, uma linha "FALHOU" por verificação.
// Código de saída: 0 se tudo passou; 1 se houve falha; 2 se os argumentos são inválidos.
// Requer o Playwright com o Chromium já instalado (require('playwright')); não instala nada.
const { chromium } = require('playwright');
const fs = require('fs');
const os = require('os');
const path = require('path');

const ENTREGAS = ['materia.md', 'editorial.json', 'fonte.json', 'figuras.json', 'kit.json', 'post-blog.md'];

function uso(msg) {
  if (msg) console.error(msg);
  console.error('Uso: node tools/qa/teste_unico.js CAMINHO/edicao-completa.html [PASTA_DE_CAPTURAS]');
  process.exit(2);
}
if (process.argv.length < 3 || process.argv.length > 4 || process.argv[2].startsWith('--')) uso();
const arquivo = path.resolve(process.argv[2]);
if (!fs.existsSync(arquivo) || !fs.statSync(arquivo).isFile()) uso(`arquivo não encontrado: ${arquivo}`);
const capturas = process.argv[3] ? path.resolve(process.argv[3]) : fs.mkdtempSync(path.join(os.tmpdir(), 'space-today-unico-'));
fs.mkdirSync(capturas, { recursive: true });
const alvo = 'file://' + arquivo;

// matérias prontas na pasta do arquivo (mesma regra do montador); null se o arquivo está fora de uma edição
function prontasNaPasta() {
  const pasta = path.dirname(arquivo);
  const subs = fs.readdirSync(pasta).filter((x) => /^\d{2}-/.test(x) && fs.statSync(path.join(pasta, x)).isDirectory());
  if (!subs.length) return null;
  return subs.filter((x) => ENTREGAS.every((a) => fs.existsSync(path.join(pasta, x, a)))).length;
}

// o título da aba guarda "CO₂" e o h1 mostra "CO<sub>2</sub>" (innerText "CO2"): compara com os índices em dígitos comuns,
// como o montador os converte (SUB e SUP de tools/build_site.py)
const INDICES = { '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₊': '+', '₋': '−',
  'ₐ': 'a', 'ₑ': 'e', 'ₒ': 'o', 'ₓ': 'x', 'ₕ': 'h', 'ₖ': 'k', 'ₗ': 'l', 'ₘ': 'm', 'ₙ': 'n', 'ₚ': 'p', 'ₛ': 's', 'ₜ': 't', 'ᵢ': 'i', 'ⱼ': 'j',
  '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁺': '+', '⁻': '−', 'ⁿ': 'n', 'ⁱ': 'i' };
const textoTitulo = (s) => Array.from(s, (c) => INDICES[c] || c).join('').replace(/\s+/g, ' ');

const res = [];
const esperados = [];
const ok = (nome, cond, extra) => { res.push({ nome, ok: !!cond, extra }); };

(async () => {
  const b = await chromium.launch();
  let total = 0;
  for (const [w, h] of [[1280, 800], [390, 844], [320, 640]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const erros = [];
    p.on('pageerror', (e) => erros.push(String(e).slice(0, 200)));
    p.on('console', (m) => m.type() === 'error' && erros.push(m.text().slice(0, 200)));
    await p.goto(alvo);
    const T = `[${w}] `;
    const visiveis = () => p.evaluate(() => Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id));
    const transborda = () => p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    ok(T + 'abre na capa', (await visiveis()).join() === 'v-capa');
    ok(T + 'capa sem transbordar', (await transborda()) <= 0, await transborda());
    const N = await p.locator('#v-capa .sumario li').count();
    total = N;
    const contagem = await p.evaluate(() => ({ materias: document.querySelectorAll('[id^="v-materia-"]').length, kits: document.querySelectorAll('[id^="v-kit-"]').length }));
    ok(T + `capa com ${N} itens, uma vista de matéria e uma de kit para cada`, N >= 1 && contagem.materias === N && contagem.kits === N, { itens: N, ...contagem });
    const naPasta = prontasNaPasta();
    if (naPasta !== null) ok(T + 'capa lista todas as matérias prontas da pasta da edição', naPasta === N, { na_pasta: naPasta, na_capa: N });
    if (N < 1) { await ctx.close(); continue; }

    // matérias em que se testam a ampliação e a galeria: as mesmas de uma edição de oito (1 e 5; 2 e 7), em proporção;
    // numa edição de uma matéria só (matéria avulsa), os dois conjuntos se reduzem à matéria 1
    const comZoom = new Set([1, Math.min(N, Math.ceil(N / 2) + 1)]);
    const comGaleria = new Set([Math.min(2, N), Math.max(1, N - 1)]);

    for (let n = 1; n <= N; n++) {
      // abre a matéria pelo botão da capa
      await p.locator(`#materia-${n}-item a.botao:not(.vazado)`).click();
      await p.waitForTimeout(120);
      ok(T + `matéria ${n} abre`, (await visiveis()).join() === `v-materia-${n}`);
      ok(T + `matéria ${n} começa no topo`, (await p.evaluate(() => scrollY)) === 0);
      ok(T + `matéria ${n} sem transbordar`, (await transborda()) <= 0, await transborda());
      const st = await p.evaluate(async (n) => {
        const v = document.getElementById('v-materia-' + n);
        const ims = Array.from(v.querySelectorAll('figure.fig img'));
        let ruins = 0;
        for (const im of ims) { im.loading = 'eager'; try { await im.decode(); } catch (e) { ruins++; } if (!im.naturalWidth) ruins++; }
        return { figs: ims.length, ruins, paras: v.querySelectorAll('.corpo > p').length, titulo: document.title, h1: v.querySelector('h1').innerText, hash: location.hash };
      }, n);
      ok(T + `matéria ${n} figuras carregam`, st.figs > 0 && st.ruins === 0, st);
      ok(T + `matéria ${n} título da aba`, textoTitulo(st.titulo) === textoTitulo(st.h1) && st.hash === '#materia-' + n, st.titulo);
      if (comZoom.has(n)) {
        // ampliação pela figura
        await p.locator(`#v-materia-${n} figure.fig button.amplia`).first().click();
        ok(T + `matéria ${n} zoom abre`, await p.locator('#zoom.aberto img').count() === 1);
        await p.keyboard.press('Escape');
        ok(T + `matéria ${n} Esc fecha só o zoom`, (await p.locator('#zoom.aberto').count()) === 0 && (await visiveis()).join() === `v-materia-${n}`);
        // barra de progresso
        await p.evaluate(() => scrollTo(0, document.documentElement.scrollHeight));
        await p.waitForTimeout(150);
        ok(T + `matéria ${n} progresso anda`, (await p.evaluate(() => parseFloat(document.getElementById('progresso').style.width))) > 90);
      }
      // vai ao kit pelo botão do pé da matéria
      await p.locator(`#v-materia-${n} .fonte .acoes a.botao`).first().click();
      await p.waitForTimeout(120);
      ok(T + `kit ${n} abre`, (await visiveis()).join() === `v-kit-${n}`);
      ok(T + `kit ${n} sem transbordar`, (await transborda()) <= 0, await transborda());
      ok(T + `kit ${n} progresso zerado`, (await p.evaluate(() => parseFloat(document.getElementById('progresso').style.width))) === 0);
      const gal = await p.evaluate(async (n) => {
        const ims = Array.from(document.querySelectorAll('#v-kit-' + n + ' .galeria img'));
        let ruins = 0;
        for (const im of ims) { try { await im.decode(); } catch (e) { ruins++; } if (!im.naturalWidth) ruins++; }
        return { n: ims.length, ruins, figs: document.querySelectorAll('#v-materia-' + n + ' figure.fig').length };
      }, n);
      ok(T + `kit ${n} galeria completa`, gal.n === gal.figs && gal.ruins === 0, gal);
      if (comGaleria.has(n)) {
        if (gal.n > 0) {
          const idx = Math.min(1, gal.n - 1); // a segunda figura; a primeira, se só houver uma
          await p.locator(`#v-kit-${n} .galeria button`).nth(idx).click();
          const z = await p.evaluate(() => ({ aberto: document.getElementById('zoom').classList.contains('aberto'), rot: document.getElementById('zoom-rotulo').textContent }));
          ok(T + `kit ${n} galeria amplia`, z.aberto && z.rot === `Figura ${idx + 1}`, z);
          await p.locator('#zoom-real').click();
          ok(T + `kit ${n} tamanho real`, await p.evaluate(() => document.getElementById('zoom').classList.contains('real')));
          await p.locator('#zoom-fechar').click();
        }
        // copiar
        await p.locator(`#v-kit-${n} button.copiar`).first().click();
        await p.waitForTimeout(100);
        const rot = await p.locator(`#v-kit-${n} button.copiar`).first().textContent();
        ok(T + `kit ${n} copiar responde`, /Copiado|Selecionado/.test(rot), rot);
        await p.waitForTimeout(1700);
      }
      // volta à newsletter e depois à edição
      await p.locator(`#v-kit-${n} > .barra a[data-interno]`).click();
      await p.waitForTimeout(100);
      ok(T + `kit ${n} volta à newsletter`, (await visiveis()).join() === `v-materia-${n}`);
      await p.locator(`#v-materia-${n} > .barra a[data-volta]`).last().click();
      await p.waitForTimeout(150);
      const volta = await p.evaluate((n) => {
        const d = document.documentElement;
        return {
          vis: Array.from(document.querySelectorAll('.vista')).filter((v) => !v.hidden).map((v) => v.id).join(),
          top: Math.round(document.getElementById('materia-' + n + '-item').getBoundingClientRect().top),
          hash: location.hash,
          rolagem: Math.round(scrollY),
          rolagem_maxima: Math.round(d.scrollHeight - innerHeight),
          altura_da_tela: innerHeight,
        };
      }, n);
      const naCapa = volta.vis === 'v-capa' && volta.hash === '#sumario';
      const noTopo = volta.top >= 0 && volta.top <= 40;
      // a página acabou antes de o item chegar ao topo: o item fica visível, mais abaixo
      const noFim = volta.rolagem >= volta.rolagem_maxima - 2 && volta.top > 40 && volta.top < volta.altura_da_tela;
      ok(T + `matéria ${n} volta à capa no item`, naCapa && (noTopo || noFim), volta);
      if (naCapa && !noTopo && noFim) esperados.push(T + `matéria ${n} volta à capa com o item visível a ${volta.top} px do topo: a página termina antes de o item alcançar o topo`);
    }

    // próxima matéria, Esc e botão voltar do navegador
    const a = N >= 2 ? Math.min(3, N - 1) : 1;
    await p.goto(alvo + `#materia-${a}`); await p.waitForTimeout(150);
    ok(T + `abre direto em #materia-${a}`, (await visiveis()).join() === `v-materia-${a}`);
    if (N >= 2) {
      await p.locator(`#v-materia-${a} .fonte .acoes a`, { hasText: 'Próxima matéria' }).click(); await p.waitForTimeout(120);
      ok(T + 'próxima matéria', (await visiveis()).join() === `v-materia-${a + 1}` && (await p.evaluate(() => scrollY)) === 0);
      await p.goBack(); await p.waitForTimeout(150);
      ok(T + 'voltar do navegador', (await visiveis()).join() === `v-materia-${a}`);
    } else {
      // uma matéria só: não há "Próxima matéria"; o botão voltar do navegador é conferido na ida ao kit e na volta
      await p.locator(`#v-materia-${a} .fonte .acoes a.botao`).first().click(); await p.waitForTimeout(120);
      const noKit = (await visiveis()).join() === `v-kit-${a}`;
      await p.goBack(); await p.waitForTimeout(150);
      ok(T + 'voltar do navegador', noKit && (await visiveis()).join() === `v-materia-${a}`);
    }
    ok(T + 'última não tem próxima', (await p.locator(`#v-materia-${N} .fonte .acoes a`, { hasText: 'Próxima matéria' }).count()) === 0);
    await p.keyboard.press('Escape'); await p.waitForTimeout(150);
    ok(T + 'Esc volta à capa', (await visiveis()).join() === 'v-capa');
    const k = Math.min(6, N);
    await p.goto(alvo + `#kit-${k}`); await p.waitForTimeout(150);
    ok(T + `abre direto em #kit-${k}`, (await visiveis()).join() === `v-kit-${k}` && /^Kit — /.test(await p.title()));
    await p.goto(alvo + '#qualquer'); await p.waitForTimeout(100);
    ok(T + 'âncora desconhecida cai na capa', (await visiveis()).join() === 'v-capa');
    // barra fixa da matéria em uma linha
    const m = Math.max(1, N - 1);
    await p.goto(alvo + `#materia-${m}`); await p.waitForTimeout(150);
    const barra = await p.evaluate((m) => { const b = document.querySelector(`#v-materia-${m} > .barra`); scrollTo(0, 3000); const r = b.getBoundingClientRect(); return { h: Math.round(r.height), top: Math.round(r.top), sw: b.scrollWidth, cw: b.clientWidth }; }, m);
    ok(T + 'barra da matéria fixa e em uma linha', barra.top === 0 && barra.h <= 52 && barra.sw <= barra.cw, barra);
    ok(T + 'sem erros de script', erros.length === 0, erros.slice(0, 3));
    if (w !== 320) {
      await p.screenshot({ path: path.join(capturas, `unico-${w}-materia.png`) });
      await p.goto(alvo); await p.waitForTimeout(100); await p.screenshot({ path: path.join(capturas, `unico-${w}-capa.png`) });
      const kc = Math.min(5, N);
      await p.goto(alvo + `#kit-${kc}`); await p.waitForTimeout(200);
      const imagens = p.locator(`#k${kc}-imagens`);
      if (await imagens.count()) { await imagens.scrollIntoViewIfNeeded(); await p.waitForTimeout(300); }
      await p.screenshot({ path: path.join(capturas, `unico-${w}-kit.png`) });
    }
    await ctx.close();
  }
  await b.close();
  const falhas = res.filter((r) => !r.ok);
  console.log(`${path.basename(path.dirname(arquivo))}/${path.basename(arquivo)}: ${total} matéria(s), 3 telas`);
  console.log(`${res.length - falhas.length}/${res.length} verificações passaram`);
  for (const e of esperados) console.log('esperado', e);
  for (const f of falhas) console.log('FALHOU', f.nome, JSON.stringify(f.extra));
  console.log(`capturas em ${capturas}`);
  process.exit(falhas.length ? 1 : 0);
})().catch((e) => { console.error('ERRO do teste:', e); process.exit(1); });
