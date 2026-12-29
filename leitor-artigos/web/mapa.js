// Mapa mental em SVG: árvore equilibrada dos dois lados do centro. Serve à tela e à exportação.
const MAPA_CORES = ['#c98a00', '#1d6fa8', '#2f8a4a', '#cf5f1e', '#b8375a', '#5d55b8', '#0f8583', '#8a5a2b'];
const _mc = document.createElement('canvas').getContext('2d');
const MAPA_FONTE = "'IBM Plex Sans','Segoe UI','Helvetica Neue',Arial,sans-serif";
const _esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function _quebra(s, tam, peso, max) { _mc.font = `${peso} ${tam}px ${MAPA_FONTE}`; const r = ['']; for (const p of String(s).split(/\s+/)) { const c = (r.at(-1) + ' ' + p).trim(); if (_mc.measureText(c).width > max && r.at(-1)) r.push(p); else r[r.length - 1] = c; } return { l: r, w: Math.max(...r.map(x => _mc.measureText(x).width)) }; }
function mapaSVG(m, { detalhes = true, fechados = new Set() } = {}) {
  const filhos = {}; for (const n of m.nos) (filhos[n.pai] ||= []).push({ ...n });
  const monta = (n, nivel, cor) => {
    n.nivel = nivel; n.cor = cor; n.todos = filhos[n.id] || []; n.f = fechados.has(n.id) ? [] : n.todos;
    const tam = nivel === 1 ? 21 : nivel === 2 ? 16 : 14.5, peso = nivel < 3 ? 600 : 600, max = nivel === 1 ? 240 : 300;
    n.tam = tam; n.t = _quebra(n.titulo, tam, peso, max); n.d = detalhes && n.detalhe ? _quebra(n.detalhe + (n.pag ? ` (p. ${n.pag})` : ''), 12.5, 400, max) : { l: [], w: 0 };
    n.w = Math.max(n.t.w, n.d.w) + 28; n.h = n.t.l.length * tam * 1.25 + n.d.l.length * 16.5 + (nivel === 1 ? 24 : 15);
    n.f.forEach(x => monta(x, nivel + 1, cor)); const v = nivel === 1 ? 14 : 9;
    n.alt = Math.max(n.h, n.f.reduce((s, x) => s + x.alt, 0) + v * Math.max(0, n.f.length - 1)); n.v = v; return n;
  };
  const ramos = (filhos.centro || []).map((n, i) => monta(n, 1, MAPA_CORES[i % MAPA_CORES.length])), G = 34;
  // direita recebe os primeiros ramos (lidos de cima para baixo) até metade da altura; a esquerda, o resto
  const tot = ramos.reduce((s, r) => s + r.alt, 0); let ac = 0; const dir = [], esq = []; for (const r of ramos) { (ac + r.alt / 2 <= tot / 2 ? dir : esq).push(r); ac += r.alt; }
  const ct = _quebra(m.centro, 27, 700, 300), cr = _quebra(m.resumo, 14, 400, 300), CW = Math.max(ct.w, cr.w) + 60, CH = ct.l.length * 34 + cr.l.length * 19 + 50;
  const nos = [], fios = []; let X0 = -CW / 2, X1 = CW / 2, Y0 = -CH / 2, Y1 = CH / 2;
  const poe = (n, x, y, s, px, py) => {
    n.x = s > 0 ? x : x - n.w; n.y = y - n.h / 2; nos.push(n); X0 = Math.min(X0, n.x); X1 = Math.max(X1, n.x + n.w); Y0 = Math.min(Y0, n.y); Y1 = Math.max(Y1, n.y + n.h);
    const mx = (px + x) / 2; fios.push(`<path d="M${px},${py}C${mx},${py} ${mx},${y} ${x},${y}" fill="none" stroke="${n.cor}" stroke-width="${n.nivel === 1 ? 5 : n.nivel === 2 ? 2.5 : 1.6}" stroke-opacity="${n.nivel === 1 ? .9 : .6}"/>`);
    let yy = y - (n.f.reduce((a, f) => a + f.alt, 0) + n.v * (n.f.length - 1)) / 2; const fx = s > 0 ? n.x + n.w : n.x;
    for (const f of n.f) { poe(f, fx + s * 46, yy + f.alt / 2, s, fx, y); yy += f.alt + n.v; }
  };
  for (const [lado, s] of [[dir, 1], [esq, -1]]) { let y = -(lado.reduce((a, r) => a + r.alt, 0) + G * (lado.length - 1)) / 2; for (const r of lado) { poe(r, s * (CW / 2 + 90), y + r.alt / 2, s, s * (CW / 2 - 24), 0); y += r.alt + G; } }
  const M = 50, L = X1 - X0 + 2 * M, A = Y1 - Y0 + 2 * M, ox = M - X0, oy = M - Y0;
  const T = (ls, x, y, tam, peso, cor, passo, al = 'start') => `<text font-size="${tam}" font-weight="${peso}" fill="${cor}" text-anchor="${al}">` + ls.map((l, i) => `<tspan x="${x}" y="${y + i * passo}">${_esc(l)}</tspan>`).join('') + '</text>';
  const g = nos.map(n => {
    const r1 = n.nivel === 1, y0 = n.y + (r1 ? 12 : 7.5) + n.tam * .95;
    return `<g class="no" data-id="${_esc(n.id)}" style="cursor:${n.todos.length ? 'pointer' : 'default'}"><rect x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" rx="${r1 ? 10 : 7}" fill="${r1 ? n.cor : '#fff'}" ${r1 ? '' : `stroke="${n.cor}" stroke-opacity=".45"`}/>` +
      T(n.t.l, n.x + 14, y0, n.tam, 600, r1 ? '#fff' : '#1c2333', n.tam * 1.25) + (n.d.l.length ? T(n.d.l, n.x + 14, y0 + n.t.l.length * n.tam * 1.25 - 1, 12.5, 400, r1 ? '#fff' : '#4d5462', 16.5) : '') +
      (n.todos.length && !n.f.length ? `<circle cx="${n.x + n.w}" cy="${n.y + n.h / 2}" r="11" fill="${n.cor}" stroke="#fff" stroke-width="2"/><text x="${n.x + n.w}" y="${n.y + n.h / 2 + 4}" font-size="11" font-weight="600" fill="#fff" text-anchor="middle">${n.todos.length}</text>` : '') + '</g>';
  }).join('');
  const cy = -CH / 2 + 44, c = `<rect x="${-CW / 2}" y="${-CH / 2}" width="${CW}" height="${CH}" rx="16" fill="#1c2333"/>` + T(ct.l, 0, cy, 27, 600, '#ffeb59', 34, 'middle') + T(cr.l, 0, cy + ct.l.length * 34 - 8, 14, 400, '#e6e9ef', 19, 'middle');
  return { svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${L}" height="${A}" viewBox="0 0 ${L} ${A}" font-family="${MAPA_FONTE.replace(/"/g, "'")}"><rect width="100%" height="100%" fill="#f6f3ec"/><g transform="translate(${ox},${oy})">${fios.join('')}${g}${c}</g></svg>`, largura: L, altura: A, centro: [ox, oy] };
}
