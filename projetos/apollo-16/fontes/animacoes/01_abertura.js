import { THREE, W, H, COR, g, s, saida, lin, mix, clamp, suave, rad, pchip, texto, ponto, linha, fundo, renderer, carrega, out, pronto } from './comum.js';
// As oito páginas flutuam em profundidade; a câmera percorre da 7 à 2 e termina na capa.
const nomes = ['a_p1', 'b_p2', 'c_p3', 'd_p4', 'e_p5', 'f_p6', 'g_p7', 'h_p8'];
const tex = await Promise.all(nomes.map(n => carrega(`originais/${n}.jpg`)));
tex.forEach(t => { t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 16; });
const cena = new THREE.Scene(); cena.fog = new THREE.Fog(COR.fundo, 5, 17);
const LP = 1.52, AP = 2;
//        x      y      z     giro y  giro z  curva
const Q = [
  [0.0, 0.0, 0.0, 0, 0, 0.0],
  [-4.36, 0.12, -1.7, 0.1, 0, 0.05],
  [-2.85, 0.138, -1.7, -0.1, 0, 0.05],
  [-6.5, -0.42, -0.2, 0.26, 0.03, 0.1],
  [-7.9, 0.72, -3.4, 0.12, -0.03, 0.1],
  [-9.0, -0.35, -1.0, 0.24, -0.02, 0.1],
  [-11.1, 0.28, -2.2, 0.2, 0.03, 0.1],
  [-13.2, -0.6, -4.4, 0.3, -0.02, 0.1],
];
const folhas = Q.map((q, i) => {
  const G = new THREE.PlaneGeometry(LP, AP, 40, 1), p = G.attributes.position;
  for (let k = 0; k < p.count; k++) { const x = p.getX(k) / (LP / 2); p.setZ(k, q[5] * (x * x - 0.4) * 0.5); }
  G.computeVertexNormals();
  const m = new THREE.Mesh(G, new THREE.MeshLambertMaterial({ map: tex[i], side: THREE.DoubleSide }));
  m.position.set(q[0], q[1], q[2]); m.rotation.set(0, q[3], q[4]); cena.add(m); return m;
});
// a capa vem por último e fica à direita do título
const sol = new THREE.DirectionalLight('#fff3e2', 2.35); sol.position.set(-3, 4, 7); cena.add(sol, new THREE.AmbientLight('#b9c6dd', 0.55));
const cam = new THREE.PerspectiveCamera(33, W / H, 0.1, 60);
const K = { t: [0, 3.2, 6.6, 9.6, 11.6], x: [-11.2, -8.0, -3.9, -0.95, -0.78], y: [0.1, -0.05, 0.12, 0.02, 0], z: [2.5, 3.4, 2.9, 3.9, 4.35], ax: [-10.6, -7.4, -3.75, -0.85, -0.78] };
const cx = pchip(K.t, K.x), cy = pchip(K.t, K.y), cz = pchip(K.t, K.z), ax = pchip(K.t, K.ax);
const buf = document.createElement('canvas'); buf.width = W; buf.height = H; const b = buf.getContext('2d');
const po = Array.from({ length: 90 }, (_, i) => { const r = n => { const v = Math.sin(i * 127.1 + n * 311.7) * 43758.5453; return v - Math.floor(v); }; return [mix(-14, 4, r(1)), mix(-1.6, 1.6, r(2)), mix(-4, 2.4, r(3)), r(4)]; });
const AM = 14; // amostras por quadro: borrão de movimento e profundidade de campo

function desenha(t, j) {
  const tt = clamp(t + (j / AM - 0.5) * 0.5 / 30, 0, 15), w = suave(lin(tt, 0, 11.6));
  // tempo da câmera com partida e chegada suaves
  const tc = 11.6 * mix(lin(tt, 0, 11.6), w, 0.55);
  folhas.forEach((m, i) => {
    const q = Q[i], f = Math.sin(tt * 0.5 + i * 1.7), calma = 1 - s(tt, 10.8, 13.3);
    m.position.y = q[1] + 0.03 * f * (i ? 1 : calma); m.rotation.z = q[4] + 0.008 * Math.cos(tt * 0.4 + i) * (i ? 1 : 0);
    if (i === 0) { const c = s(tt, 6.2, 10.2); m.position.z = mix(-2.6, 0, c); m.position.x = mix(0.9, 0.0, c); m.rotation.y = mix(-0.55, -0.09, c); }
    const some = i ? 1 - s(tt, 8.7, 10.4) : 1; m.material.color.setScalar(some); m.material.emissive.set(COR.fundo).multiplyScalar(1 - some); m.visible = some > 0.003;
  });
  const a = j * 2.39996, r = 0.011 * Math.sqrt((j + 0.5) / AM);
  const C = new THREE.Vector3(cx(tc), cy(tc), cz(tc)), F = new THREE.Vector3(ax(tc), cy(tc) * 0.9, 0);
  const foco = mix(-1.4, 0, s(tt, 7, 10)); // plano em foco
  const dir = F.clone().sub(C), alvo = C.clone().addScaledVector(dir, (C.z - foco) / (C.z - F.z));
  cam.position.set(C.x + r * Math.cos(a), C.y + r * Math.sin(a), C.z); cam.lookAt(alvo); cam.updateMatrixWorld();
  renderer.render(cena, cam);
}
pronto(15, t => {
  b.globalAlpha = 1; b.fillStyle = COR.fundo; b.fillRect(0, 0, W, H);
  g.globalAlpha = 1;
  const parado = t > 13.5;
  for (let j = 0; j < AM; j++) {
    desenha(parado ? 13.5 : t, j);
    // média progressiva das amostras
    g.globalAlpha = 1; fundo(0.35); g.drawImage(renderer.domElement, 0, 0);
    b.globalAlpha = 1 / (j + 1); b.drawImage(out, 0, 0);
  }
  g.globalAlpha = 1; g.drawImage(buf, 0, 0);
  // poeira em suspensão
  for (const [x, y, z, k] of po) {
    const p = new THREE.Vector3(x + 0.06 * Math.min(t, 13.5) * (k - 0.5), y, z).project(cam); if (p.z > 1 || p.z < -1) continue;
    ponto((p.x + 1) / 2 * W, (1 - p.y) / 2 * H, mix(1, 2.6, k), COR.branco, 0.2 * k * (1 - s(t, 9, 11)));
  }
  // entrada a partir do escuro
  g.globalAlpha = 1 - s(t, 0, 1.3); g.fillStyle = COR.fundo; g.fillRect(0, 0, W, H); g.globalAlpha = 1;
  const x = 96;
  texto('Apollo 16:', x, 470, { t: 148, peso: 700, alfa: s(t, 10.2, 11.4), sobe: 30 });
  texto('expedição', x, 598, { t: 100, peso: 500, alfa: s(t, 10.6, 11.8), sobe: 30 });
  texto('a Descartes', x, 710, { t: 100, peso: 500, alfa: s(t, 10.8, 12.0), sobe: 30 });
  const l = s(t, 11.5, 12.6); if (l > 0) linha(x + 3, 776, x + 3 + 150 * l, 776, COR.laranja, 1, 6);
  texto('Folheto da NASA de 1972, em oito páginas', x, 846, { t: 34, cor: COR.cinza, alfa: s(t, 11.9, 12.9), sobe: 16 });
});
