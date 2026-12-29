// Animações prontas: "grifo" (câmera vai à página e o marca-texto passa) e "figura" (câmera visita as regiões da figura).
const CORES_GRIFO = { contexto: '#ffeb59', metodo: '#8cd1ff', resultado: '#99ed99', discussao: '#ffbf73', limite: '#ff9ead' };
const im = IMG.alvo, IW = im.naturalWidth, IH = im.naturalHeight;
const tempoLer = s => 1.6 + String(s).split(/\s+/).length * 0.3;
// câmera: centro (cx, cy) em pixels da imagem e zoom z
const entre = (a, b, p) => ({ cx: mix(a.cx, b.cx, p), cy: mix(a.cy, b.cy, p), z: a.z * Math.pow(b.z / a.z, p) });
function vista(c, alvo, fn) { ctx.save(); ctx.translate(alvo.x, alvo.y); ctx.scale(c.z, c.z); ctx.translate(-c.cx, -c.cy); fn(); ctx.restore(); }
function sombraPagina() { ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 18; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, IW, IH); ctx.restore(); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0); }
function linhasDe(s, tam, peso, max) { ctx.font = `${peso} ${tam}px Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif`; const r = ['']; for (const p of String(s).split(' ')) { const c = (r.at(-1) + ' ' + p).trim(); if (ctx.measureText(c).width > max && r.at(-1)) r.push(p); else r[r.length - 1] = c; } return r; }
function painel(y, h, a, cor) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(13,17,23,.95)'; ctx.fillRect(0, y, W, H - y); ctx.fillStyle = cor; ctx.fillRect(0, y, W * a, 6); ctx.restore(); }

let DURACAO, desenha;
if (CENA.modelo === 'grifo') {
  const cx = CENA.caixas.map(c => [c[0] * IW, c[1] * IH, c[2] * IW, c[3] * IH]), cor = CORES_GRIFO[CENA.cat];
  const x0 = Math.min(...cx.map(c => c[0])), x1 = Math.max(...cx.map(c => c[2])), y0 = Math.min(...cx.map(c => c[1])), y1 = Math.max(...cx.map(c => c[3]));
  let tam = 44, ls; do { tam -= 2; ls = linhasDe(CENA.traducao, tam, 600, 1680); } while (ls.length > 4 && tam > 28);
  const hP = 150 + ls.length * tam * 1.3 + 60, yP = H - hP, meio = { x: W / 2, y: yP / 2 };
  const longe = { cx: IW / 2, cy: IH / 2, z: H * .94 / IH }, perto = { cx: (x0 + x1) / 2, cy: (y0 + y1) / 2, z: Math.min(2.4, 1500 / (x1 - x0), (yP - 170) / (y1 - y0)) };
  const total = cx.reduce((s, c) => s + c[2] - c[0], 0), tMarca = Math.max(2, Math.min(4, cx.length * .6)), t2 = 2.9 + tMarca;
  DURACAO = t2 + .8 + tempoLer(CENA.traducao) + .8;
  desenha = t => {
    fundo();
    const p = prog(t, .7, 2.8), c = entre(longe, perto, p); c.z *= 1 + .02 * lim((t - 2.8) / (DURACAO - 2.8));
    vista(c, { x: W / 2, y: mix(H / 2, meio.y, p) }, () => {
      sombraPagina();
      let falta = total * prog(t, 2.8, t2); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = cor;
      for (const q of cx) { const l = Math.min(falta, q[2] - q[0]); if (l <= 0) break; ctx.beginPath(); ctx.roundRect(q[0] - 4, q[1] - 1, l + 8, q[3] - q[1] + 2, 4); ctx.fill(); falta -= l; }
    });
    const a = prog(t, t2 - .3, t2 + .5);
    if (a > 0) {
      painel(yP, hP, a, cor); const s = (1 - a) * 30;
      caixa(120, yP + 38 + s, 14, 34, cor, { raio: 3, alfa: a });
      texto(CENA.categoria + ' · ' + CENA.titulo, 152, yP + 56 + s, { tam: 30, peso: 600, cor, alfa: a });
      ls.forEach((l, i) => texto(l, 120, yP + 128 + i * tam * 1.3 + s, { tam, peso: 600, alfa: prog(t, t2 + i * .15, t2 + .7 + i * .15) }));
      texto(CENA.fonte + ' · Tradução nossa', 120, H - 36, { tam: 24, cor: C.suave, alfa: a });
    }
  };
} else {
  const passos = CENA.passos, AREA = { x: 80, y: 160, w: W - 160, h: 640 }, centro = { x: W / 2, y: AREA.y + AREA.h / 2 };
  const zt = Math.min(AREA.w / IW, (H - 260) / IH), todo = { cx: IW / 2, cy: IH / 2, z: zt };
  const paradas = passos.map(p => { const [a, b, c, d] = [p.caixa[0] * IW, p.caixa[1] * IH, p.caixa[2] * IW, p.caixa[3] * IH]; return { r: [a, b, c - a, d - b], cam: { cx: (a + c) / 2, cy: (b + d) / 2, z: Math.max(Math.min(zt, AREA.h / IH), Math.min(3.2 * zt, AREA.w * .92 / (c - a), AREA.h * .92 / (d - b))) } }; });
  const ini = []; let T = 2.6; for (const p of passos) { ini.push(T); T += 1.1 + tempoLer(p.rotulo + ' ' + p.texto); } const volta = T; DURACAO = T + 3.2;
  desenha = t => {
    fundo();
    let k = -1; ini.forEach((x, i) => { if (t >= x) k = i; });
    const fim = t >= volta; let c, dest = 0, cy = H / 2 + 45;
    if (k < 0) c = { ...todo, z: todo.z * (1 + .03 * lim(t / 2.6)) };
    else if (fim) { const p = prog(t, volta, volta + 1.2); c = entre(paradas.at(-1).cam, todo, p); cy = mix(centro.y, cy, p); dest = 1 - prog(t, volta, volta + .5); }
    else { const p = prog(t, ini[k], ini[k] + 1.1); c = entre(k ? paradas[k - 1].cam : { ...todo, z: todo.z * 1.03 }, paradas[k].cam, p); cy = k ? centro.y : mix(cy, centro.y, p); dest = prog(t, ini[k] + .6, ini[k] + 1.2); }
    vista(c, { x: W / 2, y: cy }, () => {
      sombraPagina();
      if (k >= 0 && dest > 0) {
        const [x, y, w, h] = paradas[k].r; ctx.save(); ctx.globalAlpha = .58 * dest; ctx.fillStyle = C.fundo; ctx.beginPath(); ctx.rect(-9, -9, IW + 18, IH + 18); ctx.rect(x, y, w, h); ctx.fill('evenodd'); ctx.restore();
        ctx.save(); ctx.globalAlpha = dest; ctx.strokeStyle = C.laranja; ctx.lineWidth = 6 / c.z; const per = 2 * (w + h); ctx.setLineDash([per * dest, per]); ctx.strokeRect(x, y, w, h); ctx.restore();
      }
    });
    const g = ctx.createLinearGradient(0, 0, 0, 175); g.addColorStop(0, 'rgba(13,17,23,1)'); g.addColorStop(.75, 'rgba(13,17,23,.96)'); g.addColorStop(1, 'rgba(13,17,23,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 175);
    texto(CENA.titulo, 80, 78, { tam: 52, peso: 700, alfa: prog(t, 0, .7) });
    const pa = k >= 0 ? (fim ? 1 - prog(t, volta, volta + .5) : k ? 1 : prog(t, ini[0] + .4, ini[0] + 1)) : 0;
    if (pa > 0) {
      const p = passos[k], a = fim ? pa : prog(t, ini[k] + .6, ini[k] + 1.2); painel(822, 258, pa, C.laranja);
      texto(p.rotulo, 80, 882, { tam: 44, peso: 700, cor: C.laranja, alfa: a }); linhasDe(p.texto, 36, 500, 1700).slice(0, 2).forEach((l, i) => texto(l, 80, 944 + i * 46, { tam: 36, alfa: a }));
    } else { ctx.fillStyle = 'rgba(13,17,23,.9)'; ctx.fillRect(0, H - 62, W, 62); }
    texto(CENA.fonte, 80, H - 30, { tam: 24, cor: C.suave, alfa: prog(t, .3, 1) });
  };
}
