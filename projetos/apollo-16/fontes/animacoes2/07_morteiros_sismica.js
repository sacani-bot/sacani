// Onda acustica 2D por diferencas finitas: 114 m/s no regolito e 250 m/s abaixo (Kovach e outros, relatorio cientifico preliminar da Apollo 16).
// Geometria em escala: 5 px por metro, geofones a cada 45 m, carga a 300 m do lancador, camada de 100 m (estimativa do folheto).
const DUR=18.5,NX=560,NZ=230,OX=80,S=5,GY=350,TI=3.2,TE=12.2,DT=.0018,SLOW=2.35,GX=[190,415,640],IX=1690,G0=noiseF(3);let fr=[],tr=[[],[],[]],reg,low,im,ic,terr;
const sy=x=>GY+(G0(x*.004,1)-.5)*26*0+(G0(x*.05,5)-.5)*5;
async function init(){reg=rockTex(W,H,8,'#7C7973',.45,.05,.05);low=rockTex(W,H,18,'#4D4E53',.55,.007,.022);
 const n=NX*NZ;let a=new Float32Array(n),b=new Float32Array(n);const c=new Float32Array(n),dm=new Float32Array(n).fill(1);
 for(let z=0;z<NZ;z++)for(let x=0;x<NX;x++){const v=z<100?114:250;c[z*NX+x]=(v*DT)**2;const e=Math.max(0,40-x,40-(NX-1-x),40-(NZ-1-z));dm[z*NX+x]=Math.exp(-((e*.013)**2))}
 const nf=Math.round((TE-TI)*30)+1,f0=7,sx=OX+IX/S;let step=0;
 for(let f=0;f<nf;f++){const tgt=Math.round(f/30/SLOW/DT);for(;step<tgt;step++){const t=step*DT,u=Math.PI*f0*(t-.17),src=(1-2*u*u)*Math.exp(-u*u);
   for(let z=0;z<NZ-1;z++){const zu=z?z-1:0;for(let x=1;x<NX-1;x++){const i=z*NX+x;a[i]=(2*b[i]-a[i]*dm[i]+c[i]*(b[i-1]+b[i+1]+b[zu*NX+x]+b[i+NX]-4*b[i]))*dm[i]}}
   for(let q=-3;q<=3;q++)for(let z=0;z<4;z++)a[z*NX+sx+q]+=src*Math.exp(-(q*q+z*z)/4)*.05;[a,b]=[b,a]}
  const o=new Float32Array(n);o.set(b);fr.push(o);GX.forEach((g,i)=>tr[i].push(b[NX+OX+g/S]))}
 const pk=fr[Math.round(30*SLOW)];let M=0;for(const q of pk)M=Math.max(M,Math.abs(q));window.GN=1.05/M;tr=tr.map(v=>{const m=Math.max(...v.map(Math.abs));return v.map(q=>q/m)});
 const pr=rng(12);for(const[tx,nn,sm,y0,y1]of[[reg,2600,17,GY,GY+500],[low,240,60,GY+510,H]]){const g=tx.getContext('2d');for(let i=0;i<nn;i++){const s=3+Math.pow(pr(),4)*sm,X=pr()*W,Y=mix(y0,y1,pr());g.save();g.translate(X,Y);g.rotate(pr()*6);g.beginPath();for(let k=0;k<6;k++){const a=(k+pr()*.6)/6*6.283,q=s*(.75+pr()*.4);g.lineTo(Math.cos(a)*q,Math.sin(a)*q*.8)}g.closePath();const v=95+pr()*85;g.fillStyle=tx==low?`rgba(${v*.8},${v*.8},${v*.86},.28)`:`rgba(${v+18},${v+14},${v+6},.8)`;g.fill();g.strokeStyle='rgba(15,15,18,.45)';g.lineWidth=1.5;g.stroke();g.restore()}}
ic=cv(384,146);im=ic.getContext('2d').createImageData(384,146)}
function draw(x,t){x.save();x.globalAlpha=ss(0,.8,t);
 const path=()=>{x.beginPath();x.moveTo(0,H);for(let u=0;u<=W;u+=6)x.lineTo(u,sy(u));x.lineTo(W,H);x.closePath()};
 x.save();path();x.clip();x.drawImage(reg,0,0);x.fillStyle='rgba(11,14,20,.48)';x.fillRect(0,0,W,H);
 const by=u=>GY+500+(G0(u*.01,40)-.5)*16;x.beginPath();x.moveTo(0,H);for(let u=0;u<=W;u+=6)x.lineTo(u,by(u));x.lineTo(W,H);x.closePath();x.save();x.clip();x.drawImage(low,0,0);x.fillStyle='rgba(11,14,20,.45)';x.fillRect(0,0,W,H);x.restore();
 const p=[];for(let u=0;u<=W;u+=6)p.push([u,by(u)]);line(x,p,'#C9C5BC',2.5,.7);
 // onda
 const k=(t-TI)*30;if(k>0){const f=Math.min(fr.length-1,Math.floor(k)),A=fr[f],age=(f/30)/SLOW,gain=Math.sqrt((.12+age)/1.12),d=im.data,fade=1-ss(TE-.9,TE,t);
  if(fade>0){for(let z=0;z<146;z++)for(let i=0;i<384;i++){const v=A[z*NX+OX+i]*gain*window.GN,q=(z*384+i)*4,m=1-Math.exp(-1.9*Math.abs(v)),al=m*m*(3-2*m);if(v>0){d[q]=240;d[q+1]=126;d[q+2]=66}else{d[q]=242;d[q+1]=237;d[q+2]=228}d[q+3]=255*al*(v>0?1:.55)}
  ic.getContext('2d').putImageData(im,0,0);x.save();x.globalAlpha*=fade;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(ic,0,GY-2,1920,730);x.restore()}}
 x.restore();
 const q=[];for(let u=0;u<=W;u+=6)q.push([u,sy(u)]);line(x,q,'#E4DFD5',3,.85);
 // geofones com cabo
 line(x,[[GX[0],GY-4],[GX[2],GY-4]],C.g,3,.8);
 GX.forEach((g,i)=>{const f=Math.max(0,Math.min(fr.length-1,Math.floor(k))),e=k>0?Math.min(1,Math.abs(tr[i][f])*2.2):0;x.fillStyle=lerpC('#D8D3C9','#E8743B',e);x.beginPath();x.moveTo(g-8,GY+4);x.lineTo(g+8,GY+4);x.lineTo(g,GY+34);x.fill();x.beginPath();x.roundRect(g-17,GY-24,34,30,6);x.fill()});
 GX.forEach((g,i)=>txt(x,'geofone '+(i+1),g,GY-50,{size:34,al:'center',a:vis(t,.8)}));
 // carga em queda: gravidade lunar em escala de tela, 45 graus na chegada
 const u=(t-1.7)/(TI-1.7);if(u>0&&u<1){const at=v=>{const s=1-v;return[IX-620*s,GY-620*s+300*s*s]};const tl=[];for(let i=0;i<14;i++)tl.push(at(Math.max(0,u-.2*i/13)));tl.forEach((p,i)=>{if(i)line(x,[tl[i-1],p],C.o,5*(1-i/14)+1,.6*(1-i/14))});const[px,py]=at(u);x.fillStyle=C.w;x.beginPath();x.arc(px,py,9,0,7);x.fill()}
 // poeira do impacto: parabolas sem ar
 const e=t-TI;if(e>0&&e<4.5){const r=rng(6);for(let i=0;i<260;i++){const an=-Math.PI/2+(r()-.5)*1.5,v=70+190*r(),vx=Math.cos(an)*v,vy=Math.sin(an)*v,X=IX+vx*e,Y=GY+vy*e+62*e*e,s=1+r()*2.6;if(Y<GY)x.fillStyle=hex('#D8D3C9',.85),x.fillRect(X,Y,s,s)}const g=x.createRadialGradient(IX,GY,0,IX,GY,90),z=Math.exp(-e*5);g.addColorStop(0,`rgba(255,226,190,${z})`);g.addColorStop(1,'rgba(232,116,59,0)');x.fillStyle=g;x.fillRect(IX-90,GY-90,180,180)}
 x.restore();
 title(x,'Ondas no subsolo da Lua',null,vis(t,.2,1e9));
 txt(x,'23 de maio de 1972: morteiros acionados da Terra',96,204,{size:36,col:C.g,a:vis(t,.5)});
 txt(x,'impacto da carga',W-96,GY-50,{size:36,al:'right',a:vis(t,TI+2.4)});
 // registros
 const v=vis(t,TI+2.2);if(v>0){x.save();x.globalAlpha=v;const f=Math.min(fr.length-1,Math.floor(k));for(let i=0;i<3;i++){const y=112+i*56,xa=1190,wd=W-96-xa,P=[];txt(x,'geofone '+(i+1),1000,y+11,{size:32,col:C.g});line(x,[[xa,y],[W-96,y]],C.g,1,.35);for(let j=0;j<=f;j++)P.push([xa+wd*j/(fr.length-1),y-tr[i][j]*24]);if(P.length>1)line(x,P,C.o,3)}x.restore()}
 // camadas
 const E=vis(t,TE-.6);
 txt(x,'regolito',W-96,GY+110,{size:40,wt:600,al:'right',a:vis(t,.9,TE)*1,bg:hex('#1b1c20',.55)});txt(x,'camada abaixo, mais rígida',W-96,GY+580,{size:40,wt:600,al:'right',a:vis(t,1.1),bg:hex('#1b1c20',.55)});
 if(E>0){const X=1010,k2=ss(TE-.6,TE+.5,t);line(x,[[X,GY+8],[X,mix(GY+8,GY+494,k2)]],C.o,5);line(x,[[X-22,GY+8],[X+22,GY+8]],C.o,5,E);line(x,[[X-22,GY+496],[X+22,GY+496]],C.o,5,ss(TE+.3,TE+.6,t));
  txt(x,'até 100 metros',X+46,GY+262,{size:64,wt:600,col:C.w,a:E,bg:hex('#1b1c20',.7)});txt(x,'de regolito, estimativa de 1972 (folheto)',X+46,GY+318,{size:36,a:E,bg:hex('#1b1c20',.7)});
  const F=vis(t,TE+1.5);line(x,[[96,GY+60],[880,GY+60]],C.b,4,F,[14,10]);txt(x,'cerca de 12 metros',96,GY+124,{size:44,wt:600,col:C.w,a:F,bg:hex('#1b1c20',.7)});txt(x,'no relatório da missão, agosto de 1972',96,GY+176,{size:36,a:F,bg:hex('#1b1c20',.7)})}
 foot(x,'Simulação simplificada, em câmera lenta, distâncias em escala',ss(.6,1.3,t))}
