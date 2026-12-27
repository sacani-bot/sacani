// Terra e geocoroa na mesma escala entre si; a paisagem lunar e o telescopio sao esquematicos.
const DUR=19.5;let cena,terra,geo;
const SH=SDF+`
 float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.;a*=.5;}return s;}
 float crat(vec2 p,vec2 c,float r){float d=length(p-c)/r;return r*(d<1.?-.22*(1.-d*d)+.07*smoothstep(.6,1.,d):.07*exp(-(d-1.)*4.));}
 float crs(vec2 p,float s,float k){vec2 i=floor(p/s);float h=0.;for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){vec2 g=i+vec2(a,b);float r=h21(g+k);if(r>.55)h+=crat(p,(g+.5+.5*(vec2(h21(g+k+3.),h21(g+k+9.))-.5))*s,s*.32*pow(h21(g+k+5.),1.5)+s*.04);}return h;}
 float ter(vec2 p){float h=(fbm(p*.35)-.5)*.35+(fbm(p*2.2)-.5)*.05+crs(p,2.6,1.)+crs(p,.9,20.)*.9+crs(p,.33,50.)*.7;float d=length(p-vec2(-1.5,0.));h*=mix(.25,1.,smoothstep(.6,2.2,d));h+=2.6*smoothstep(14.,42.,-p.y)*(fbm(p*.07+3.)*1.6-.25);return h;}
 const vec3 AX=vec3(.5715,.8206,.0);
 float obj(vec3 p,out float m){m=1.;p.x+=1.5;vec3 hub=vec3(0,.86,0);float d=1e9;for(int i=0;i<3;i++){float a=float(i)*2.0944+.5;vec3 f=vec3(cos(a)*.62,.0,sin(a)*.62);d=min(d,sdCap(p,hub+vec3(cos(a)*.09,0,sin(a)*.09),f,.018));d=min(d,sdCyl(p,f-vec3(0,.02,0),f+vec3(0,.02,0),.07));}
  float b=sdCyl(p,hub-vec3(0,.05,0),hub+vec3(0,.05,0),.17)-.008;if(b<d){d=b;m=1.;}
  float u=min(sdBox(p-hub-vec3(0,.24,.21),vec3(.075,.20,.018)),sdBox(p-hub-vec3(0,.24,-.21),vec3(.075,.20,.018)));u=min(u,sdBox(p-hub-vec3(0,.065,0),vec3(.09,.018,.23)))-.006;if(u<d){d=u;m=2.;}
  vec3 c=hub+vec3(0,.36,0);float t=sdCyl(p,c-AX*.30,c+AX*.42,.135)-.008;t=max(t,-sdCyl(p,c+AX*.30,c+AX*.6,.108));if(t<d){d=t;m=2.;}
  for(int i=0;i<3;i++){float r=sdCyl(p,c+AX*(-.22+.3*float(i)),c+AX*(-.19+.3*float(i)),.152)-.004;r=max(r,-sdCyl(p,c+AX*.30,c+AX*.6,.108));if(r<d){d=r;m=1.;}}
  float bx=sdBox(p-c+AX*.2-vec3(-.17,.10,0),vec3(.09,.075,.10))-.01;if(bx<d){d=bx;m=2.;}
  return d;}
 float map(vec3 p,out float m){float g=(p.y-ter(p.xz))*.6;float bb=length(p-vec3(-1.5,.8,0))-1.3;if(bb>.3){m=0.;return min(g,bb);}float o=obj(p,m);if(g<o){m=0.;return g;}return o;}
 vec3 nor(vec3 p,float e){float m;vec2 h=vec2(e,0);return normalize(vec3(map(p+h.xyy,m)-map(p-h.xyy,m),map(p+h.yxy,m)-map(p-h.yxy,m),map(p+h.yyx,m)-map(p-h.yyx,m)));}
 const vec3 LD=vec3(-.70,.52,.36);
 // sombra do modulo Orion, que esta fora de quadro a esquerda
 float orion(vec3 p){vec3 l=normalize(LD);float t=(-6.2-p.x)/l.x;if(t<0.)return 1.;vec3 h=p+l*t;float z=h.z-2.35;float w=1.75-.45*smoothstep(3.6,5.2,h.y);float d=max(abs(z)-w,h.y-6.4);return smoothstep(-.03,.05,d);}
 float sha(vec3 p,vec3 l){float m,t=.02,s=1.;for(int i=0;i<90;i++){float d=map(p+l*t,m);s=min(s,22.*d/t);t+=clamp(d,.012,.5);if(s<.01||t>14.)break;}return clamp(s,0.,1.);}
 void main(){vec3 T=vec3(0);float al=0.;for(int k=0;k<4;k++){vec2 q=(gl_FragCoord.xy+vec2(k%2,k/2)*.5-.25-.5*R)/R.y;
  vec3 ro=vec3(0,1.25,5.2),rd=normalize(vec3(q.x*1.05,q.y*1.05+.115,-1.35));vec3 l=normalize(LD);float t=.5,m=0.;bool hit=false;for(int i=0;i<420;i++){float d=map(ro+rd*t,m);if(d<.0006*t){hit=true;break;}t+=d*.85;if(t>75.)break;}
  if(!hit)continue;al+=.25;vec3 p=ro+rd*t;map(p,m);vec3 n=nor(p,m<.5?.002*t:.0015);float s=sha(p+n*.006,l)*orion(p);
  vec3 a=m<.5?vec3(.27,.26,.245)*(.8+.45*fbm(p.xz*3.)):m<1.5?vec3(.55,.55,.54):vec3(.80,.55,.22);
  float df=max(dot(n,l),0.);vec3 c=a*(m<.5?pow(df,.8):df)*s*2.1;
  float amb=.5+.5*n.y;c+=a*(.055+.10*max(dot(n,normalize(vec3(.8,-.15,.55))),0.)+.05*max(-n.y,0.))*(m<.5?.6:1.15);
  if(m>.5){vec3 r=reflect(rd,n);float env=smoothstep(.12,-.2,r.y)*smoothstep(-.5,.9,r.x+.4)*.55;c+=a*env*(m>1.5?1.1:.6);c+=s*pow(max(dot(r,l),0.),40.)*vec3(1.,.9,.7);}
  T+=.25*pow(clamp(c,0.,1.),vec3(1./2.2));}O=vec4(T,al);}`;
async function init(){terra=sphere(await img('tex/terra.jpg'),900,75,10,[-.86,.2,.35],{exp:1.7,atm:1});const g=GL(SH,2112,1188)(0,{},18);cena=cv(2112,1188);cena.getContext('2d').drawImage(g,0,0);
 // geocoroa: brilho de coluna ~ r^-1,75, um pouco maior do lado do Sol; a exposicao cresce com o tempo
 geo=GL(`uniform vec2 Z;uniform float E;uniform float A;void main(){vec2 p=gl_FragCoord.xy-vec2(960.,520.);float r=length(p)/Z.x;vec2 S=normalize(vec2(-.95,.22));float s=dot(normalize(p+1e-4),S);
  float day=smoothstep(-.35,.6,dot(p/Z.x,S));float I=pow(max(r,1.),-1.75)*(1.+.22*s)*exp(-pow(max(r-8.,0.)/6.,2.));I=mix(mix(.32,1.15,day),I,smoothstep(1.-.8/Z.x,1.+.8/Z.x,r));
  float v=1.-exp(-I*E);v*=smoothstep(.002,.05,v);vec3 c=mix(vec3(.60,.16,.04),vec3(.91,.455,.231),smoothstep(.0,.45,v));c=mix(c,vec3(1.,.90,.76),smoothstep(.62,1.,v));float a=clamp(pow(v,.8)*1.12,0.,1.)*A;vec3 h=fract(vec3(gl_FragCoord.xyx)*.1031);h+=dot(h,h.yzx+33.33);float d=(fract((h.x+h.y)*h.z)-.5)/255.;O=vec4(c*a+d*step(.001,a),a);}`,1920,1080)}
const AP=[611,592],DV=[.5715,-.8206],EA=[AP[0]+DV[0]*440,AP[1]+DV[1]*440];
function draw(x,t){const m=ss(5.6,8.0,t),z=ss(10.0,13.0,t),CX=960,CY=560,ex=mix(EA[0],CX,m),ey=mix(EA[1],CY,m),er=Math.exp(mix(Math.log(mix(56,190,m)),Math.log(40),z));
 const uv=ss(9.4,10.4,t),E=.35*ss(9.4,10.4,t)+7.5*Math.pow(ss(10.2,14.2,t),1.6);
 if(uv>0)x.drawImage(geo(0,{Z:[er,0],E,A:uv}),0,0);
 x.save();x.globalAlpha=ss(.2,1.2,t)*(1-uv);x.imageSmoothingQuality='high';if(uv<1)x.drawImage(terra,ex-er,ey-er,er*2,er*2);x.restore();
 if(m<1){x.save();x.globalAlpha=ss(0,1,t)*(1-ss(.55,.95,m));const w=2112*.93,h=1188*.93;x.drawImage(cena,960-w/2,540-h/2+m*900+20,w,h);x.restore();
  const a=vis(t,2.6,5.7,.5);if(a>0){const k=ss(2.6,3.8,t),A=34,B=440-er-12;line(x,[[AP[0]+DV[0]*A,AP[1]+DV[1]*A],[AP[0]+DV[0]*mix(A,B,k),AP[1]+DV[1]*mix(A,B,k)]],C.o,3.5,a,[14,12])}
  txt(x,'Terra',EA[0]+84,EA[1]+12,{size:36,a:vis(t,1.2,5.7)});txt(x,'câmera ultravioleta,\nà sombra do módulo Orion',720,540,{size:36,a:vis(t,1.6,5.7)})}
 title(x,'Um telescópio na Lua','Apollo 16, abril de 1972',vis(t,.2,6.2));
 title(x,'A Terra vista da Lua','luz visível',vis(t,7.0,9.5,.5));
 title(x,'A Terra em ultravioleta','brilho do hidrogênio, em cor falsa',vis(t,9.6));
 const e=vis(t,13);if(e>0){x.save();x.globalAlpha=e;x.strokeStyle=C.bg;x.lineWidth=3;x.beginPath();x.arc(CX,CY,40,0,7);x.stroke();x.restore();line(x,[[CX-36,CY+20],[CX-430,CY+240]],C.w,2.5,e);txt(x,'Terra',CX-446,CY+252,{size:38,al:'right',a:e})}
 const f=vis(t,14.4);if(f>0){x.save();x.globalAlpha=f;x.strokeStyle=C.w;x.lineWidth=2.5;x.setLineDash([12,12]);x.beginPath();x.arc(CX,CY,400,0,7);x.stroke();x.restore();
  line(x,[[CX+300,CY-265],[CX+400,CY-265]],C.w,2.5,f);txt(x,'10 raios da Terra',CX+418,CY-253,{size:38,a:f})}
 txt(x,'geocoroa: nuvem de\nhidrogênio que envolve\no planeta',CX+440,CY+40,{size:38,a:vis(t,13.4)});
 foot(x,'Esquema fora de escala',vis(t,.6,6.6));foot(x,'Terra e nuvem na mesma escala',vis(t,14.6))}
