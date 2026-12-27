// Fonte dos numeros: Apollo 16 Mission Report (MSC-07230, ago. 1972), secoes 3 e 14.1.10, fig. 14-11: 2,4 Hz, +-1 grau; atraso de 5 3/4 h, tres revolucoes.
const DUR=19.5;let noz,base,moon;const T0=1.8,D1=2,D2=1.9,D3=3.6,TT=D1+D2+D3;
const cmd=s=>s<0?0:s<D1?2:s<D1+D2?-2:0;
function step(s,wn,z){if(s<0)return 0;const wd=wn*Math.sqrt(1-z*z);return 1-Math.exp(-z*wn*s)*(Math.cos(wd*s)+z*wn/wd*Math.sin(wd*s))}
const main=s=>2*step(s,16,.85)-4*step(s-D1,16,.85)+2*step(s-D1-D2,16,.85);
const w=2*Math.PI*2.4;
function back(s){if(s<0)return 0;let r=2*step(s,16,.85)-4*step(s-D1,16,.85)+2*step(s-D1-D2,16,.85);
 if(s<D1)r+=ss(0,.25,s)*Math.exp(-1.5*s)*1.05*Math.sin(w*s-1.6);else if(s<D1+D2)r+=0;
 if(s>D1+D2){const u=s-D1-D2;r+=(1-Math.exp(-3.2*u))*Math.sin(w*u-1.2)}return r}
async function init(){moon=sphere(await img('tex/lua.jpg'),560,0,89,[-.75,.25,.6],{exp:1.5});
 noz=GL(SDF+`float prof(float y){// y=0 pivo; bocal para baixo
 float k=clamp((-y-.12)/1.55,0.,1.);return .15+.60*pow(k,.62)-.0*k;}
 float map(vec3 p,out float m){float r=length(p.xz);m=0.;float pr=prof(p.y);float sh=abs(r-pr)-.012;sh*=.62;sh=max(sh,p.y+.12);sh=max(sh,-p.y-1.67);float d=sh;
 float y=-p.y;float rb=1e9;for(int i=0;i<5;i++){float yy=.42+float(i)*.29;vec2 q=vec2(r-prof(-yy)-.012,y-yy);rb=min(rb,length(max(abs(q)-vec2(.012,.012),0.))-.006);}
 vec2 q=vec2(r-prof(-1.67),y-1.665);rb=min(rb,length(q)-.022);if(rb<d){d=rb;m=1.;}
 float ch=sdCyl(p,vec3(0,-.16,0),vec3(0,.3,0),.2)-.02;if(ch<d){d=ch;m=2.;}
 float fl=min(sdCyl(p,vec3(0,.02,0),vec3(0,.06,0),.27),sdCyl(p,vec3(0,.2,0),vec3(0,.24,0),.27))-.005;if(fl<d){d=fl;m=1.;}
 for(int i=0;i<8;i++){float a=float(i)*.7854+.3;vec2 c=vec2(cos(a),sin(a));float pp=sdCap(p,vec3(c.x*.245,-.1,c.y*.245),vec3(c.x*.245,.3,c.y*.245),.018);if(pp<d){d=pp;m=1.;}}
 return d;}
 vec3 nor(vec3 p){float m;vec2 e=vec2(.0015,0);return normalize(vec3(map(p+e.xyy,m)-map(p-e.xyy,m),map(p+e.yxy,m)-map(p-e.yxy,m),map(p+e.yyx,m)-map(p-e.yyx,m)));}
 float sha(vec3 p,vec3 l){float m,t=.03,s=1.;for(int i=0;i<40;i++){float d=map(p+l*t,m);s=min(s,10.*d/t);t+=clamp(d,.01,.1);if(s<.01||t>2.5)break;}return clamp(s,0.,1.);}
 void main(){vec4 A=vec4(0);for(int k=0;k<9;k++){vec2 q=(gl_FragCoord.xy+vec2(k%3,k/3)/3.-.33)/R.y;q.x-=.5*R.x/R.y;q.y-=.84;q*=2.15;
 float el=-.2;vec3 rd=vec3(0,-sin(el),-cos(el)),up=vec3(0,cos(el),-sin(el)),ro=vec3(q.x,0,0)+up*q.y-rd*4.;float t=2.,m;bool hit=false;for(int i=0;i<140;i++){float d=map(ro+rd*t,m);if(d<.0008){hit=true;break;}t+=d*.9;if(t>6.5)break;}
 if(!hit)continue;vec3 p=ro+rd*t,n=nor(p);if(dot(n,rd)>0.)n=-n;map(p,m);float r=length(p.xz);bool ins=m<.5&&r<prof(p.y);
 vec3 al=m<.5?vec3(.20,.19,.19):m<1.5?vec3(.42,.40,.38):vec3(.5,.47,.42);if(m<.5)al*=.8+.35*smoothstep(-1.7,-.2,p.y);if(ins)al=vec3(.10,.085,.08);
 vec3 l=normalize(vec3(-.7,.35,.75));float s=sha(p+n*.004,l);float df=max(dot(n,l),0.)*s;vec3 hv=normalize(l-rd);float sp=pow(max(dot(n,hv),0.),38.)*s;float rim=pow(1.-max(dot(n,-rd),0.),3.)*max(n.x,0.);
 vec3 c=al*(df*2.3+.10)+sp*.55*vec3(1.,.95,.88)+rim*vec3(.10,.16,.24)*1.3+al*max(dot(n,vec3(.8,-.3,.4)),0.)*.22*vec3(.7,.85,1.);
 A+=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}O=A/9.;}`,760,760)(0,{},40);
 base=GL(SDF+`float map(vec3 p,out float m){m=0.;float r=length(p.xz);float d=sdCyl(p,vec3(0,.03,0),vec3(0,1.6,0),1.08);float a=atan(p.z,p.x);
  float g=abs(fract(a/6.28318*24.)-.5);d+=.006*smoothstep(.46,.5,g);
  float hs=sdCyl(p,vec3(0,-.02,0),vec3(0,.05,0),1.1)-.004;if(hs<d){d=hs;m=1.;}
  float sk=max(abs(length(vec2(r,(p.y-.35)*1.3))-.60)-.02,p.y-.0);sk=max(sk,-(r-.30));if(sk*.8<d){d=sk*.8;m=2.;}return d;}
 vec3 nor(vec3 p){float m;vec2 e=vec2(.002,0);return normalize(vec3(map(p+e.xyy,m)-map(p-e.xyy,m),map(p+e.yxy,m)-map(p-e.yxy,m),map(p+e.yyx,m)-map(p-e.yyx,m)));}
 void main(){vec4 A=vec4(0);for(int k=0;k<9;k++){vec2 q=(gl_FragCoord.xy+vec2(k%3,k/3)/3.-.33)/R.y;q.x-=.5*R.x/R.y;q.y-=.475;q*=.768;
 float el=-.2;vec3 rd=vec3(0,-sin(el),-cos(el)),up=vec3(0,cos(el),-sin(el)),ro=vec3(q.x*1.,0,0)+up*q.y-rd*4.;float t=1.5,m;bool hit=false;for(int i=0;i<120;i++){float d=map(ro+rd*t,m);if(d<.0008){hit=true;break;}t+=d*.9;if(t>7.)break;}
 if(!hit)continue;vec3 p=ro+rd*t,n=nor(p);map(p,m);vec3 al=m<.5?vec3(.62,.63,.65):m<1.5?vec3(.35,.34,.33):vec3(.5,.4,.27);
 vec3 l=normalize(vec3(-.7,.35,.75));float df=max(dot(n,l),0.);vec3 hv=normalize(l-rd);float sp=pow(max(dot(n,hv),0.),26.);
 vec3 c=al*(df*1.05+.07)+sp*.35+al*max(dot(n,vec3(.8,-.3,.4)),0.)*.16*vec3(.7,.85,1.);A+=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.);}O=A/9.;}`,780,260)(0,{},40)}
const S=[330,1.55];
function col(x,cx,t,name,sub,f,c,a){const s=t-T0,ang=f(s),px=cx,py=345;x.save();x.globalAlpha*=a;
 txt(x,name,cx-384,244,{size:40,wt:600,col:c});
 x.drawImage(base,cx-240,264,480,160);
 // eixo e leque
 const L=330;x.save();x.beginPath();x.rect(cx-384,353,768,370);x.clip();
 line(x,[[px,py],[px,py+L+30]],C.g,2,.55,[10,10]);
 x.translate(px,py);x.rotate(-ang*5*Math.PI/180);x.drawImage(noz,-190,-.16*380,380,380);x.restore();
 // ponta do eixo do bocal
 const an=ang*5*Math.PI/180,tip=[px+Math.sin(an)*(L+36),py+Math.cos(an)*(L+36)];
 x.strokeStyle=hex(C.g,.6);x.lineWidth=2;x.beginPath();x.arc(px,py,L+36,Math.PI/2-.26,Math.PI/2+.26);x.stroke();
 x.fillStyle=c;x.beginPath();x.arc(tip[0],tip[1],9,0,7);x.fill();
 // grafico
 const x0=cx-300,x1=cx+384,y0=830,ky=34,X=u=>x0+(x1-x0)*(u+.4)/(TT+.6),Y=v=>y0-v*ky;
 for(const v of[-2,0,2]){line(x,[[x0,Y(v)],[x1,Y(v)]],C.g,1,.35);txt(x,(v>0?'+':v<0?'−':'')+Math.abs(v)+'°',x0-16,Y(v)+11,{size:32,col:C.g,al:'right'})}
 const e=Math.min(s,TT),P=[],Q=[];for(let u=-.4;u<=e;u+=1/120){P.push([X(u),Y(f(u))]);Q.push([X(u),Y(cmd(u))])}
 if(P.length>1){line(x,Q,C.w,3,.75,[9,8]);line(x,P,c,5);const q=P[P.length-1];x.fillStyle=c;x.beginPath();x.arc(q[0],q[1],8,0,7);x.fill()}
 x.restore()}
function draw(x,t){const A=vis(t,.1,11.6,.7),B=vis(t,11.5,1e9,.8);
 if(A>0){x.save();x.globalAlpha=A;title(x,'Um bocal, dois sistemas de comando');
  line(x,[[960,250],[960,960]],C.g,1,.3);
  col(x,96+384,t,'Sistema principal','',main,C.b,1);col(x,W-96-384,t,'Sistema reserva','',back,C.o,1);
  // legenda
  line(x,[[96,1010],[150,1010]],C.w,3,.8,[9,8]);txt(x,'comando',166,1021,{size:32,col:C.g});line(x,[[340,1010],[394,1010]],C.b,5);line(x,[[404,1010],[458,1010]],C.o,5);txt(x,'resposta do bocal',474,1021,{size:32,col:C.g});
  txt(x,'Esquema fora de escala. Teste sem ignição, giro ampliado 5 vezes.',W-96,1021,{size:32,col:C.g,al:'right'});
  txt(x,'segue o comando e para',180,956,{size:36,col:C.w,a:vis(t,T0+1.2)});
  txt(x,'oscila ±1°, 2,4 vezes por segundo',1140,956,{size:36,col:C.w,a:vis(t,T0+D1+D2+.7)});
  x.restore()}
 if(B>0){x.save();x.globalAlpha=B;const cx=560,cy=590,R=370,k=ss(12.3,16.4,t),hrs=5.75*k,an=h=>-Math.PI/2+h/12*2*Math.PI;
  title(x,'A espera pelo pouso');
  x.drawImage(moon,cx-190,cy-190,380,380);
  // orbitas: tres voltas
  const ro=226,ph=-Math.PI/2+3*2*Math.PI*k;x.strokeStyle=hex(C.g,.45);x.lineWidth=2;x.beginPath();x.arc(cx,cy,ro,0,7);x.stroke();
  for(let i=0;i<60;i++){const q=i/60;if(k<=0||k>=1)break;x.strokeStyle=hex(C.w,.5*(1-q));x.lineWidth=4;x.beginPath();const a0=ph-.1-q*.9;if(a0<-Math.PI/2)break;x.arc(cx,cy,ro,a0,a0+.018);x.stroke()}
  for(const[d,c]of[[0,C.w],[-.085,C.b]]){x.fillStyle=c;x.beginPath();x.arc(cx+ro*Math.cos(ph+d),cy+ro*Math.sin(ph+d),9,0,7);x.fill()}
  // mostrador
  for(let i=0;i<60;i++){const a=i/60*2*Math.PI,m=i%5==0;line(x,[[cx+(R-(m?26:12))*Math.cos(a),cy+(R-(m?26:12))*Math.sin(a)],[cx+R*Math.cos(a),cy+R*Math.sin(a)]],m?C.w:C.g,m?4:2,m?.9:.5)}
  for(const h of[0,3,6,9])txt(x,h,cx+(R-62)*Math.cos(an(h)),cy+(R-62)*Math.sin(an(h))+13,{size:36,col:C.g,al:'center'});
  x.strokeStyle=C.o;x.lineWidth=14;x.lineCap='butt';if(k>0){x.beginPath();x.arc(cx,cy,R+14,an(0),an(hrs));x.stroke()}
  const a=an(hrs);line(x,[[cx+(R-34)*Math.cos(a),cy+(R-34)*Math.sin(a)],[cx+(R+30)*Math.cos(a),cy+(R+30)*Math.sin(a)]],C.o,7);
  const X=1080;const mt=Math.round(hrs*12+1e-6)*5,hh=Math.floor(mt/60),mm=mt%60;
  txt(x,k<1?`${hh} h ${String(mm).padStart(2,'0')}`:'cerca de 6 h',X,430,{size:104,wt:600,col:C.o,ls:-2});
  txt(x,'três voltas em torno da Lua,\nCasper e Orion à espera da decisão',X,500,{size:38});
  x.fillStyle=C.w;x.beginPath();x.arc(X+9,622,9,0,7);x.fill();txt(x,'Casper',X+34,634,{size:34,col:C.g});x.fillStyle=C.b;x.beginPath();x.arc(X+199,622,9,0,7);x.fill();txt(x,'Orion',X+224,634,{size:34,col:C.g});
  const v=vis(t,16.5);line(x,[[X,716],[X+(W-96-X)*ss(16.5,17.2,t),716]],C.g,2,.6);
  txt(x,'Pouso liberado',X,784,{size:52,wt:600,a:v});txt(x,'Na avaliação dos engenheiros,\no sistema reserva ainda serviria.',X,842,{size:38,col:C.w,a:v});
  foot(x,'Esquema fora de escala');x.restore()}}
