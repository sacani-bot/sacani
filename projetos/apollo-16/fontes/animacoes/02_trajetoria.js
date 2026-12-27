import { THREE, W, H, COR, g, s, saida, lin, mix, clamp, suave, rad, pchip, texto, ponto, anel, linha, traco, fundo, renderer, carrega, lua, projeta, oculto, pronto } from './comum.js';
// Vista do norte, inclinada. Plano da órbita em x (Terra -> Lua) e y (para cima na tela); em three.js, z = -y.
const TX = -5.2, LX = 5.35, RT = 1.12, RL = 0.62, OT = 1.42, OL = 1.0;
const P = (x, y, h = 0) => new THREE.Vector3(x, h, -y), CT = P(TX, 0), CL = P(LX, 0);
const pol = (cx, r, a) => [cx + r * Math.cos(rad(a)), r * Math.sin(rad(a))];
const bez = (a, b, c, d, u) => a.map((_, i) => (1 - u) ** 3 * a[i] + 3 * (1 - u) ** 2 * u * b[i] + 3 * (1 - u) * u * u * c[i] + u ** 3 * d[i]);
const F = 4.6;
// ida: sai da Terra por baixo (órbita anti-horária) e chega à Lua pela frente dela (por cima), em sentido horário
const i0 = pol(TX, OT, -88), i3 = pol(LX, OL, 112), t0 = [Math.sin(rad(88)), Math.cos(rad(88)) - 0.22], t3 = [Math.sin(rad(112)), -Math.cos(rad(112))];
const ida = u => bez(i0, [i0[0] + F * t0[0], i0[1] + F * t0[1]], [i3[0] - F * t3[0], i3[1] - F * t3[1]], i3, u);
const v0 = pol(LX, OL, -112), v3 = pol(TX, RT * 1.0, 122);
const vt = [-Math.sin(rad(112)), -Math.cos(rad(112))], vf = [-Math.sin(rad(122)), Math.cos(rad(122))];
const volta = u => bez(v0, [v0[0] + F * vt[0], v0[1] + F * vt[1]], [v3[0] - (F + .3) * vf[0], v3[1] - (F + .3) * vf[1]], v3, u);

// marcos: T = horas desde a decolagem (12h54 EST de 16/4); t = segundo do vídeo
const M = [['dec', 0, 1.9], ['tli', 2.56, 4.0], ['loi', 74.48, 7.9], ['pouso', 104.48, 9.9], ['sobe', 175.52, 12.0], ['tei', 200.35, 13.6], ['eva', 218.8, 14.9], ['agua', 265.85, 17.0]];
const T = pchip(M.map(m => m[2]), M.map(m => m[1])), q = Object.fromEntries(M.map(m => [m[0], m[2]]));
const idaU = pchip([q.tli, q.loi], [0, 1]), voltaU = pchip([q.tei, q.eva, q.agua], [0, 0.36, 1]);
// em volta da Terra: 1,5 volta; em volta da Lua: voltas horárias até -112 graus
const angT = t => mix(-88 - 432, -88, Math.pow(lin(t, q.dec, q.tli), 1.15)), rT = t => mix(RT, OT, s(t, q.dec, q.dec + 0.8));
const NV = 5, angL = t => mix(112, -112 - 360 * NV + 0, lin(t, q.loi, q.tei));
const nave = t => t < q.tli ? pol(TX, rT(t), angT(t)) : t < q.loi ? ida(idaU(t)) : t < q.tei ? pol(LX, OL, angL(t)) : volta(voltaU(Math.min(t, q.agua)));

const cena = new THREE.Scene(), L = await lua(RL, 1), dia = await carrega('texturas/terra_2k.jpg');
const terra = new THREE.Mesh(new THREE.SphereGeometry(RT, 128, 64), new THREE.MeshStandardMaterial({ map: dia, roughness: 0.85 }));
terra.position.copy(CT); L.position.copy(CL); L.rotation.y = Math.PI; // longitude 0 voltada para a Terra
const sol = new THREE.DirectionalLight('#fff6ea', 4.4); sol.position.set(-3, 5, 10); // Lua em quarto crescente em 20/4/1972: Sol a 90 graus
cena.add(terra, L, sol, new THREE.AmbientLight('#9fb6e0', 0.16));
const cam = new THREE.PerspectiveCamera(26, W / H, 1, 100);
const sitio = (r = RL) => new THREE.Vector3(Math.cos(rad(-8.97)) * Math.cos(rad(195.5)), Math.sin(rad(-8.97)), -Math.cos(rad(-8.97)) * Math.sin(rad(195.5))).multiplyScalar(r).add(CL);
const arcoOrion = (u, sent) => { // descida e subida em arco, sentido horário
  const a = 195.5 + sent * 100 * (1 - u), r = mix(OL, RL, u); const h = mix(0, Math.sin(rad(-8.97)) * RL, u), c = mix(1, Math.cos(rad(-8.97)), u);
  return new THREE.Vector3(LX + r * c * Math.cos(rad(a)), h, -r * c * Math.sin(rad(a)));
};
const seq = (f, a, b, n) => Array.from({ length: n + 1 }, (_, i) => f(mix(a, b, i / n)));

pronto(20, t => {
  const a = mix(-5, 3, suave(lin(t, 0, 18.4))), el = mix(62, 56, suave(lin(t, 0, 18.4))), D = mix(17.6, 18.1, suave(lin(t, 0, 18.4)));
  const alvo = new THREE.Vector3(-0.1, 0, 0.1);
  cam.position.set(alvo.x + D * Math.cos(rad(el)) * Math.sin(rad(a)), D * Math.sin(rad(el)), alvo.z + D * Math.cos(rad(el)) * Math.cos(rad(a)));
  cam.lookAt(alvo); cam.updateMatrixWorld();
  terra.rotation.y = rad(60 + 14 * Math.min(t, 18.4));
  renderer.render(cena, cam);
  fundo(0.55 * s(t, 0, 1));
  const V = v => { const p = projeta(v, cam); p.v = !(oculto(v, CT, RT, cam) || oculto(v, CL, RL, cam)); return p; };
  const N = ([x, y]) => V(P(x, y));
  // halo da atmosfera
  const ct = projeta(CT, cam), px = projeta(CT.clone().add(new THREE.Vector3(RT, 0, 0)), cam), raio = Math.hypot(px.x - ct.x, px.y - ct.y);
  const cl = projeta(CL, cam);
  g.globalAlpha = s(t, 0.1, 1.2);
  const h = g.createRadialGradient(ct.x, ct.y, raio * 0.96, ct.x, ct.y, raio * 1.16);
  h.addColorStop(0, 'rgba(111,168,220,0.5)'); h.addColorStop(0.35, 'rgba(111,168,220,0.14)'); h.addColorStop(1, 'rgba(111,168,220,0)');
  g.fillStyle = h; g.beginPath(); g.arc(ct.x, ct.y, raio * 1.16, 0, 7); g.fill();
  g.drawImage(renderer.domElement, 0, 0); g.globalAlpha = 1;

  // rota inteira, apenas sugerida
  const guia = 0.3 * s(t, 1.0, 2.0);
  traco(seq(ida, 0, 1, 90).map(N), COR.cinza, guia, 2, [4, 12]); traco(seq(volta, 0, 1, 90).map(N), COR.cinza, guia, 2, [4, 12]);

  // traços percorridos
  if (t > q.dec) traco(seq(x => pol(TX, rT(x), angT(x)), q.dec, Math.min(t, q.tli), 120).map(N), COR.laranja, 0.95, 5);
  if (t > q.tli) traco(seq(x => ida(idaU(x)), q.tli, Math.min(t, q.loi), 140).map(N), COR.laranja, 1, 5);
  if (t > q.loi) traco(seq(x => pol(LX, OL, 112 - x), 0, Math.min(360, 112 - angL(Math.min(t, q.tei))), 120).map(N), COR.branco, 0.8, 4);
  if (t > q.tei) traco(seq(x => volta(voltaU(x)), q.tei, Math.min(t, q.agua), 140).map(N), COR.azul, 1, 5);

  // Orion: desce, fica na superfície, sobe
  const de = s(t, q.pouso - 0.9, q.pouso), su = s(t, q.sobe, q.sobe + 0.9), sp = V(sitio(RL * 1.01));
  if (t > q.pouso - 0.9) traco(seq(u => arcoOrion(u, 1), 0, de, 40).map(V), COR.laranja, 0.9 * (1 - s(t, q.pouso + .6, q.pouso + 1.4)), 3);
  if (t > q.sobe) traco(seq(u => arcoOrion(1 - u, -1), 0, su, 40).map(V), COR.laranja, 0.9 * (1 - s(t, q.sobe + 1.1, q.sobe + 1.8)), 3);
  if (t > q.pouso - 0.9 && t < q.sobe + 0.9) { const o = V(t < q.pouso ? arcoOrion(de, 1) : arcoOrion(1 - su, -1)); ponto(o.x, o.y, 7, COR.laranja, 1, 26); }
  if (t >= q.sobe) ponto(sp.x, sp.y, 6, COR.laranja, 1);

  // nave
  if (t > q.dec && t < q.agua + 0.9) { const n = N(nave(t)); if (n.v) ponto(n.x, n.y, 9, COR.branco, 1 - s(t, q.agua + 0.2, q.agua + 0.9), 40); }

  let uf = 1; while (uf > 0.8 && !N(volta(uf)).v) uf -= 0.002; // último ponto visível antes de passar por trás da Terra
  const chegada = N(volta(uf));
  // marcos com datas
  const evn = volta(voltaU(q.eva));
  // [marco, ponto, nome, data, x, y, alinhamento, cor, início da linha de chamada, numa linha só]
  const E = [
    ['dec', N(pol(TX, RT, -88 - 432)), 'Lançamento', '16/4, 12h54', 96, 806, 'left', COR.laranja, [120, 764]],
    ['tli', N(i0), 'Rumo à Lua', '16/4, 15h28', 474, 610, 'left', COR.laranja, [464, 644]],
    ['loi', N(i3), 'Órbita lunar', '19/4, 15h23', 1590, 316, 'left', COR.laranja, [1606, 378]],
    ['pouso', sp, 'Pouso', '20/4, 21h23', 1100, 316, 'left', COR.laranja, [1500, 380], 1],
    ['sobe', sp, 'Decolagem', '23/4, 20h25', 1100, 366, 'left', COR.laranja, null, 1],
    ['tei', N(v0), 'Volta à Terra', '24/4, 21h15', 1290, 806, 'left', COR.azul, [1470, 764]],
    ['eva', N(evn), 'Mattingly sai da nave', '25/4', 730, 606, 'left', COR.azul, [1000, 562]],
    ['agua', chegada, 'Amerissagem', '27/4, 14h45', 420, 256, 'left', COR.azul, [420, 316]],
  ];
  for (const [k, p, nome, data, x, y, al, cor, ini, uma] of E) {
    const al1 = s(t, q[k] - 0.05, q[k] + 0.55); if (al1 <= 0) continue;
    if (ini) { const f = 1 - 16 / Math.hypot(p.x - ini[0], p.y - ini[1]); linha(...ini, mix(ini[0], p.x, al1 * f), mix(ini[1], p.y, al1 * f), COR.cinza, 0.6 * al1, 2); }
    const e = saida(t, q[k], q[k] + 1.1); if (p.v) { anel(p.x, p.y, 8 + 42 * e, cor, 1 - e, 3); ponto(p.x, p.y, 8, cor, al1); }
    texto(nome, x, y, { t: 36, peso: 600, al, alfa: al1, halo: 10 });
    texto(data, uma ? x + 222 : x, uma ? y : y + 44, { t: 34, cor, al, alfa: al1, halo: 10 });
  }

  texto('Onze dias, ida e volta', 96, 160, { t: 76, peso: 600, alfa: s(t, 0.4, 1.4), sobe: 22 });
  // régua do tempo, em escala
  const x1 = 96, x2 = W - 96, X = T => mix(x1, x2, T / 265.85), y = 930, ra = s(t, 1.0, 1.9), Tn = T(t);
  linha(x1, y, x2, y, COR.cinza, 0.4 * ra, 3);
  if (t > q.dec) {
    linha(x1, y, X(Math.min(Tn, 74.48)), y, COR.laranja, 1, 6);
    if (Tn > 74.48) linha(X(74.48), y, X(Math.min(Tn, 200.35)), y, COR.branco, 1, 6);
    if (Tn > 200.35) linha(X(200.35), y, X(Tn), y, COR.azul, 1, 6);
    ponto(X(Tn), y, 11, COR.branco, 1, 34);
  }
  for (const [T0, T1, tx, k] of [[0, 74.48, 'ida: 3 dias', 'loi'], [74.48, 200.35, 'em órbita da Lua: 5 dias', 'tei'], [200.35, 265.85, 'volta: 3 dias', 'agua']])
    texto(tx, (X(T0) + X(T1)) / 2, y - 26, { t: 32, al: 'center', cor: COR.branco, alfa: s(t, q[k] - 0.7, q[k] + 0.1) });
  // meias-noites (EST): marcas de dia
  for (let d = 17; d <= 27; d++) { const xx = X(11.1 + 24 * (d - 17)); linha(xx, y - 8, xx, y + 8, COR.cinza, 0.5 * ra, 2); }
  const fim = s(t, q.agua + 0.3, q.agua + 1.1);
  texto('Duração: 11 dias, 1 h 51 min', x2, 160, { t: 40, peso: 600, al: 'right', alfa: fim, sobe: 14 });
  texto('Horas de Washington (EST). O folheto imprime 12h45 no lançamento.', x1, 984, { t: 32, cor: COR.cinza, alfa: ra });
  texto('Esquema fora de escala', x2, 984, { t: 32, cor: COR.cinza, al: 'right', alfa: ra });
});
