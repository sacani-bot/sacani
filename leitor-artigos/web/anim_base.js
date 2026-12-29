// Base visual das animações do roteiro (canvas 1920x1080). A animação define:
//   const DURACAO = 12;                 // segundos
//   function desenha(t) { ... }         // desenha o quadro do instante t; sem estado e sem Math.random
const C = { fundo:'#0d1117', painel:'#161d29', linha:'#3a4559', texto:'#f4f1ea', suave:'#a9b4c4',
  areia:'#e3b873', laranja:'#ef8e3c', azul:'#5cb3e6', verde:'#7ccf9a', vermelho:'#e8685a', roxo:'#b79af0' };
const W = 1920, H = 1080;
const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
document.body.style.margin = 0; document.body.appendChild(cv);
const ctx = cv.getContext('2d');
const lim = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const suave = x => { x = lim(x); return x * x * (3 - 2 * x); };
// progresso suave de 0 a 1 entre os instantes a e b
const prog = (t, a, b) => suave((t - a) / (b - a));
const mix = (a, b, p) => a + (b - a) * p;
// número pseudoaleatório fixo para o índice i
const acaso = i => { const s = Math.sin(i * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
function fundo(cor = C.fundo) { ctx.globalAlpha = 1; ctx.fillStyle = cor; ctx.fillRect(0, 0, W, H); }
// texto com \n; o = {cor, tam, peso, alinha, alfa, entre, max}; max quebra a linha nessa largura
function texto(s, x, y, o = {}) {
  const tam = o.tam || 40; ctx.save(); ctx.globalAlpha *= o.alfa ?? 1; ctx.fillStyle = o.cor || C.texto;
  ctx.font = `${o.peso || 500} ${tam}px Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif`; ctx.textAlign = o.alinha || 'left'; ctx.textBaseline = 'middle';
  let ls = String(s).split('\n');
  if (o.max) ls = ls.flatMap(l => { const r = ['']; for (const p of l.split(' ')) { const c = (r.at(-1) + ' ' + p).trim(); if (ctx.measureText(c).width > o.max && r.at(-1)) r.push(p); else r[r.length - 1] = c; } return r; });
  ls.forEach((l, i) => ctx.fillText(l, x, y + i * tam * (o.entre || 1.28))); ctx.restore(); return ls.length;
}
// título no alto e fonte no rodapé: use em todas as animações; a faixa útil fica entre y=170 e y=990
function moldura(titulo, t, fonte) {
  const a = prog(t, 0, 0.7); texto(titulo, 100, 95, { tam: 58, peso: 700, alfa: a });
  if (fonte) texto(fonte, 100, 1035, { tam: 26, cor: C.suave, alfa: a });
}
function circulo(x, y, r, cor, o = {}) { ctx.save(); ctx.globalAlpha *= o.alfa ?? 1; ctx.beginPath(); ctx.arc(x, y, Math.max(0, r), 0, 7); if (o.traco) { ctx.lineWidth = o.traco; ctx.strokeStyle = cor; ctx.stroke(); } else { ctx.fillStyle = cor; ctx.fill(); } ctx.restore(); }
function caixa(x, y, w, h, cor, o = {}) { ctx.save(); ctx.globalAlpha *= o.alfa ?? 1; ctx.beginPath(); ctx.roundRect(x, y, w, h, o.raio ?? 14); if (o.traco) { ctx.lineWidth = o.traco; ctx.strokeStyle = cor; ctx.stroke(); } else { ctx.fillStyle = cor; ctx.fill(); } ctx.restore(); }
// linha desenhada até a fração p; o = {larg, traco:[..], seta:true, alfa}
function linha(x1, y1, x2, y2, cor, p = 1, o = {}) {
  if (p <= 0) return; const x = mix(x1, x2, p), y = mix(y1, y2, p); ctx.save(); ctx.globalAlpha *= o.alfa ?? 1; ctx.strokeStyle = ctx.fillStyle = cor; ctx.lineWidth = o.larg || 4; ctx.lineCap = 'round';
  if (o.traco) ctx.setLineDash(o.traco); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x, y); ctx.stroke();
  if (o.seta) { ctx.setLineDash([]); const a = Math.atan2(y2 - y1, x2 - x1), s = 24; ctx.beginPath(); ctx.moveTo(x + s * Math.cos(a), y + s * Math.sin(a)); ctx.lineTo(x + s * .6 * Math.cos(a + 2.2), y + s * .6 * Math.sin(a + 2.2)); ctx.lineTo(x + s * .6 * Math.cos(a - 2.2), y + s * .6 * Math.sin(a - 2.2)); ctx.fill(); } ctx.restore();
}
// Preparação da cena (chamada pelo renderizador, não pela animação): carrega as imagens.
let CENA = {}; const IMG = {};
async function preparaCena(s) { CENA = s; for (const [k, u] of Object.entries(s.imagens || {})) { const i = new Image(); i.src = u; await i.decode(); IMG[k] = i; } }
