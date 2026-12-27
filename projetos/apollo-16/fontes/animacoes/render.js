// Uso: node render.js 02_trajetoria saida.mp4            (vídeo inteiro)
//      node render.js 02_trajetoria pasta/ 1.0,4.5,12    (só quadros, em segundos)
// Precisa de playwright, ffmpeg e da pasta build do pacote three (variável THREE_BUILD).
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const [, , nome, saida, tempos] = process.argv;
const RAIZES = { '/three/': process.env.THREE_BUILD, '/originais/': path.join(__dirname, '../../originais'), '/': __dirname };
const TIPO = { '.js': 'text/javascript', '.html': 'text/html', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]), k = Object.keys(RAIZES).find(k => u.startsWith(k));
  const f = path.join(RAIZES[k], path.normalize('/' + u.slice(k.length)));
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TIPO[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});
srv.listen(0, '127.0.0.1', async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('console', m => m.type() === 'error' && console.error(m.text()));
  p.on('pageerror', e => console.error(e));
  await p.goto(`http://127.0.0.1:${srv.address().port}/pagina.html?a=${nome}`);
  await p.waitForFunction('window.OK || window.ERRO', null, { timeout: 120000 });
  const er = await p.evaluate('window.ERRO'); if (er) { console.error(er); process.exit(1); }
  const q = async i => Buffer.from((await p.evaluate(i => window.quadro(i), i)).split(',')[1], 'base64');
  if (tempos) {
    fs.mkdirSync(saida, { recursive: true });
    for (const t of tempos.split(',')) fs.writeFileSync(path.join(saida, `${nome}_${(+t).toFixed(1).padStart(4, '0')}.jpg`), await q(Math.round(t * 30)));
  } else {
    const n = Math.round(await p.evaluate('window.DUR') * 30);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-',
      '-vf', 'scale=in_range=pc:in_color_matrix=bt601:flags=accurate_rnd+full_chroma_int+full_chroma_inp,format=gbrp,scale=out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int+bicubic,format=yuv420p',
      '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
      '-threads', '3', '-movflags', '+faststart', '-an', '-map_metadata', '-1', saida], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let i = 0; i < n; i++) { const x = await q(i); if (!ff.stdin.write(x)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 90 === 0) console.log(i, n, Math.round((Date.now() - t0) / 1000) + 's'); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close(); srv.close();
});
