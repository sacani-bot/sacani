// Monta o caderno em português a partir de texto_pt.json (HTML -> Chromium -> PDF).
// Uso: python3 prepara_caderno_portugues.py <pasta>; node gera_caderno_portugues.js <pasta>; python3 finaliza_caderno_portugues.py <pasta>
const fs = require('fs'), path = require('path');
let pw; try { pw = require('playwright') } catch { pw = require(path.join(path.dirname(process.execPath), '../lib/node_modules/playwright')) }
const R = path.join(__dirname, '..'), TMP = process.argv[2];
const D = JSON.parse(fs.readFileSync(path.join(__dirname, 'texto_pt.json'), 'utf8'));
const B = {}; D.paginas.forEach(p => p.blocos.forEach(b => B[b.id] = b));
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const T = id => esc(B[id].texto);
// hifenização: hífen opcional só em cortes seguros (vogal | consoante + vogal), longe das pontas da palavra; o folheto também separa sílabas
const V = 'aeiouáéíóúâêôãõà', hifeniza = s => s.replace(/(?<![A-Za-zÀ-ÿ])[a-záéíóúâêôãõàç]{7,}/g, w => {
  let o = w.slice(0, 2);
  for (let i = 2; i < w.length; i++) {
    const a = w[i - 1], c = w[i], n = w[i + 1] || '', m = w[i + 2] || '', cons = x => x && !V.includes(x);
    const simples = V.includes(a) && cons(c) && V.includes(n) && !(c === 'x');
    const grupo = V.includes(a) && (/^([bcdfgptv]r|[bcfgpt]l|[lnc]h|[qg]u)$/).test(c + n) && V.includes(m);
    const dupla = cons(a) && cons(c) && V.includes(n) && i > 2 && V.includes(w[i - 2]) && !/^([bcdfgptv]r|[bcfgpt]l|[lnc]h)$/.test(a + c) && w.slice(i - 1, i + 1) !== 'ps';
    if (i <= w.length - 3 && (simples || grupo || dupla)) o += '\u00ad';
    o += c;
  }
  return o;
});
const img = f => 'data:image/' + (f.endsWith('png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(f).toString('base64');
const F = n => img(path.join(R, 'imagens/folheto', n));
const X = x => (x * .533 + 4).toFixed(1), Y = y => (y * .533 - 5).toFixed(1), L = v => (v * .533).toFixed(1); // pixel do escaneamento -> px da página
const cx = (x, y, w, h) => `left:${X(x)}px;top:${Y(y)}px;width:${L(w)}px;` + (h ? `height:${L(h)}px;` : '');
const P = id => `<p${B[id].continuacao_de ? ' class="cont"' : ''}${B[id].continua_na_proxima ? ' data-segue="1"' : ''}>${hifeniza(T(id))}</p>`;
const foto = (src, alt, x, y, w) => `<img class="abs foto" alt="${alt}" src="${src}" style="${cx(x, y, w)}">`;
const num = (n, dir) => `<div class="abs num" style="top:${Y(1893)}px;${dir ? `right:${(816 - X(1386)).toFixed(1)}px` : `left:${X(140)}px`}">${n}</div>`;

// ---------- logotipo redesenhado: mesmas letras pesadas, inclinadas e de miolo estreito do original ----------
const rr = (x, y, w, h, tl, tr = tl, br = tl, bl = tl) =>
  `M${x + tl} ${y}H${x + w - tr}${tr ? `q${tr} 0 ${tr} ${tr}` : ''}V${y + h - br}${br ? `q0 ${br} ${-br} ${br}` : ''}H${x + bl}${bl ? `q${-bl} 0 ${-bl} ${-bl}` : ''}V${y + tl}${tl ? `q0 ${-tl} ${tl} ${-tl}` : ''}Z`;
const furo = (...a) => `<path fill="#fff" d="${rr(...a)}"/>`, cheio = (...a) => `<path d="${rr(...a)}"/>`;
const G = {
  o: [164, cheio(0, 0, 164, 256, 32) + furo(70, 58, 24, 140, 8)],
  e: [164, cheio(0, 0, 164, 256, 32) + furo(70, 58, 24, 46, 8, 8, 0, 0) + furo(70, 157, 24, 42, 0, 0, 8, 8) + furo(70, 157, 96, 13, 0)],
  a: [164, cheio(0, 0, 164, 256, 32, 32, 0, 32) + furo(70, 152, 24, 46, 0, 0, 8, 8) + furo(70, 57, 24, 42, 8, 8, 0, 0) + furo(-2, 86, 96, 13, 0)],
  s: [164, cheio(0, 0, 164, 256, 32) + furo(70, 57, 24, 42, 8, 8, 0, 0) + furo(70, 86, 96, 13, 0) + furo(70, 157, 24, 42, 0, 0, 8, 8) + furo(-2, 157, 96, 13, 0)],
  m: [258, cheio(0, 0, 258, 256, 0, 32, 0, 0) + furo(70, 58, 24, 200, 8, 8, 0, 0) + furo(164, 58, 24, 200, 8, 8, 0, 0)],
  r: [128, `<path d="M0 0H128V70H96Q70 70 70 100V256H0Z"/>`],
  l: [70, cheio(0, -58, 70, 314, 0)],
  i: [70, cheio(0, 0, 70, 256, 0)],
  t: [108, `<path d="M0 -34H70V0H108V60H70V198H108V256H26Q0 256 0 230Z"/>`],
  d: [164, cheio(0, 0, 164, 256, 32, 0, 0, 32) + cheio(94, -58, 70, 120, 0) + furo(70, 58, 24, 140, 8)],
  'ó': [164, `<path d="M62 -16L84 -66H146L108 -16Z"/>`],
  'ã': [164, `<path d="M14 -16Q22 -54 56 -52Q74 -51 92 -42Q112 -34 122 -54H156Q148 -14 112 -16Q94 -17 76 -26Q58 -34 48 -16Z"/>`],
  // o foguete no lugar do i, como no original
  foguete: [70, cheio(0, -118, 70, 283, 0)],
};
G['ó'][1] += G.o[1]; G['ã'][1] += G.a[1];
const palavra = (ls) => { let x = 0, s = ''; for (const l of ls) { s += `<g transform="translate(${x} 0)">${G[l][1]}</g>`; x += G[l][0] + 14 } return s };
const LINHA2 = 330;
const chama = `<path transform="translate(439 -122)" d="M556 300H612L611 330Q610 390 601 425Q594 440 581 448Q586 425 582 400Q568 425 560 455Q552 500 540 532Q530 562 512 578Q522 552 525 532Q532 500 538 470Q544 430 550 397Q532 418 525 449Q521 405 537 350Q548 325 556 300Z"/>`;
const nasa = B.p1_b02.texto, corte = nasa.indexOf(' E ESPAÇO');
const [n1, n2] = [nasa.slice(0, corte), nasa.slice(corte + 1)];
if (B.p1_b03.texto !== 'relatório de missão') throw new Error('logotipo: texto mudou');
const logo = `<svg class="abs" role="img" aria-label="${B.p1_b03.texto}" style="left:${X(196)}px;top:${Y(112)}px;width:443px" viewBox="-345 -140 1720 735">
<image href="${path.join(TMP, 'nasa.png')}" data-n x="-300" y="26" width="222" height="212"/>
<g transform="skewX(-14)">
<g transform="translate(14 0)">${palavra(['r', 'e', 'l', 'a', 't', 'ó', 'r', 'foguete', 'o'])}</g>
<g transform="translate(-6 ${LINHA2})">${palavra(['m', 'i', 's', 's', 'ã', 'o'])}</g>
<g transform="translate(-182 ${LINHA2 + 141}) scale(.45)">${palavra(['d', 'e'])}</g>
</g>
${chama}
<g font-family="Liberation Sans" font-style="italic" fill="#111" font-size="41"><text x="28" y="-84" textLength="1014" lengthAdjust="spacingAndGlyphs">${n1}</text><text x="1146" y="-84" textLength="216" lengthAdjust="spacingAndGlyphs">${n2}</text></g>
<text x="20" y="300" font-size="150" font-family="Liberation Sans" fill="#000" fill-opacity="0">${B.p1_b03.texto}</text>
</svg>`;

const tab = B.p8_b08;
const tabela = `<table><thead><tr>${tab.cabecalho.map(c => `<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${tab.linhas.map(l => `<tr>${l.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;

const NOTAS = [
  ['A amostra da capa', 1, 'O solo sob a rocha dificilmente ficou abrigado por bilhões de anos. O bloco, a Shadow Rock, veio da cratera North Ray, que tem uns 50 milhões de anos.', 'Apollo 16 Preliminary Science Report (NASA SP-315, 1972), seção 6; idade da cratera: ntrs.nasa.gov/citations/19780005018'],
  ['Recordes', 3, 'Duraram oito meses. A Apollo 17, em dezembro de 1972, superou os três: 74 h 59 min na Lua, 22 h 04 min de caminhadas e 110,52 kg de amostras.', 'Apollo by the Numbers (NASA SP-4029)'],
  ['Lava ou impacto', 3, 'A hipótese vulcânica para Descartes caiu. As brechas foram soldadas por impactos de meteoritos, e as planícies Cayley são material lançado por grandes colisões. O que ainda se discute é quanto veio de cada bacia de impacto.', 'NASA SP-315, seção 3; Hayden e Osinski (2025), doi:10.1111/maps.70074'],
  ['Campo magnético', 3, 'A medida de 313 gamas (hoje, 313 nanoteslas) continua válida. O campo antigo é que pode ter sido muito mais forte que 2.000 gamas: algumas rochas registram mais de 40.000. A causa e a duração desse campo seguem em debate.', 'NASA SP-315, seção 12; Nichols e outros (2026), doi:10.1038/s41561-026-01929-y; Tarduno e outros (2021), doi:10.1126/sciadv.abi7647'],
  ['O destino do Orion', '5 e 6', 'O estágio de subida não deve ter ficado quase um ano em órbita: segundo a NASA, caiu antes da Apollo 17, em data incerta. Um cálculo de 2023, ainda sem confirmação, aponta 29 de maio de 1972, o mesmo dia do subsatélite.', 'NASA SP-4029, nota 1; Meador e Stooke (2023), resumo de congresso, LPI Contrib. 2806, 1025'],
  ['Fluxo de calor', 6, 'A Apollo 17 fez a medição, e os valores foram depois corrigidos para baixo: 21 miliwatts por metro quadrado no local da Apollo 15 e 16 no da Apollo 17. Os dois ficam na borda entre mar e terras altas, que concentra calor.', 'Langseth e outros (1976), Proc. Lunar Sci. Conf. 7, 3143; Warren e Rasmussen (1987), doi:10.1029/JB092iB05p03453'],
  ['O interior da Lua', 7, 'A rede de sismômetros funcionou até setembro de 1977 e catalogou mais de 13 mil eventos. Em 2011, a releitura desses dados revelou o núcleo da Lua.', 'Nunn e outros (2020), doi:10.1007/s11214-020-00709-3; Weber e outros (2011), doi:10.1126/science.1199375'],
  ['Regolito', 7, 'A camada solta tem cerca de 12 metros, não 100, segundo a análise da própria NASA publicada no mesmo ano. Abaixo dela há 70 metros ou mais de brecha.', 'NASA SP-315, seção 10'],
  ['Observatório lunar', '7 e 8', 'A câmera criada por George Carruthers fez a primeira imagem da geocoroa, a nuvem de hidrogênio da Terra, vista de fora da atmosfera. Hoje se sabe que a nuvem passa da órbita da Lua. Em 2025, a NASA lançou uma missão com o nome de Carruthers para estudá-la.', 'NASA SP-4029; Baliukin e outros (2019), doi:10.1029/2018JA026136; science.nasa.gov/blogs/carruthers-geocorona-observatory'],
  ['Potássio', 8, 'Foi só parte da explicação. A NASA também cita mais sono e melhor equilíbrio de líquidos, e um dos tripulantes da Apollo 15 tinha doença coronariana não detectada.', 'Biomedical Results of Apollo (NASA SP-368), seção 2, capítulo 1'],
];

const css = `
@page{size:816px 1056px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Liberation Sans",Arial,sans-serif;color:#111;-webkit-print-color-adjust:exact}
.pg{position:relative;width:816px;height:1056px;overflow:hidden;break-after:page;background:#fff}
.pg:last-child{break-after:auto}
.abs{position:absolute}.foto{display:block}
.col{text-align:justify;font-size:var(--c);line-height:var(--e);letter-spacing:.012em}
.col p{text-indent:1.35em}.col p.cont{text-indent:0}
p.cortado{text-align-last:justify}
.leg{font-style:italic;text-align:left;font-size:var(--c);line-height:var(--e);letter-spacing:.012em}
.num{font-weight:bold;font-size:13px;line-height:1.1}
.quadro{border:1.6px solid #111}
h1{font-size:20.5px;letter-spacing:.055em;word-spacing:.12em;font-weight:bold;line-height:1.1;white-space:nowrap}
h2{font-size:15.5px;letter-spacing:.05em;word-spacing:.15em;text-align:center}
table{border-collapse:collapse;width:100%;font-size:14px;line-height:17px;white-space:nowrap}
th{font-weight:normal;text-align:left}td,th{padding:0}
td:nth-child(2),th:nth-child(2){text-align:center;width:130px}td:nth-child(3),th:nth-child(3){text-align:right;width:80px}
.notas{columns:2;column-gap:32px;font-size:13px;line-height:17px}
.notas li{list-style:none;break-inside:avoid;margin-bottom:14px}
.notas b{display:block;font-size:13.6px}.notas b span{font-weight:normal;color:#555}
.notas i{display:block;font-size:10.6px;line-height:14px;color:#444;margin-top:2px;overflow-wrap:anywhere}
`;
const col = (id, x, y, w, h, corpo, extra = '') => `<div class="abs col" id="${id}" style="${cx(x, y, w, h)}${extra}">${corpo}</div>`;
const seq = (a, b, p) => { let s = ''; for (let i = a; i <= b; i++) s += P(`p${p}_b${String(i).padStart(2, '0')}`); return s };

const html = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>${D.titulo}</title><style>${css}</style></head><body>
<section class="pg" id="p1">
<div class="abs" style="right:${(816 - X(1394)).toFixed(1)}px;top:${Y(88)}px;font-size:14.5px">${T('p1_b01')}</div>
${logo}
<h1 class="abs" style="left:${X(127)}px;top:${Y(499)}px">${T('p1_b04')}</h1>
${foto(path.join(TMP, 'p1_young_rocha.jpg'), 'Young ao lado de uma grande rocha lunar', 127, 545, 1273)}
<div class="abs leg" style="${cx(127, 1800, 1273)}columns:2;column-gap:29px;text-align:justify;--c:13.4px;--e:16px">${T('p1_b05')}</div>
${num(T('p1_b06'), 1)}</section>
<section class="pg" id="p2"><img class="abs" alt="Metade esquerda da foto de Duke na cratera Plum" src="${path.join(TMP, 'p2.jpg')}" style="right:0;top:50px;height:904px;width:736px">${num(T('p2_b01'))}</section>
<section class="pg" id="p3"><img class="abs" alt="Metade direita da foto de Duke na cratera Plum" src="${path.join(TMP, 'p3.jpg')}" style="left:0;top:50px;height:904px;width:367px">
${col('p3c', 772, 101, 612, 1625, seq(1, 6, 3))}
<div class="abs leg" id="p3l" style="left:${X(772)}px;width:${L(612)}px;bottom:${1056 - 954}px">${T('p3_b07')}</div>${num(T('p3_b08'), 1)}</section>
<section class="pg" id="p4">${foto(path.join(TMP, 'p4_duke_amostras.jpg'), 'Duke usa um rastelo para coletar amostras', 136, 95, 1236)}${num(T('p4_b01'))}</section>
<section class="pg" id="p5">
<div class="abs col" id="p5e" style="${cx(118, 101, 608, 1738)}">${P('p5_b01')}<div class="quadro" style="margin:8px 0;padding:13px 32px">${hifeniza(T('p5_b02'))}</div>${seq(3, 7, 5)}<div class="leg" id="p5l" style="position:absolute;bottom:0;left:0">${T('p5_b08')}</div></div>
${col('p5d', 770, 101, 608, 1738, seq(9, 15, 5))}${num(T('p5_b16'), 1)}</section>
<section class="pg" id="p6">${foto(path.join(TMP, 'p6_orion_lrv.jpg'), 'O módulo lunar Orion e o jipe lunar', 142, 99, 1249)}
${col('p6e', 139, 1262, 608, 594, seq(1, 3, 6))}
<div class="abs leg" id="p6l" style="${cx(783, 1276, 608)}">${T('p6_b04')}</div>
${col('p6d', 783, 1382, 608, 474, seq(5, 6, 6))}${num(T('p6_b07'))}</section>
<section class="pg" id="p7">${foto(path.join(TMP, 'p7_decolagem_orion.jpg'), 'O foguete do Orion é acionado na Lua', 129, 99, 1248)}
${col('p7e', 129, 1262, 608, 0, seq(1, 1, 7))}
<div class="abs col" style="${cx(770, 1262, 608)}"><div class="leg" style="margin-bottom:11px">${T('p7_b02')}</div>${P('p7_b03')}</div>
<div class="abs quadro col" id="p7q" style="left:${X(129)}px;width:${L(1249)}px;bottom:${1056 - 984}px;padding:9px 50px"><div style="columns:2;column-gap:32px">${hifeniza(T('p7_b04'))}</div></div>${num(T('p7_b05'), 1)}</section>
<section class="pg" id="p8"><div class="abs col" id="p8c" style="${cx(137, 101, 1252)}columns:2;column-gap:18px">${seq(1, 6, 8)}</div>
<div class="abs" id="p8t" style="left:${X(137)}px;width:${L(1252)}px;border-top:1.6px solid #111;padding:17px 12px 0"><h2 style="margin-bottom:13px">${T('p8_b07')}</h2>${tabela}<div style="font-size:14.4px;margin-top:9px">${T('p8_b09')}</div></div>
${num(T('p8_b10'))}<div class="abs" style="right:${(816 - X(1389)).toFixed(1)}px;top:${Y(1895)}px;font:10px 'Liberation Serif',serif;letter-spacing:.03em">${T('p8_b11')}</div></section>
<section class="pg" id="p9">
<div class="abs" style="left:${X(127)}px;top:42px;width:${L(1273)}px;border-top:5px solid #111;border-bottom:1.6px solid #111;padding:13px 0 11px"><h1>NOTAS DA EDIÇÃO BRASILEIRA</h1>
<p style="font-size:12.6px;line-height:1.32;margin-top:7px">Esta página não faz parte do folheto de 1972. As oito páginas anteriores traduzem o texto da época como foi impresso; aqui está o que mudou desde então.</p></div>
<ol class="abs notas" id="p9n" style="left:${X(127)}px;top:152px;width:${L(1273)}px">${NOTAS.map(([t, p, n, f], i) => `<li><b>${i + 1}. ${t} <span>(${String(p).includes('e') ? 'páginas' : 'página'} ${p})</span></b>${n}<i>Fonte: ${f}</i></li>`).join('')}</ol>
<div class="abs" id="p9r" style="left:${X(127)}px;width:${L(1273)}px;bottom:72px;border-top:1.6px solid #111;padding-top:9px;font-size:10.6px;line-height:1.36;color:#333"><p><b>Mantido como no original.</b> A legenda da foto da página 4 diz Duke; o arquivo da NASA (AS16-106-17340) identifica John Young, fotografado por Duke. A tabela da página 8 traz a decolagem às 12h45, como o folheto imprimiu; a NASA registra 12h54, hora padrão do leste dos Estados Unidos (EST). Para o horário de Brasília atual, some duas horas. As conversões para o sistema métrico que faltavam no original foram acrescentadas entre parênteses.</p>
<p style="margin-top:5px"><b>Sobre esta edição.</b> Original: <i>Mission Report MR-11, Apollo 16 - - Expedition to Descartes</i>, NASA, 1972, domínio público. Fotos: NASA, reproduzidas do próprio folheto. Na foto dupla das páginas 2 e 3, a faixa perdida na dobra do escaneamento foi completada com o arquivo da mesma imagem (AS16-114-18423). O título “relatório de missão” foi redesenhado a partir do original. Tradução não oficial, sem vínculo com a NASA.</p></div>
<div class="abs num" style="top:${Y(1893)}px;right:${(816 - X(1386)).toFixed(1)}px">9</div></section>
</body></html>`;

(async () => {
  const f = path.join(TMP, 'caderno.html');
  fs.writeFileSync(f, html);
  const b = await pw.chromium.launch(), p = await b.newPage({ viewport: { width: 816, height: 1056 } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
  const rel = await p.evaluate(() => {
    const $ = s => document.querySelector(s), r = {};
    const cabe = e => e.scrollHeight <= e.clientHeight + 1;
    const ajusta = (pg, max, ok) => { let c = max; for (; c > 9; c -= .05) { $(pg).style.setProperty('--c', c.toFixed(2) + 'px'); $(pg).style.setProperty('--e', Math.round(c * 1.17) + 'px'); if (ok()) break } r[pg] = +c.toFixed(2) };
    const fim = e => { const q = document.createRange(); q.selectNodeContents(e); return Math.max(...[...q.getClientRects()].map(x => x.bottom)) };
    // enche a coluna esquerda e passa o resto para a direita, cortando o parágrafo entre palavras
    const flui = (E, D) => {
      while (!cabe(E)) {
        const u = E.lastElementChild; u.remove(); D.prepend(u);
        if (!cabe(E)) continue;
        const w = u.textContent.split(/(?<=[ \u00ad])/), v = document.createElement('p'); v.className = u.className; E.append(v);
        const pre = m => w.slice(0, m).join('').replace(/ $/, '').replace(/\u00ad$/, '-'); let lo = 0, hi = w.length; while (lo < hi) { const m = (lo + hi + 1) >> 1; v.textContent = pre(m); cabe(E) ? lo = m : hi = m - 1 }
        if (!lo) v.remove(); else { v.textContent = pre(lo); v.classList.add('cortado'); u.textContent = w.slice(lo).join(''); u.className = 'cont' }
        break;
      }
    };
    ajusta('#p3', 13, () => fim($('#p3c')) < $('#p3l').getBoundingClientRect().top - 14);
    ajusta('#p5', 13, () => { const e = $('#p5e'); const l = $('#p5l'); const ps = [...e.querySelectorAll(':scope>p')]; return cabe($('#p5d')) && fim(ps.at(-1)) < l.getBoundingClientRect().top - 10 });
    const e0 = $('#p6e').innerHTML, d0 = $('#p6d').innerHTML;
    ajusta('#p6', 13, () => { $('#p6e').innerHTML = e0; $('#p6d').innerHTML = d0; flui($('#p6e'), $('#p6d')); return cabe($('#p6d')) });
    ajusta('#p7', 13, () => Math.max(...[...document.querySelectorAll('#p7 .col:not(.quadro)')].map(fim)) < $('#p7q').getBoundingClientRect().top - 9);
    ajusta('#p8', 13, () => true);
    const c = $('#p8c'); $('#p8t').style.top = (c.offsetTop + c.offsetHeight + 16) + 'px';
    r.p8fim = $('#p8t').offsetTop + $('#p8t').offsetHeight; r.p9notas = $('#p9n').offsetTop + $('#p9n').offsetHeight; r.p9rod = $('#p9r').offsetTop;
    return r;
  });
  console.log(rel);
  await p.pdf({ path: path.join(TMP, 'bruto.pdf'), width: '8.5in', height: '11in', printBackground: true, tagged: true, preferCSSPageSize: false });
  await b.close();
})();
