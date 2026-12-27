// node lib/render.js X.html SAIDA.mp4  |  node lib/render.js X.html PASTA --quadros 1,5,9.5 (PNG 1280px)
// Fila automática: no máximo 3 renders ao mesmo tempo na máquina.
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path'),fs=require('fs'),os=require('os');
const dorme=ms=>new Promise(r=>setTimeout(r,ms));
async function vaga(tipo,n){for(;;){for(let i=0;i<n;i++){const f=path.join(os.tmpdir(),`st-${tipo}-${i}.lock`);try{fs.writeFileSync(f,String(process.pid),{flag:'wx'});process.on('exit',()=>{try{fs.unlinkSync(f)}catch{}});return;}catch{try{process.kill(+fs.readFileSync(f,'utf8'),0)}catch(e){if(e.code==='ESRCH')try{fs.unlinkSync(f)}catch{}}}}await dorme(700+Math.random()*600);}}
for(const s of['SIGINT','SIGTERM'])process.on(s,()=>process.exit(1));
(async()=>{const [html,out,flag,ts]=process.argv.slice(2),FPS=30;const base=path.basename(html,'.html');await vaga(flag?'quadro':'video',flag?2:3);
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
 const pg=await b.newPage({viewport:{width:1280,height:720}});const erro=m=>{console.error('ERRO',m);process.exit(1)};pg.on('pageerror',e=>erro(e.message));pg.on('console',m=>{if(m.type()==='error')erro(m.text())});
 await pg.goto('file://'+path.resolve(html)+'#render');await pg.waitForFunction('window.PRONTO');const dur=await pg.evaluate('DUR');
 if(flag==='--quadros'){fs.mkdirSync(out,{recursive:true});for(const t of ts.split(',')){await pg.evaluate(t=>quadro(t),+t);await pg.screenshot({path:path.join(out,`${base}-${t}.png`)});}console.log('dur',dur);await b.close();process.exit(0);}
 const total=Math.round(dur*FPS),tmp=out.replace(/\.mp4$/,'.parcial.mp4');const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',tmp],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<total;i++)if(!ff.stdin.write(Buffer.from(await pg.evaluate(t=>jpg(t),i/FPS),'base64')))await new Promise(r=>ff.stdin.once('drain',r));
 ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)erro('ffmpeg '+c);fs.renameSync(tmp,out);await b.close();console.log('ok',base,dur+'s');process.exit(0);})();
