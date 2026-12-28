// Renderiza uma animação (arquivo .js com DURACAO e desenha(t)) em MP4 1920x1080.
// Prévia:  node render_anim.js anim.js --quadros 1,4,8 previa.png   (folha com os instantes pedidos)
// Vídeo:   node render_anim.js anim.js saida.mp4 [--fps 30]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
(async () => {
  const a = process.argv.slice(2), op = n => { const i = a.indexOf(n); return i < 0 ? null : a.splice(i, 2)[1]; };
  const quadros = op('--quadros'), fps = +(op('--fps') || 30), [anim, saida] = a;
  if (!anim || !saida) { console.error('uso: render_anim.js anim.js [--quadros 1,4,8] saida'); process.exit(2); }
  const nav = await chromium.launch(), pg = await nav.newPage(); let erro = null;
  pg.on('pageerror', e => erro = e.message);
  await pg.setContent('<!doctype html><meta charset=utf-8><body></body>');
  await pg.addScriptTag({ content: fs.readFileSync(path.join(__dirname, 'base_anim.js'), 'utf8') + '\n' + fs.readFileSync(anim, 'utf8') + '\nwindow.__q=t=>{ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;desenha(t);return cv.toDataURL("image/jpeg",.93)};window.__d=DURACAO;' });
  if (erro) { console.error('ERRO:', erro); process.exit(1); }
  const q = async t => Buffer.from((await pg.evaluate(t => __q(t), t)).split(',')[1], 'base64');
  const args = quadros
    ? ['-f', 'image2pipe', '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=960:-1,tile=2x${Math.ceil(quadros.split(',').length / 2)}`, '-frames:v', '1', saida]
    : ['-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', fps, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida];
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', ...args.map(String)], { stdio: ['pipe', 'inherit', 'inherit'] });
  const fim = new Promise(r => ff.on('close', r)), d = await pg.evaluate(() => __d);
  const ts = quadros ? quadros.split(',').map(Number) : Array.from({ length: Math.round(d * fps) }, (_, i) => i / fps);
  for (const t of ts) if (!ff.stdin.write(await q(t))) await new Promise(r => ff.stdin.once('drain', r));
  ff.stdin.end(); const cod = await fim; await nav.close(); console.log(cod ? 'FALHOU' : `ok ${saida} (${d}s)`); process.exit(cod);
})();
