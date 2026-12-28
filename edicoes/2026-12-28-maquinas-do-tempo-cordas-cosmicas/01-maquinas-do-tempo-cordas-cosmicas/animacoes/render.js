// uso: node render.js cena01.html [quadros|still:1,5,9]  → cena01.mp4 ou cena01_folha.jpg
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),path=require('path'),fs=require('fs');
(async()=>{const f=path.resolve(process.argv[2]),m=process.argv[3]||'',b=await chromium.launch(),n=f.replace(/\.html$/,'');
const mk=async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.error('ERRO',e.message));await p.goto('file://'+f+'?render');await p.waitForFunction('window.ready',{timeout:15000});return p};const p=await mk(),D=await p.evaluate('DURATION');
const g=async(p,t)=>Buffer.from((await p.evaluate(t=>renderAt(t),t)).split(',')[1],'base64');
if(m.startsWith('still:')){let ts=m.slice(6).split(',');if(ts.length<2)ts.push(ts[0]);const fs_=[];for(const[i,t]of ts.entries()){const o=`${n}_s${i}.jpg`;fs.writeFileSync(o,await g(p,+t));fs_.push(o)}
 const cols=Math.min(2,ts.length);execFileSync('ffmpeg',['-y','-loglevel','error',...fs_.flatMap(x=>['-i',x]),'-filter_complex',fs_.map((_,i)=>`[${i}]scale=960:-1[a${i}]`).join(';')+';'+fs_.map((_,i)=>`[a${i}]`).join('')+`xstack=inputs=${ts.length}:layout=${ts.map((_,i)=>`${i%cols*960}_${Math.floor(i/cols)*540}`).join('|')}:fill=black`,`${n}_folha.jpg`]);fs_.forEach(x=>fs.unlinkSync(x));console.log(`${n}_folha.jpg`,'DURATION',D)}
else{const FPS=30,N=Math.round(D*FPS),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',n+'.mp4'],{stdio:['pipe','inherit','inherit']});const s=Date.now();
for(let i=0;i<N;i++){if(!ff.stdin.write(await g(p,i/FPS)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(n+'.mp4',N,'quadros em',(Date.now()-s)/1000,'s')}
await b.close()})();
