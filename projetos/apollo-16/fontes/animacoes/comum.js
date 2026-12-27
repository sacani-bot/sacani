// Utilidades comuns às quatro animações: tempo, texto, cor e projeção.
import * as THREE from 'three';
export { THREE };
export const W = 1920, H = 1080, FPS = 30;
export const COR = { fundo: '#0B0E14', branco: '#F2EDE4', cinza: '#9A9A96', laranja: '#E8743B', azul: '#6FA8DC' };
export const out = document.getElementById('out');
export const g = out.getContext('2d');
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lin = (t, a, b) => clamp((t - a) / (b - a));
export const suave = u => u * u * u * (u * (u * 6 - 15) + 10);
export const s = (t, a, b) => suave(lin(t, a, b));
export const saida = (t, a, b) => 1 - Math.pow(1 - lin(t, a, b), 3);
export const mix = (a, b, u) => a + (b - a) * u;
export const rad = d => d * Math.PI / 180;

// interpolação monótona (PCHIP): sem trancos nem ultrapassagens
export function pchip(xs, ys) {
  const n = xs.length, h = [], d = [], m = new Array(n).fill(0);
  for (let i = 0; i < n - 1; i++) { h[i] = xs[i + 1] - xs[i]; d[i] = (ys[i + 1] - ys[i]) / h[i]; }
  for (let i = 1; i < n - 1; i++) if (d[i - 1] * d[i] > 0) {
    const a = 2 * h[i] + h[i - 1], b = h[i] + 2 * h[i - 1];
    m[i] = (a + b) / (a / d[i - 1] + b / d[i]);
  }
  return x => {
    if (x <= xs[0]) return ys[0]; if (x >= xs[n - 1]) return ys[n - 1];
    let i = 0; while (x > xs[i + 1]) i++;
    const u = (x - xs[i]) / h[i], u2 = u * u, u3 = u2 * u;
    return (2 * u3 - 3 * u2 + 1) * ys[i] + (u3 - 2 * u2 + u) * h[i] * m[i] + (3 * u2 - 2 * u3) * ys[i + 1] + (u3 - u2) * h[i] * m[i + 1];
  };
}

export function texto(str, x, y, o = {}) {
  const { t = 32, peso = 400, cor = COR.branco, alfa = 1, al = 'left', halo = 0, sobe = 0, apaga = 1 } = o;
  if (alfa <= 0.003) return 0;
  g.save();
  g.font = `${peso} ${t}px ${t >= 48 ? '"Inter Display", Inter' : 'Inter'}`;
  g.letterSpacing = t >= 80 ? `${-t * 0.022}px` : t >= 48 ? `${-t * 0.012}px` : '0px';
  g.textAlign = al; g.textBaseline = 'alphabetic'; g.globalAlpha = alfa * apaga;
  const yy = y + (1 - alfa) * sobe;
  if (halo) { g.lineJoin = 'round'; g.lineWidth = halo; g.strokeStyle = 'rgba(11,14,20,0.8)'; g.strokeText(str, x, yy); }
  g.fillStyle = cor; g.fillText(str, x, yy);
  const w = g.measureText(str).width; g.restore(); return w;
}
export function ponto(x, y, r, cor, alfa = 1, brilho = 0) {
  if (alfa <= 0) return;
  g.save(); g.globalAlpha = alfa;
  if (brilho) {
    const gr = g.createRadialGradient(x, y, 0, x, y, brilho);
    gr.addColorStop(0, cor + '99'); gr.addColorStop(0.35, cor + '33'); gr.addColorStop(1, cor + '00');
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, brilho, 0, 7); g.fill();
  }
  g.fillStyle = cor; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.restore();
}
export function anel(x, y, r, cor, alfa = 1, lw = 2) {
  if (alfa <= 0) return;
  g.save(); g.globalAlpha = alfa; g.strokeStyle = cor; g.lineWidth = lw;
  g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore();
}
export function linha(x1, y1, x2, y2, cor, alfa = 1, lw = 2) {
  if (alfa <= 0) return;
  g.save(); g.globalAlpha = alfa; g.strokeStyle = cor; g.lineWidth = lw; g.lineCap = 'round';
  g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); g.restore();
}
// polilinha de pontos projetados; pontos com v=false (atrás de um astro) interrompem o traço
export function traco(pts, cor, alfa = 1, lw = 4, dash = null) {
  if (alfa <= 0 || pts.length < 2) return;
  g.save(); g.globalAlpha = alfa; g.strokeStyle = cor; g.lineWidth = lw; g.lineJoin = g.lineCap = 'round';
  if (dash) { g.setLineDash(dash); g.lineCap = 'butt'; }
  g.beginPath(); let pen = false;
  for (const p of pts) { if (p.v === false) { pen = false; continue; } pen ? g.lineTo(p.x, p.y) : g.moveTo(p.x, p.y); pen = true; }
  g.stroke(); g.restore();
}

// céu discreto e fixo
let ceu;
export function fundo(estrelas = 0.5) {
  if (!ceu) {
    ceu = document.createElement('canvas'); ceu.width = W; ceu.height = H;
    const c = ceu.getContext('2d'); let a = 16041972;
    const r = () => ((a = (a * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
    for (let i = 0; i < 260; i++) {
      const x = r() * W, y = r() * H, m = Math.pow(r(), 4);
      c.fillStyle = `rgba(242,237,228,${0.12 + 0.5 * m})`; c.beginPath(); c.arc(x, y, 0.6 + 0.8 * m, 0, 7); c.fill();
    }
  }
  g.globalAlpha = 1; g.fillStyle = COR.fundo; g.fillRect(0, 0, W, H);
  if (estrelas > 0) { g.globalAlpha = estrelas; g.drawImage(ceu, 0, 0); g.globalAlpha = 1; }
}

export const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.setClearColor(0, 0);
export const carrega = (u, cor = true) => new THREE.TextureLoader().loadAsync(u).then(t => {
  if (cor) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
});
// latitude e longitude (leste positiva) para o sistema da SphereGeometry
export const ll = (lat, lon, r = 1) => new THREE.Vector3(
  Math.cos(rad(lat)) * Math.cos(rad(lon)), Math.sin(rad(lat)), -Math.cos(rad(lat)) * Math.sin(rad(lon))).multiplyScalar(r);
export async function lua(r, relevo = 1) {
  const [map, normalMap] = await Promise.all([carrega('texturas/lua_cor_4k.jpg'), carrega('texturas/lua_relevo_4k.jpg', false)]);
  return new THREE.Mesh(new THREE.SphereGeometry(r, 192, 96),
    new THREE.MeshStandardMaterial({ map, normalMap, normalScale: new THREE.Vector2(relevo, relevo), roughness: 1 }));
}
export function projeta(v, cam) { const p = v.clone().project(cam); return { x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H }; }
// o ponto v está escondido pela esfera (centro c, raio r) para esta câmera?
export function oculto(v, c, r, cam) {
  let d, o;
  if (cam.isOrthographicCamera) { d = new THREE.Vector3(); cam.getWorldDirection(d); o = v.clone().addScaledVector(d, -1000); }
  else { o = cam.position; d = v.clone().sub(o).normalize(); }
  const L = c.clone().sub(o), tca = L.dot(d), h2 = L.lengthSq() - tca * tca;
  if (h2 >= r * r) return false;
  return v.clone().sub(o).length() > tca - Math.sqrt(r * r - h2) + 0.012 * r;
}
export function pronto(dur, quadro) { window.DUR = dur; window.quadro = i => { quadro(i / FPS); return out.toDataURL('image/jpeg', 1); }; window.OK = true; }
