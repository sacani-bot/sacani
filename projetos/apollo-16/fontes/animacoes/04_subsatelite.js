import { THREE, W, H, COR, g, s, saida, lin, mix, clamp, suave, rad, pchip, texto, ponto, anel, linha, traco, fundo, renderer, ll, lua, projeta, oculto, pronto } from './comum.js';
// Valores da NASA: soltura com perilúnio de 52 e apolúnio de 66 milhas náuticas (96 e 122 km); o relatório da missão, usado na narração, dá 97 km, inclinação de 169,3 graus
// (retrógrada, 10,7 graus do equador); cerca de 10 km em duas semanas e meia; recuo para perto de 48 km; queda em
// 29/5/1972, 35 dias e 425 voltas depois. Entre esses pontos a curva é esquemática.
const CX = 520, CY = 590, R = 250, KM = 1737.4, EX = 6;
const peri = pchip([0, 17.5, 26, 35, 38], [97, 10, 48, 0, -22]);
const SOMA = 218; // perilúnio + apolúnio: semieixo maior constante
const dia = pchip([2.6, 5.2, 9.2, 11.2, 13.6], [0, 5, 17.5, 26, 35]);
const cena = new THREE.Scene(), L = await lua(1, 1); cena.add(L);
const cam = new THREE.OrthographicCamera(-CX / R, (W - CX) / R, CY / R, -(H - CY) / R, 0.1, 30);
const sol = new THREE.DirectionalLight('#fff6ea', 4.2); cena.add(sol, new THREE.AmbientLight('#aebfd8', 0.16));
const PP = ll(10.2, 111), WW = ll(0, 21), giro = d => rad(mix(-70, 0, suave(clamp(d / 35)))); // direção do perilúnio; movimento para oeste
function pos(nu, d) { // nu: posição na órbita, medida do ponto de queda
  const hp = peri(d), ha = SOMA - hp, a = KM + SOMA / 2, e = (ha - hp) / 2 / a, r = a * (1 - e * e) / (1 + e * Math.cos(nu - giro(d)));
  return PP.clone().multiplyScalar(Math.cos(nu)).addScaledVector(WW, Math.sin(nu)).multiplyScalar(1 + EX * (r - KM) / KM);
}
const FIM = 13.6, VOLTAS = 11, nu = t => (Math.min(t, FIM) - FIM) / (FIM - 2.6) * VOLTAS * 2 * Math.PI;
const O = new THREE.Vector3();
// gráfico
const GX = 1120, GX2 = 1824, GY = 700, GT = 372, gx = d => mix(GX, GX2, d / 35), gy = h => mix(GY, GT, h / 100);
const data = d => { const n = 24 + Math.floor(d + 0.001); return n <= 30 ? `${n} de abril` : `${n - 30} de maio`; };

pronto(18, t => {
  const u = suave(lin(t, 0, 15.5)), lon = mix(28, 74, u), lat = mix(24, 20, u);
  cam.position.copy(ll(lat, lon, 10)); cam.lookAt(0, 0, 0); cam.updateMatrixWorld();
  sol.position.copy(ll(24, lon - 38, 10)); renderer.render(cena, cam);
  fundo(0.5 * s(t, 0, 1));
  g.globalAlpha = s(t, 0, 1.2); g.drawImage(renderer.domElement, 0, 0); g.globalAlpha = 1;
  const V = v => { const p = projeta(v, cam); p.v = !oculto(v, O, 1, cam); return p; };
  const d = dia(t), anelo = (dd, n = 200) => Array.from({ length: n + 1 }, (_, i) => V(pos(i / n * 2 * Math.PI, dd)));
  const orb = s(t, 1.4, 2.4);
  // órbitas passadas, a cada 3 dias
  for (let k = 0; k < d - 0.4; k += 3) traco(anelo(k), COR.cinza, 0.34 * s(d, k + 0.3, k + 2.5), 2);
  traco(anelo(d), COR.laranja, 0.55 * orb, 3);
  // rastro e subsatélite
  if (t > 2.2) {
    const n = 46, f = nu(Math.max(t, 2.6)), vis = s(t, 2.2, 2.7) * (1 - s(t, FIM, FIM + 0.25));
    for (let i = 0; i < n; i++) traco([V(pos(f - (i + 1) * 0.03, d)), V(pos(f - i * 0.03, d))], COR.laranja, vis * (1 - i / n), 6);
    const p = V(pos(f, d)); if (p.v) ponto(p.x, p.y, 9, COR.branco, vis, 36);
  }
  const c = V(PP.clone().multiplyScalar(1.004)), q = s(t, FIM, FIM + 0.4);
  if (q > 0) {
    for (const [a, r] of [[0, 90], [0.3, 60]]) { const e = saida(t, FIM + a, FIM + a + 1.3); if (t > FIM + a) anel(c.x, c.y, 8 + r * e, COR.laranja, 1 - e, 4); }
    ponto(c.x, c.y, 10, COR.laranja, q, 40);
    const lx = 690, ly = 886; linha(c.x + 5, c.y + 14, mix(c.x, lx + 30, q), mix(c.y, ly - 48, q), COR.branco, 0.7 * q, 2);
    texto('Queda no lado oculto', lx, ly, { t: 36, peso: 600, alfa: q, al: 'left' });
    texto('29 de maio de 1972', lx, ly + 46, { t: 34, cor: COR.laranja, alfa: q });
  }

  texto('O satélite que devia durar um ano', 96, 160, { t: 76, peso: 600, alfa: s(t, 0.3, 1.3), sobe: 22 });

  // contador
  const k = s(t, 2.0, 2.8);
  texto(d < 1 ? 'Dia 0' : `Dia ${Math.floor(d + 0.001)}`, GX, 290, { t: 56, peso: 600, alfa: k });
  texto(data(d), GX2, 290, { t: 40, cor: COR.cinza, al: 'right', alfa: k });
  // eixos: só o necessário
  for (const h of [0, 50, 100]) { linha(GX, gy(h), GX2, gy(h), COR.cinza, (h ? 0.22 : 0.7) * k, 2); texto(h === 100 ? '100 km' : String(h), GX - 18, gy(h) + 11, { t: 32, cor: COR.cinza, al: 'right', alfa: k }); }
  texto('Altura do ponto mais baixo da órbita', GX, 756, { t: 32, cor: COR.branco, alfa: k });
  if (t > 2.6) {
    const pts = Array.from({ length: 141 }, (_, i) => i / 140 * d).map(x => ({ x: gx(x), y: gy(peri(x)) }));
    g.save(); g.globalAlpha = 0.13; g.fillStyle = COR.laranja; g.beginPath(); g.moveTo(GX, GY); pts.forEach(p => g.lineTo(p.x, p.y)); g.lineTo(gx(d), GY); g.fill(); g.restore();
    traco(pts, COR.laranja, 1, 5); ponto(gx(d), gy(peri(d)), 10, COR.laranja, 1, 34);
  }
  const m = (x, h, a, t1, dx, dy, al = 'left') => { const w = s(t, a, a + 0.5); if (w > 0) { ponto(gx(x), gy(h), 7, COR.branco, w); texto(t1, gx(x) + dx, gy(h) + dy, { t: 34, peso: 600, alfa: w, al, halo: 8 }); } };
  m(0, 97, 2.8, '97 km', 26, -14); m(17.5, 10, 9.2, '10 km', 0, -26, 'center'); m(26, 48, 11.2, '48 km', 0, -26, 'center');

  // vida planejada e vida real, na mesma escala
  const b = s(t, 14.0, 15.0), y1 = 850, y2 = 916, C1 = GX + 190, larg = GX2 - C1, bar = (y, w, cor) => { g.fillStyle = cor; g.fillRect(C1, y - 26, w, 30); };
  if (b > 0) {
    texto('Planejado', GX, y1, { t: 32, alfa: b }); bar(y1, larg * b, COR.azul); 
    const b2 = s(t, 14.6, 15.4);
    texto('Real', GX, y2, { t: 32, alfa: b2 }); bar(y2, larg * 35 / 365 * b2, COR.laranja);
    texto('35 dias', C1 + larg * 35 / 365 + 18, y2, { t: 34, peso: 600, cor: COR.laranja, alfa: b2 });
    texto('1 ano', GX2, y1 - 40, { t: 34, peso: 600, cor: COR.azul, al: 'right', alfa: b });
  }
  texto('Esquema fora de escala: alturas ampliadas 6 vezes; curva aproximada, a partir de valores da NASA', 96, 1000, { t: 32, cor: COR.cinza, alfa: s(t, 1.6, 2.4) });
});
