// Corte esquematico das Planicies Cayley. Hipotese (derrame de lava) e achado (brechas de impacto).
const DUR=19;const N0=noiseF(5),TA=8.0,TI=9.4;let rock,rockD,frags,clasts,basal,mat;
const PL=650;// nivel da planicie
const wall=x=>{const l=ss(300,520,x),r=1-ss(1420,1660,x);return l*r};
const crater=(x,k)=>{const u=(x-170)/118;return k*(Math.abs(u)<1?92*(1-u*u)-18*Math.pow(Math.abs(u),6):-18*Math.exp(-(Math.abs(u)-1)*3.2))};
function base0(x){const h=mix(500,455,ss(200,1700,x))+(N0(x*.008,3)-.5)*70+(N0(x*.04,9)-.5)*14;const b=848+(N0(x*.006,7)-.5)*70+(N0(x*.03,8)-.5)*16;return mix(h,b,wall(x))}
const B=[];
async function init(){for(let x=0;x<=W;x+=4)B.push(base0(x));
 rock=rockTex(W,760,11,'#6E6C68',.55,.009,.013);rockD=rockTex(W,760,21,'#3E3F44',.5,.006,.03);mat=rockTex(W,760,31,'#8A877F',.35,.02,.02);
 const r=rng(42);frags=[];const by=x=>B[Math.round(cl(x,0,W)/4)];
 // empacotamento: amostragem com distancia minima
 const grid=[];let tries=0;while(tries++<26000){const s=Math.pow(r(),2.6)*30+7,x=mix(330,1640,r()),y=mix(PL+4,900,r());if(y+s*.8>by(x)||y-s*.75<PL+2)continue;let ok=true;for(const f of frags)if(Math.abs(f.x-x)<60&&Math.hypot(f.x-x,f.y-y)<(f.s+s)*.86){ok=false;break}if(!ok)continue;
  const n=5+Math.floor(r()*3),v=[];for(let i=0;i<n;i++){const a=(i+r()*.7)/n*6.283;v.push([Math.cos(a)*s*(.75+r()*.35),Math.sin(a)*s*(.68+r()*.3)])}
  const c=r();frags.push({x,y,s,v,col:c<.45?'#B9B5AB':c<.8?'#8F8B83':'#5C5B5B',r0:r()*6,rt:(r()-.5)*9,j:r()})}
 frags.sort((a,b)=>b.y-a.y);frags.forEach((f,i)=>{const q=(PL+230-f.y)/230;const land=TI+1.45+q*2.1+.25*f.j;f.T=Math.min(land-TI-.04,.95+.6*((f.x-300)/1340)+.3*r());f.t0=land-f.T});
 // close da brecha
 clasts=[];let n=0;while(n++<9000){const s=Math.pow(r(),2.2)*74+9,a=r()*6.283,q=Math.sqrt(r())*262,x=Math.cos(a)*q,y=Math.sin(a)*q;let ok=true;for(const f of clasts)if(Math.hypot(f.x-x,f.y-y)<(f.s+s)*.93){ok=false;break}if(!ok)continue;
  const m=5+Math.floor(r()*4),v=[];for(let i=0;i<m;i++){const a=(i+r()*.65)/m*6.283;const k=s*(.82+r()*.24);v.push([Math.cos(a)*k,Math.sin(a)*k])}const c=r();clasts.push({x,y,s,v,col:c<.5?'#CFCABF':c<.8?'#A19C93':'#64625F',a:r()*6})}
}
function poly(x,v,col,s){x.beginPath();v.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=col;x.fill();
 // faces: luz da esquerda e de cima
 x.save();x.clip();const g=x.createLinearGradient(-s,-s,s,s);g.addColorStop(0,'rgba(255,250,240,.38)');g.addColorStop(.45,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(0,0,0,.45)');x.fillStyle=g;x.fillRect(-s*1.3,-s*1.3,s*2.6,s*2.6);
 if(s>16){x.strokeStyle='rgba(0,0,0,.18)';x.lineWidth=Math.max(1.2,s*.04);x.beginPath();x.moveTo(v[0][0],v[0][1]);x.lineTo(s*.08,-s*.06);x.lineTo(v[2][0],v[2][1]);x.moveTo(s*.08,-s*.06);x.lineTo(v[4][0],v[4][1]);x.stroke()}x.restore()}
function inv(x,rot){x.rotate(-rot)}
function ground(x,k,tex=rock){x.beginPath();x.moveTo(0,H);for(let i=0;i<B.length;i++)x.lineTo(i*4,B[i]+crater(i*4,k));x.lineTo(W,H);x.closePath();x.save();x.clip();x.drawImage(tex,0,400,W,680);const g=x.createLinearGradient(0,440,0,H);g.addColorStop(0,'rgba(11,14,20,0)');g.addColorStop(.55,'rgba(11,14,20,.35)');g.addColorStop(1,'rgba(11,14,20,.93)');x.fillStyle=g;x.fillRect(0,400,W,680);x.restore();
 const p=[];for(let i=0;i<B.length;i++)p.push([i*4,B[i]+crater(i*4,k)+1]);line(x,p,'#D9D4CA',3,.75)}
function fill(x,level,rough,cb){x.save();x.beginPath();x.moveTo(300,H);x.lineTo(300,level);for(let u=300;u<=1680;u+=6)x.lineTo(u,level+(N0(u*.03,20)-.5)*rough);x.lineTo(1680,H);x.closePath();x.clip();
 x.beginPath();x.moveTo(0,400);for(let i=0;i<B.length;i++)x.lineTo(i*4,B[i]);x.lineTo(W,400);x.closePath();x.clip();cb();x.restore();
 const p=[];for(let u=300;u<=1680;u+=6){const y=level+(N0(u*.03,20)-.5)*rough;if(y<B[Math.round(u/4)])p.push([u,y])}return p}
function draw(x,t){const a=vis(t,.1),p2=ss(TA-.4,TA+.4,t);
 // horizonte: brilho rasante discreto
 x.save();x.globalAlpha=ss(0,.8,t);
 const imp=ss(TI,TI+.55,t);ground(x,imp);
 // --- hipotese
 const L=mix(880,PL,ss(1.7,4.6,t)),va=(1-p2);
 if(t>1.2&&va>0){x.save();x.globalAlpha*=va;const cool=ss(4.3,6.2,t);
  // conduto
  const top=B[240]+2,cy=mix(H,top,ss(1.1,1.8,t));const cg=x.createLinearGradient(935,0,985,0);const hot=lerpC('#F0A04A','#2E2F33',cool),ed=lerpC('#C4461C','#27282c',cool);cg.addColorStop(0,ed);cg.addColorStop(.5,hot);cg.addColorStop(1,ed);x.fillStyle=cg;x.beginPath();x.moveTo(948+(N0(H*.02,2)-.5)*26,H);for(let y=H;y>=cy;y-=8)x.lineTo(948+(N0(y*.02,2)-.5)*26,y);for(let y=cy;y<=H+8;y+=8)x.lineTo(974+(N0(y*.02,2)-.5)*26,y);x.closePath();x.fill();
  if(t>1.7){const p=fill(x,L,3,()=>{x.drawImage(rockD,0,400,W,680);if(cool<1){x.globalAlpha*=1-cool;const g=x.createLinearGradient(0,L,0,L+230);g.addColorStop(0,'#F2A650');g.addColorStop(.12,'#E8743B');g.addColorStop(1,'#A93A17');x.fillStyle=g;x.fillRect(300,L-5,1400,500);x.globalCompositeOperation='multiply';x.globalAlpha*=.55;x.drawImage(rock,0,400,W,680)}});
   line(x,p,lerpC('#FFD9A0','#B9B7B3',cool),4,.95);
   if(cool<1){x.save();x.globalCompositeOperation='screen';x.globalAlpha*=(1-cool)*.35;const g=x.createLinearGradient(0,L-120,0,L);g.addColorStop(0,'rgba(232,116,59,0)');g.addColorStop(1,'rgba(232,116,59,.8)');x.beginPath();x.moveTo(300,0);for(let i=75;i<=420;i++)x.lineTo(i*4,B[i]);x.lineTo(1680,0);x.clip();x.fillStyle=g;x.fillRect(300,L-120,1380,120);x.restore()}}
  x.restore()}
 // --- achado
 if(t>TA){const land=frags.filter(f=>f.t0+f.T<=t).length/frags.length;
  const lev=mix(885,PL,cl((t-TI-1.4)/2.35));const cool=ss(TI+3.6,TI+5.6,t);
  if(lev<880){const p=fill(x,lev,12,()=>{x.drawImage(mat,0,400,W,680);x.fillStyle='rgba(11,14,20,.22)';x.fillRect(0,400,W,680);if(cool<1){x.globalAlpha*=(1-cool)*.6;x.globalCompositeOperation='multiply';x.fillStyle='#E8743B';x.fillRect(300,600,1400,400)}});
   for(const f of frags){if(t<f.t0+f.T||f.y<lev-90)continue;x.save();x.translate(f.x,f.y);poly(x,f.v,f.col,f.s);x.restore()}
   line(x,p,'#D9D4CA',3,.8*ss(TI+3,TI+3.8,t))}
  else for(const f of frags){if(t<f.t0+f.T)continue;x.save();x.translate(f.x,f.y);poly(x,f.v,f.col,f.s);x.restore()}
  // em voo: parabola com a mesma gravidade para todos
  const G=640;for(const f of frags){const u=t-f.t0;if(u<0||u>=f.T)continue;const x0=170+(f.j-.5)*90,y0=B[42]+20,vy=(f.y-y0-G*f.T*f.T/2)/f.T,px=mix(x0,f.x,u/f.T),py=y0+vy*u+G*u*u/2;const h=1-cl(u/1.1);x.save();x.translate(px,py);x.rotate(f.rt*(u-f.T)*.6);poly(x,f.v,lerpC(f.col,'#F08A48',h*.75),f.s);x.restore()}
  // projetil e clarao
  const k=(t-(TI-.35))/.35;if(k>0&&k<1){const X=mix(-60,170,k),Y=mix(40,B[42],k);const g=x.createLinearGradient(X-120,Y-240,X,Y);g.addColorStop(0,'rgba(242,237,228,0)');g.addColorStop(1,'rgba(242,237,228,.0)');x.save();x.translate(X,Y);poly(x,[[-16,-8],[-4,-18],[14,-12],[18,6],[4,17],[-14,10]],'#B9B5AB',18);x.restore()}
  const fl=t-TI;if(fl>0&&fl<1.1){const R=60+330*(1-Math.exp(-fl*6)),g=x.createRadialGradient(170,B[42],0,170,B[42],R),q=Math.exp(-fl*4.2);g.addColorStop(0,`rgba(255,240,215,${q})`);g.addColorStop(.25,`rgba(240,150,80,${q*.6})`);g.addColorStop(1,'rgba(232,116,59,0)');x.save();x.globalCompositeOperation='screen';x.fillStyle=g;x.fillRect(0,0,700,H);x.restore()}
  // close
  const z=ss(TI+4.3,TI+5.2,t);if(z>0){const cx=1500,cy=330,R=mix(26,232,z),sx=1190,sy=742;x.save();x.globalAlpha=1;
   const d=Math.hypot(cx-sx,cy-sy),ux=(cx-sx)/d,uy=(cy-sy)/d;x.strokeStyle=C.w;x.lineWidth=3;x.beginPath();x.arc(sx,sy,30,0,7);x.stroke();const px=mix(sx,cx,z),py=mix(sy,cy,z);if(d*z>R+30)line(x,[[sx+ux*30,sy+uy*30],[px-ux*R,py-uy*R]],C.w,3);
   x.beginPath();x.arc(px,py,R,0,7);x.save();x.clip();x.translate(px,py);x.scale(R/232,R/232);x.drawImage(mat,-260,-260,760,520);x.fillStyle='rgba(20,20,22,.35)';x.fillRect(-260,-260,520,520);
   const w=1-ss(TI+5.3,TI+7.2,t);x.fillStyle=`rgba(232,116,59,${.85*w+.0})`;x.fillRect(-260,-260,520,520);
   for(const f of clasts){x.save();x.translate(f.x,f.y);poly(x,f.v,f.col,f.s);if(w>0){x.strokeStyle=`rgba(255,190,120,${w*.8})`;x.lineWidth=4;x.stroke()}x.restore()}
   x.restore();x.beginPath();x.arc(px,py,R,0,7);x.strokeStyle=C.w;x.lineWidth=4;x.stroke();x.restore()}}
 x.restore();
 const t1=vis(t,.3,TA,.6),t2=vis(t,TA+.1);
 title(x,'O que se esperava: lava','A planície lisa, vista da órbita, lembrava um derrame vulcânico.',t1);
 title(x,'O que acharam: brechas','',t2);txt(x,'O calor de impactos soldou\nfragmentos de rocha.',96,204,{size:36,col:C.g,a:t2});
 txt(x,'Planícies Cayley',960,L-34,{size:36,al:'center',a:vis(t,5,TA)});
 txt(x,'rocha vulcânica',960,770,{size:36,al:'center',col:C.w,a:vis(t,5.6,TA)});
 txt(x,'impacto',170,690,{size:36,al:'center',a:vis(t,TI+.7,TI+4),bg:hex(C.bg,.0)});
 txt(x,'brecha',1236,300,{size:40,wt:600,al:'right',a:vis(t,TI+5.2),bg:C.bg});
 foot(x,'Esquema fora de escala',ss(.3,1,t))}
