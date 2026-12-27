import { THREE, W, H, COR, g, s, saida, mix, rad, texto, ponto, anel, linha, traco, fundo, renderer, ll, lua, projeta, pronto } from './comum.js';
const CX = 1352, CY = 540, R = 448;
const cena = new THREE.Scene(), L = await lua(1, 1); cena.add(L);
const cam = new THREE.OrthographicCamera(-CX / R, (W - CX) / R, CY / R, -(H - CY) / R, 0.1, 20);
const sol = new THREE.DirectionalLight('#fff6ea', 4.2); cena.add(sol, new THREE.AmbientLight('#aebfd8', 0.12));
const S = [
  { n: 11, lat: 0.67, lon: 23.47, lugar: 'Mar da Tranquilidade', d: 'jul. 1969', dx: 24, dy: -10 },
  { n: 12, lat: -3.01, lon: -23.42, lugar: 'Oceano das Tormentas', d: 'nov. 1969', dx: -24, dy: 2, al: 'right' },
  { n: 14, lat: -3.65, lon: -17.47, lugar: 'Fra Mauro', d: 'fev. 1971', dx: 0, dy: 56, al: 'center' },
  { n: 15, lat: 26.13, lon: 3.63, lugar: 'Hadley-Apeninos', d: 'jul. 1971', dx: 0, dy: -28, al: 'center' },
  { n: 16, lat: -8.97, lon: 15.50, lugar: 'Descartes', d: 'abr. 1972', dx: 28, dy: 40 },
  { n: 17, lat: 20.19, lon: 30.77, lugar: 'Taurus-Littrow', d: 'dez. 1972', dx: 26, dy: 10 },
];
S.forEach((p, i) => p.t = [3.0, 3.8, 4.6, 5.4, 6.4, 7.6][i]);
const arco = (a, b, u, n = 40) => Array.from({ length: n + 1 }, (_, i) => a.clone().lerp(b, u * i / n).normalize());
const A = ll(-3.01, -23.42).add(ll(-3.65, -17.47)).normalize(), B = ll(26.13, 3.63), C = ll(-8.97, 15.5);

pronto(17, t => {
  // a Lua gira até a face voltada para a Terra (longitude 0, latitude 0 no centro)
  const u = saida(t, 0, 5.2), lon = mix(-62, 0, u), lat = mix(9, 0, u);
  cam.position.copy(ll(lat, lon, 5)); cam.lookAt(0, 0, 0); cam.updateMatrixWorld();
  sol.position.copy(ll(16, mix(-95, -24, u), 5));
  renderer.render(cena, cam);
  fundo(0.45 * s(t, 0, 1));
  g.globalAlpha = s(t, 0, 1.4); g.drawImage(renderer.domElement, 0, 0); g.globalAlpha = 1;
  const pj = v => { const p = projeta(v, cam); p.v = v.dot(cam.position) > 0; return p; };

  texto('Seis pousos', 96, 190, { t: 84, peso: 600, alfa: s(t, 0.6, 1.6), sobe: 24 });
  texto('na mesma face da Lua', 96, 262, { t: 50, peso: 400, cor: COR.cinza, alfa: s(t, 0.9, 1.9), sobe: 24 });

  const tri = s(t, 9.2, 10.2);
  // triângulo sísmico
  const l1 = s(t, 9.4, 10.3), l2 = s(t, 10.1, 11.0), l3 = s(t, 10.8, 11.7);
  const enche = s(t, 11.5, 12.6);
  if (enche > 0) {
    g.save(); g.globalAlpha = 0.24 * enche; g.fillStyle = COR.laranja; g.beginPath();
    [...arco(A, B, 1), ...arco(B, C, 1), ...arco(C, A, 1)].forEach((v, i) => { const p = pj(v); i ? g.lineTo(p.x, p.y) : g.moveTo(p.x, p.y); });
    g.fill(); g.restore();
  }
  for (const [a, b, l] of [[A, B, l1], [B, C, l2], [C, A, l3]]) if (l > 0) traco(arco(a, b, l).map(pj), COR.laranja, 1, 5);

  S.forEach((p, i) => {
    const a = s(t, p.t, p.t + 0.6), rede = [12, 14, 15, 16].includes(p.n), q = pj(ll(p.lat, p.lon));
    if (a <= 0 || !q.v) return;
    const apaga = rede ? 1 : mix(1, 0.45, tri), desc = p.n === 16;
    const cor = desc ? COR.laranja : rede ? '#' + new THREE.Color(COR.branco).lerp(new THREE.Color(COR.laranja), tri).getHexString() : COR.branco;
    const e = saida(t, p.t, p.t + 1.1); anel(q.x, q.y, 10 + 44 * e, cor, (1 - e) * 0.9, 3);
    if (desc) { const e2 = saida(t, p.t + 0.35, p.t + 1.6); anel(q.x, q.y, 10 + 74 * e2, cor, t > p.t + 0.35 ? (1 - e2) * 0.8 : 0, 3); }
    ponto(q.x, q.y, 15 * a, '#0B0E14', 0.55 * apaga);
    if (p.n === 17) anel(q.x, q.y, 9 * a, cor, apaga, 4); else ponto(q.x, q.y, (desc ? 12 : 9) * a, cor, apaga);
    texto(String(p.n), q.x + p.dx, q.y + p.dy, { t: desc ? 44 : 36, peso: 600, cor, al: p.al || 'left', halo: 8, alfa: a * apaga });
    // lista à esquerda
    const y = 372 + i * 58;
    texto(`Apollo ${p.n}`, 96, y, { t: 34, peso: 600, cor, alfa: a, apaga, sobe: 14 });
    texto(p.lugar, 274, y, { t: 34, peso: desc ? 600 : 400, cor: desc ? COR.laranja : COR.branco, alfa: a, apaga, sobe: 14 });
    texto(p.d, 832, y, { t: 32, cor: COR.cinza, al: 'right', alfa: a, apaga, sobe: 14 });
  });
  const c = s(t, 7.0, 7.6) * (1 - s(t, 8.9, 9.4));
  texto('Descartes: 8,97° S, 15,50° L', 96, 800, { t: 40, peso: 600, cor: COR.laranja, alfa: c });
  texto('terras altas, longe dos mares escuros', 96, 850, { t: 34, cor: COR.branco, alfa: c });
  const r = s(t, 9.6, 10.4);
  texto('O triângulo dos sismômetros', 96, 800, { t: 44, peso: 600, cor: COR.laranja, alfa: r, sobe: 16 });
  texto('12 e 14 contam como um só vértice;', 96, 856, { t: 34, alfa: s(t, 10.0, 10.8), sobe: 16 });
  texto('15 e 16 são os outros dois.', 96, 902, { t: 34, alfa: s(t, 10.0, 10.8), sobe: 16 });
  texto('Lados de cerca de 1.100 km', 96, 966, { t: 34, cor: COR.cinza, alfa: s(t, 11.8, 12.6), sobe: 16 });
});
