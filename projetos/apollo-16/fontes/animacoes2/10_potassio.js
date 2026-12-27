// Esquema: ions de potassio saem pelo canal a cada batimento e voltam pela bomba. O tracado e desenhado por soma de gaussianas; nao e dado medico.
const DUR=19;let mem,ion;const MY=440,TH=88,TL=7.4,CH=[480,1190],PU=[770,1480];
// batimentos: regulares; depois, com pouco potassio, extra-sistoles (e) e pausas
const BT=[];for(let i=0;i<7;i++)BT.push({t:1.25+i*.98,k:'n'});for(const[t,k]of[[8.15,'b'],[9.15,'b'],[9.72,'e'],[11.35,'b'],[12.1,'b'],[12.66,'e'],[14.45,'b'],[15.6,'b']])BT.push({t,k});
const T1=16.2;
const ga=(u,m,s,a)=>a*Math.exp(-((u-m)**2)/(2*s*s));
function ecg(t){let y=0;for(const b of BT){const u=t-b.t;if(u<-.5||u>.9)continue;if(b.k==='e')y+=ga(u,0,.045,1.15)+ga(u,.13,.05,-.62)+ga(u,.3,.075,-.22);else{y+=ga(u,-.17,.028,.13)+ga(u,-.035,.011,-.13)+ga(u,0,.0135,1)+ga(u,.036,.013,-.26)+(b.k==='n'?ga(u,.27,.05,.29):ga(u,.25,.055,.07)+ga(u,.44,.05,.10))}}return y}
async function init(){// membrana: dupla camada de lipidios
 mem=cv(W+80,170);const x=mem.getContext('2d'),r=rng(3);const ed=[-20,...[...CH,...PU].sort((a,b)=>a-b).flatMap(c=>[c+40-74,c+40+74]),W+100],xs=[];for(let k=0;k<ed.length;k+=2){const n=Math.round((ed[k+1]-ed[k])/27);for(let i=0;i<=n;i++)xs.push(mix(ed[k],ed[k+1],i/n))}for(const s of[-1,1])for(const X of xs){const Y=85+s*50;
  x.strokeStyle='rgba(154,154,150,.55)';x.lineWidth=4;x.lineCap='round';for(const d of[-5,5]){x.beginPath();x.moveTo(X+d,Y-s*8);x.bezierCurveTo(X+d+(r()-.5)*10,Y-s*22,X+d+(r()-.5)*12,Y-s*32,X+d+(r()-.5)*8,Y-s*45);x.stroke()}
  const g=x.createRadialGradient(X-4,Y-5,1,X,Y,13);g.addColorStop(0,'#D9D5CC');g.addColorStop(.6,'#9A9A96');g.addColorStop(1,'#55565A');x.fillStyle=g;x.beginPath();x.arc(X,Y,12.5,0,7);x.fill()}
 ion=cv(72,72);const q=ion.getContext('2d'),g=q.createRadialGradient(28,25,2,36,36,30);g.addColorStop(0,'#FFC79E');g.addColorStop(.45,'#E8743B');g.addColorStop(1,'#A9471B');q.fillStyle=g;q.beginPath();q.arc(36,36,29,0,7);q.fill();q.fillStyle='#1A0D06';q.font='700 32px Inter';q.textAlign='center';q.fillText('K',30,48);q.font='700 24px Inter';q.fillText('+',50,34);
 // ions de fundo
 const p=rng(18);ions=[];const put=(y0,y1,n,sd)=>{let k=0,tr=0;while(k<n&&tr++<4000){const X=60+p()*1800,Y=y0+p()*(y1-y0);if(ions.some(o=>Math.hypot(o.x-X,(o.y-Y)*1.1)<66))continue;if([...CH,...PU].some(c=>Math.abs(c-X)<75)&&sd>0&&Y<590)continue;if(sd<0&&(X<390||(X>420&&X<900)||(X>1040&&X<1640)))continue;if(sd>0&&X<400&&Y<604)continue;ions.push({x:X,y:Y,sd,a:p()*6,b:p()*6,w:.5+p()*.5,q:p(),k});k++}};put(560,690,34,1);put(268,326,4,-1)}
let ions=[];
function prot(x,cx,col,lab,open,a){// proteina em corte: dois lobulos com poro
 x.save();x.translate(cx,MY);for(const s of[-1,1]){const w=15+open*7;x.beginPath();x.moveTo(s*w,-34);x.bezierCurveTo(s*(w+8),-86,s*62,-84,s*60,-40);x.bezierCurveTo(s*56,-10,s*56,10,s*60,40);x.bezierCurveTo(s*62,84,s*(w+8),86,s*w,34);x.bezierCurveTo(s*(w-3),14,s*(w-3),-14,s*w,-34);const g=x.createLinearGradient(-62,-80,62,80);g.addColorStop(0,lerpC(col,'#FFFFFF',.35));g.addColorStop(.5,col);g.addColorStop(1,lerpC(col,'#0B0E14',.6));x.fillStyle=g;x.fill();x.strokeStyle='rgba(11,14,20,.6)';x.lineWidth=2;x.stroke()}x.restore()}
function path(P,u){// Catmull-Rom com paradas suaves
 u=cl(u)*(P.length-1);const i=Math.min(P.length-2,Math.floor(u)),f=u-i,g=j=>P[cl(j,0,P.length-1)],[a,b,c,d]=[g(i-1),g(i),g(i+1),g(i+2)];return[0,1].map(k=>.5*((2*b[k])+(-a[k]+c[k])*f+(2*a[k]-5*b[k]+4*c[k]-d[k])*f*f+(-a[k]+3*b[k]-3*c[k]+d[k])*f*f*f))}
const wob=(x,y,t,i)=>[x+7*Math.sin(t*.9+i*2.1),y+6*Math.sin(t*1.15+i*1.3)];
function draw(x,t){if(t>16.6){const u=Math.min(1,(t-16.6)/.9);t=16.6+.9*(u-u*u/2)}// respiro final parado
 const a=ss(.1,.9,t),lo=ss(TL-.5,TL+1.2,t);x.save();x.globalAlpha=a;
 // interior da celula levemente mais claro
 const g=x.createLinearGradient(0,MY,0,740);g.addColorStop(0,'rgba(154,154,150,.13)');g.addColorStop(1,'rgba(154,154,150,0)');x.fillStyle=g;x.fillRect(0,MY,W,300);
 let last=null,beat=0;for(const b of BT){const u=t-b.t;if(u>=0&&u<.5)beat=Math.max(beat,Math.exp(-u*7))}
 x.drawImage(mem,-40,MY-85);if(beat>0){x.save();x.globalCompositeOperation='screen';x.globalAlpha*=beat*.35;x.drawImage(mem,-40,MY-85);x.restore()}
 const op=c=>{let o=0;for(const b of BT){const u=t-b.t;o=Math.max(o,ss(.02,.12,u)*(1-ss(.45,.65,u)))}return o};const o=op();
 for(const c of CH)prot(x,c,C.b,'',o);for(const c of PU)prot(x,c,'#8C8A84','',0);
 // ions de fundo: parte some quando o nivel cai
 const di=(X,Y,al=1,s=1)=>{if(al<=0)return;x.save();x.globalAlpha*=al;x.drawImage(ion,X-23*s,Y-23*s,46*s,46*s);x.restore()};
 ions.forEach((q,i)=>{const gone=q.sd>0?q.k%5<3:q.k<3;const f=gone?ss(TL-.6+q.q*1.4,TL+.5+q.q*1.4,t):0;const[X,Y]=wob(q.x,q.y,t,i);di(X,Y,1-f,1-.4*f)});
 // ions em transito: saem pelo canal (a favor do gradiente) e voltam pela bomba
 for(let c=0;c<2;c++)for(let j=0;j<3;j++){const id=100+c*7+j,hx=CH[c]+[-70,0,70][j],hy=552+(j==1?22:0),cx=CH[c],px=PU[c];let pos=wob(hx,hy,t,id),al=1;const low=j!=1;
  for(const b of BT){const u=t-b.t-.05-.13*j;const isL=b.k!=='n';if(u<0||u>.95||(isL&&low))continue;
   const h=wob(hx,hy,t,id),ox=mix(cx,px,.42)+(j-1)*34;
   const P=[h,[cx,MY+82],[cx,MY],[cx,MY-88],[ox,MY-128-(j%2)*8],[px,MY-88],[px,MY],[px,MY+92],[mix(px,hx,.45),MY+130],h];const T=.93;pos=path(P,ss(0,T,u)*.35+.65*cl(u/T))}
  if(low)al=1-ss(TL-.3+.2*j,TL+.7+.2*j,t);di(pos[0],pos[1],al)}
 txt(x,'fora da célula',96,318,{size:34,col:C.w,bg:C.bg});txt(x,'dentro da célula',96,556,{size:34,col:C.w,bg:'#1d2025'});
 txt(x,'canal de potássio',CH[1],272,{size:34,col:C.b,al:'center',bg:C.bg,a:vis(t,.8,6.2)});txt(x,'bomba',PU[1],272,{size:34,col:'#B9B7B1',al:'center',bg:C.bg,a:vis(t,.8,6.2)});
 // tracado
 const X0=96,X1=W-96,Y0=900,ky=122,X=u=>X0+(X1-X0)*(u-.5)/(T1-.5);
 x.save();x.globalAlpha*=.13;x.strokeStyle=C.g;x.lineWidth=1;for(let u=X0;u<=X1+1;u+=36){x.beginPath();x.moveTo(u,756);x.lineTo(u,972);x.stroke()}for(let v=756;v<=973;v+=36){x.beginPath();x.moveTo(X0,v);x.lineTo(X1,v);x.stroke()}x.restore();
 const e=Math.min(t,T1),A=[],B=[];for(let u=.5;u<=e;u+=1/240){const p=[X(u),Y0-ky*ecg(u)];if(u<=TL)A.push(p);if(u>=TL)B.push(p)}
 if(A.length>1)line(x,A,C.w,4.5);if(B.length>1)line(x,B,C.o,4.5);const l=B.length?B[B.length-1]:A[A.length-1];if(l&&t<T1+.4){x.save();x.globalAlpha*=1-ss(T1,T1+.4,t);x.fillStyle=C.w;x.beginPath();x.arc(l[0],l[1],8,0,7);x.fill();x.restore()}
 x.restore();
 title(x,'Potássio e o ritmo do coração',null,vis(t,.2));
 txt(x,'Com potássio suficiente, o batimento é regular.',96,204,{size:36,col:C.g,a:vis(t,.5,TL-.2)});txt(x,'Com pouco potássio, o estímulo enfraquece e o ritmo pode falhar.',96,204,{size:36,col:C.o,a:vis(t,TL+.1)});
 txt(x,'Esquema fora de escala, não é dado médico real',W-96,1030,{size:32,col:C.w,al:'right',a:.75*ss(.4,1,t)});txt(x,'traçado cardíaco',96,1030,{size:32,col:C.g,a:ss(.6,1.2,t)})}
