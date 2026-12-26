// node lib/render.js ANIM.html SAIDA.mp4   |   node lib/render.js ANIM.html PASTA --quadros 1,5,9.5  (PNG de conferência, 960px)
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path'),fs=require('fs');
(async()=>{const [html,out,flag,ts]=process.argv.slice(2);const FPS=30,N=2;const url='file://'+path.resolve(html)+'#render';
 const b=await chromium.launch();const abre=async()=>{const pg=await b.newPage({viewport:{width:960,height:540}});pg.on('pageerror',e=>{console.error('ERRO',e.message);process.exit(1)});await pg.goto(url);await pg.waitForFunction('window.PRONTO');return pg;};
 const base=path.basename(html,'.html');
 if(flag==='--quadros'){const pg=await abre();fs.mkdirSync(out,{recursive:true});for(const t of ts.split(',')){await pg.evaluate(t=>quadro(t),+t);await pg.screenshot({path:path.join(out,`${base}-${t}.png`)});}console.log('dur',await pg.evaluate('DUR'));await b.close();return;}
 const p0=await abre();const total=Math.round(await p0.evaluate('DUR')*FPS);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-c:v','libx264','-threads','2','-preset','fast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const pgs=[p0];while(pgs.length<N)pgs.push(await abre());
 for(let i=0;i<total;i+=N*4){const lote=await Promise.all(pgs.map((pg,k)=>pg.evaluate(([i,k,N,total,F])=>{const r=[];for(let j=i+k;j<Math.min(i+N*4,total);j+=N)r.push(jpg(j/F));return r;},[i,k,N,total,FPS])));
  for(let j=0;j<4;j++)for(let k=0;k<N;k++)if(lote[k][j]&&!ff.stdin.write(Buffer.from(lote[k][j],'base64')))await new Promise(r=>ff.stdin.once('drain',r));}
 ff.stdin.end();await new Promise(r=>ff.on('close',c=>{if(c)process.exit(c);r()}));await b.close();console.log('ok',out,total/FPS+'s');})();
