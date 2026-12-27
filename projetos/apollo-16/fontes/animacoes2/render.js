// uso: node render.js 05_tvc saida.mp4          renderiza o filme
//      node render.js 05_tvc pasta/ 1 3.5 8     so quadros PNG nesses instantes
const path=require('path'),fs=require('fs'),{spawn}=require('child_process');
let pw;try{pw=require('playwright')}catch{pw=require(path.join(path.dirname(process.execPath),'../lib/node_modules/playwright'))}
(async()=>{const[,,nome,out,...ts]=process.argv;const b=await pw.chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>{console.error(e);process.exit(1)});p.on('console',m=>console.log(m.text()));
fs.writeFileSync(path.join(__dirname,'.'+nome+'.html'),`<meta charset=utf8><body style="margin:0"><script src=lib.js></script><script src=${nome}.js></script>`);
await p.goto('file://'+path.join(__dirname,'.'+nome+'.html'));fs.unlinkSync(path.join(__dirname,'.'+nome+'.html'));
const dur=await p.evaluate(async()=>{for(const w of[400,500,600,700])await document.fonts.load(w+' 40px Inter');mkGrain();await init();window.F=cv(W,H);window.X=F.getContext('2d');window.shot=(t,q)=>{X.globalAlpha=1;X.fillStyle=C.bg;X.fillRect(0,0,W,H);X.save();draw(X,t);X.restore();X.drawImage(grain,0,0);return F.toDataURL('image/'+(q?'jpeg':'png'),1).split(',')[1]};return DUR});
if(ts.length){for(const t of ts)fs.writeFileSync(path.join(out,nome+'_'+t+'.png'),Buffer.from(await p.evaluate(t=>shot(t),+t),'base64'));await b.close();return}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','20','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-an','-threads','2',out],{stdio:['pipe','inherit','inherit']});
const N=Math.round(dur*30);for(let i=0;i<N;i++){const d=Buffer.from(await p.evaluate(t=>shot(t),i/30),'base64');if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(nome,dur+'s ok')})().catch(e=>{console.error(e);process.exit(1)});
