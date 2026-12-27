/* Motor das animações v2 do Space Today. 1920x1080, 30 fps. Tudo é função pura de t (segundos).
 cena({dur, pos:[x,y,z], olha:[x,y,z], fov, bloom:{forca,raio(px)}, ceu:true, monta(S){...; return obj}, quadro(t,S,g,obj){...}})
   S = {scene,camera,THREE}; g = contexto 2D transparente por cima do 3D (textos, gráficos). Cena só 2D: use so2d:true (sem WebGL, bem mais rápida); aí o fundo é ceu2d(g,t).
 Atenção: quadro(t) tem de posicionar TUDO a partir de t; nunca acumular (+=) entre quadros. */
const W=1920,H=1080,TAU=Math.PI*2;
const C={fundo:'#03050c',texto:'#F6F8FF',apoio:'#AEBBD6',proxima:'#FF6A3D',c:'#4FC3FF',gaia:'#FFD166',ok:'#7CE0A3',alerta:'#FF7E9A',sol:'#FFE2A0'};
const F='"Inter Display","Inter",sans-serif';
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const ease=k=>{k=clamp(k);return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;};
const saida=k=>1-Math.pow(1-clamp(k),4);                               // chega rápido e assenta
const mola=k=>{k=clamp(k);return k>=1?1:1-Math.exp(-7*k)*Math.cos(9*k);};  // pequeno quique
const p=(t,a,b)=>ease((t-a)/(b-a));
const janela=(t,a,b,d=.6)=>Math.min(p(t,a,a+d),1-p(t,b-d,b));
// chaves(t,[[t0,v0],[t1,v1],...]) interpola números ou vetores com suavização (câmera, zoom, cor)
function chaves(t,ks){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const k=ease((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0])),a=ks[i-1][1],b=ks[i][1];return Array.isArray(a)?a.map((v,j)=>lerp(v,b[j],k)):lerp(a,b,k);}return ks[ks.length-1][1];}
function rnd(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x);}
const NOISE=`float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}`;
const VS=`varying vec3 vP,vN,vV,vW;void main(){vP=normalize(position);vN=normalize(normalMatrix*normal);vec4 m=modelViewMatrix*vec4(position,1.);vV=normalize(-m.xyz);vW=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*m;}`;
// Estrela viva. e.tempo(t) a cada quadro. manchas 0..1
function estrela3d(S,{r=1,cor=C.proxima,halo=2.6,forca=.8,manchas=.5}={}){const T=THREE,g=new T.Group();
 const m=new T.ShaderMaterial({uniforms:{t:{value:0},cor:{value:new T.Color(cor)},f:{value:forca},mk:{value:manchas}},vertexShader:VS,fragmentShader:NOISE+`uniform float t,f,mk;uniform vec3 cor;varying vec3 vP,vN,vV;void main(){float a=fbm(vP*5.+vec3(0,t*.06,t*.04)),b=fbm(vP*17.+a*2.-t*.08);float mu=max(dot(vN,vV),0.);vec3 k=mix(cor*.45,cor*1.15,smoothstep(.3,.62,a));k=mix(k,cor*1.5+vec3(.18,.1,.04),smoothstep(.5,.8,b)*.6);k*=1.-mk*.75*smoothstep(.62,.72,fbm(vP*2.3+3.));k*=.45+.75*pow(mu,.55);k+=cor*pow(1.-mu,3.)*.6;gl_FragColor=vec4(k*f,1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}`});
 g.add(new T.Mesh(new T.SphereGeometry(r,96,64),m));
 const s=halo3d(cor,r*halo*2,.75);g.add(s);g.tempo=t=>{m.uniforms.t.value=t;};g.mat=m;g.halo=s;S.scene.add(g);return g;}
let _hal;function texHalo(){if(_hal)return _hal;const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d',{willReadFrequently:true}),g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.38)');g.addColorStop(.6,'rgba(255,255,255,.08)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,256,256);return _hal=new THREE.CanvasTexture(c);}
function halo3d(cor,tam,a=.8){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:texHalo(),color:cor,opacity:a,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));s.scale.set(tam,tam,1);return s;}
// Planeta com relevo, terminador e atmosfera. tipo: 'gelo' | 'rocha' | 'terra' | 'gas'. pl.luz(x,y,z) = posição da estrela no mundo
function planeta3d(S,{r=1,tipo='gelo',atm=C.c,semente=1,candidata=false}={}){const T=THREE,g=new T.Group(),cs={gelo:['#123a5e','#6fc4ea','#f2fbff'],rocha:['#3a221b','#9a5a3c','#d9a27a'],terra:['#0b3a78','#2f7a4d','#e9efe6'],gas:['#6b4a2e','#d8b48a','#fff0d8']}[tipo].map(c=>new T.Color(c));
 const m=new T.ShaderMaterial({transparent:true,uniforms:{l:{value:new T.Vector3(1,0,0)},a:{value:cs[0]},b:{value:cs[1]},c:{value:cs[2]},s:{value:semente},gas:{value:tipo==='gas'?1:0},at:{value:new T.Color(atm)},op:{value:1}},vertexShader:VS,fragmentShader:NOISE+`uniform vec3 l,a,b,c,at;uniform float s,gas,op;varying vec3 vP,vN,vV,vW;void main(){vec3 q=vP*mix(2.4,1.,gas)+s*9.;float n=mix(fbm(q+fbm(q*2.)),fbm(vec3(q.x*.6,vP.y*7.,q.z*.6)+s),gas);float fr=abs(fbm(vP*6.+s)-.5);vec3 k=mix(a,b,smoothstep(.3,.6,n));k=mix(k,c,smoothstep(.55,.75,n));k*=mix(.72+.28*smoothstep(0.,.05,fr),1.,gas);float d=dot(vW,normalize(l));float luz=smoothstep(-.12,.9,d);float rim=pow(1.-max(dot(vN,vV),0.),3.);gl_FragColor=vec4(k*(luz*1.25+.025)+at*rim*(.08+.9*smoothstep(-.3,.5,d)),op);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}`});
 g.add(new T.Mesh(new T.SphereGeometry(r,96,64),m));g.mat=m;const v=new T.Vector3();g.luz=(x,y,z)=>{g.getWorldPosition(v);m.uniforms.l.value.set(x-v.x,y-v.y,z-v.z);};
 if(candidata){const n=40,q=new T.Group();for(let i=0;i<n;i++){const pt=[];for(let j=0;j<6;j++){const a=(i+j/5*.55)/n*TAU;pt.push(new T.Vector3(Math.cos(a)*r*1.35,Math.sin(a)*r*1.35,0));}q.add(linha3d(null,pt,{cor:C.texto,esp:3,op:.9}));}g.add(q);g.anel=q;g.encara=cam=>q.quaternion.copy(g.getWorldQuaternion(new T.Quaternion()).invert().multiply(cam.quaternion));}
 S.scene.add(g);return g;}
// Linha grossa (px). l.ate(k) desenha só a fração k (0..1)
function linha3d(S,pts,{cor=C.texto,esp=3,op=1,cores=null}={}){const T=THREE,v=pts.map(q=>Array.isArray(q)?q:[q.x,q.y,q.z]),ge=new T.LineGeometry();ge.setPositions(v.flat());if(cores)ge.setColors(cores.flat());
 const m=new T.LineMaterial({color:cores?0xffffff:cor,linewidth:esp,transparent:true,opacity:op,vertexColors:!!cores,depthWrite:false});m.resolution.set(W,H);const l=new T.Line2(ge,m);l.frustumCulled=false;const n=v.length-1;l.ate=k=>{ge.instanceCount=Math.max(0,Math.round(clamp(k)*n));l.visible=ge.instanceCount>0;};if(S)S.scene.add(l);return l;}
const orbitaPts=(a,{e=0,inc=0,n=240,cx=0,cy=0,cz=0}={})=>Array.from({length:n+1},(_,i)=>{const w=i/n*TAU,x=a*(Math.cos(w)-e),z=a*Math.sqrt(1-e*e)*Math.sin(w);return[cx+x,cy+z*Math.sin(inc),cz+z*Math.cos(inc)];});
// Nuvem de pontos brilhantes. pts [[x,y,z]], cores opcional [[r,g,b]]
function pontos3d(S,pts,{cor='#ffffff',tam=.1,op=1,cores=null}={}){const T=THREE,ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(pts.flat(),3));if(cores)ge.setAttribute('color',new T.Float32BufferAttribute(cores.flat(),3));const m=new T.PointsMaterial({map:texHalo(),color:cor,size:tam,transparent:true,opacity:op,vertexColors:!!cores,blending:T.AdditiveBlending,depthWrite:false,sizeAttenuation:true});const o=new T.Points(ge,m);o.frustumCulled=false;o.ate=k=>ge.setDrawRange(0,Math.round(clamp(k)*pts.length));S.scene.add(o);return o;}
function ceu3d(S,n=5200,raio=900){const T=THREE,ps=[],cs=[];for(let i=0;i<n;i++){const faixa=i%5<3,u=rnd(i*1.7)*TAU,z=faixa?(rnd(i*2.3)+rnd(i*5.1)+rnd(i*9.7)-1.5)*.22:rnd(i*3.1)*2-1,q=Math.sqrt(1-z*z);const v=new T.Vector3(q*Math.cos(u),z,q*Math.sin(u)).applyAxisAngle(new T.Vector3(0,0,1),.55).multiplyScalar(raio);ps.push([v.x,v.y,v.z]);const b=.3+1.1*Math.pow(rnd(i*7.9),4),k=rnd(i*4.4);cs.push([b*(k<.3?1:.85),b*.9,b*(k>.6?1.1:.8)]);}
 const o=pontos3d(S,ps,{tam:7,cores:cs});// o fundo da Via Láctea é calculado uma vez e vira textura (rende muito mais rápido)
 const rt=new T.WebGLRenderTarget(2048,1024,{type:T.HalfFloatType}),sc=new T.Scene();sc.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:NOISE+`varying vec2 u;void main(){float fi=u.x*6.28318530718,th=(1.-u.y)*3.14159265359;vec3 vP=vec3(-cos(fi)*sin(th),cos(th),sin(fi)*sin(th));float y=dot(vP,normalize(vec3(-.52,.85,0.)));float f=exp(-y*y*14.),n=fbm(vP*4.),m=fbm(vP*9.+n*2.);vec3 k=mix(vec3(.012,.018,.045),vec3(.07,.055,.085),n)*f*(.35+1.1*m)+vec3(.0025,.004,.011);gl_FragColor=vec4(k,1.);}`})));
 const tm=S.R.toneMapping;S.R.toneMapping=T.NoToneMapping;S.R.setRenderTarget(rt);S.R.render(sc,new T.OrthographicCamera(-1,1,1,-1,0,1));S.R.setRenderTarget(null);S.R.toneMapping=tm;
 const m=new T.Mesh(new T.SphereGeometry(raio*1.05,48,32),new T.MeshBasicMaterial({side:T.BackSide,depthWrite:false,map:rt.texture}));S.scene.add(m);return o;}
// Satélite Gaia estilizado: escudo circular, corpo cilíndrico, painéis
function gaia3d(S,esc=1){const T=THREE,g=new T.Group(),mt=(c,r=.4,k=.7)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:k});const add=(ge,m,y,z=0)=>{const o=new T.Mesh(ge,m);o.position.set(0,y,z);g.add(o);return o;};
 add(new T.CylinderGeometry(1.9,1.9,.05,48),mt('#d9b15a',.35,.8),0);for(let i=0;i<12;i++){const a=i/12*TAU,b=add(new T.BoxGeometry(1.7,.04,.03),mt('#7a5a22'),.04);b.position.x=Math.cos(a)*1.0;b.position.z=Math.sin(a)*1.0;b.rotation.y=-a;}
 for(let i=0;i<6;i++){const a=(i+.5)/6*TAU,b=add(new T.BoxGeometry(.8,.03,.62),mt('#173a8a',.25,.5),-.05);b.position.x=Math.cos(a)*1.25;b.position.z=Math.sin(a)*1.25;b.rotation.y=-a;}
 add(new T.CylinderGeometry(.72,.8,1.25,32),mt('#e9edf5',.5,.35),.68);add(new T.CylinderGeometry(.6,.72,.35,32),mt('#c8b070',.35,.8),1.48);for(const s of[-1,1]){const j=add(new T.BoxGeometry(.5,.34,.08),mt('#05070d',.1,.2),.85,.74);j.position.set(Math.sin(s*.93)*.74,.85,Math.cos(s*.93)*.74);j.rotation.y=s*.93;}
 g.scale.setScalar(esc);S.scene.add(g);return g;}
function luzes(S,{pos=[5,4,6],forca=3,amb=.35}={}){const d=new THREE.DirectionalLight('#fff3df',forca);d.position.set(...pos);S.scene.add(d,new THREE.AmbientLight('#8fb0ff',amb));return d;}
// posição de um objeto/ponto 3D na tela: {x,y,atras}
function naTela(S,o){const v=o.isVector3?o.clone():Array.isArray(o)?new THREE.Vector3(...o):o.getWorldPosition(new THREE.Vector3());v.project(S.camera);return{x:(v.x+1)/2*W,y:(1-v.y)/2*H,atras:v.z>1};}
// ---------- 2D ----------
// texto com entrada opcional: k (0..1) revela subindo e desfocando
function texto(g,s,x,y,{tam=56,cor=C.texto,peso=650,alinha='center',a=1,k=1,max=1700,linha=1.2,sombra=true,esp=-.01}={}){if(a<=0||k<=0)return;g.save();g.font=`${peso} ${tam}px ${F}`;g.letterSpacing=`${tam*esp}px`;g.textAlign=alinha;g.textBaseline='middle';g.fillStyle=cor;if(sombra){g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=tam*.35;}
 const L=[];for(const q of String(s).split('\n')){let l='';for(const w of q.split(' ')){const n=l?l+' '+w:w;if(l&&g.measureText(n).width>max){L.push(l);l=w;}else l=n;}L.push(l);}
 L.forEach((l,i)=>{const q=saida(clamp(k*(1+.25*(L.length-1))-i*.25));g.globalAlpha=a*q;if(q<.98)g.filter=`blur(${(1-q)*10}px)`;else g.filter='none';g.fillText(l,x,y+(i-(L.length-1)/2)*tam*linha+(1-q)*tam*.5);});g.restore();}
function nota(g,s,a=.85){texto(g,s,1850,1032,{tam:28,cor:C.apoio,peso:500,alinha:'right',a,esp:0});}
function credito(g,s='Dados: Gaia Collaboration, P. Kervella et al. (2026)',a=.85){texto(g,s,70,1032,{tam:28,cor:C.apoio,peso:500,alinha:'left',a,esp:0});}
function brilho(g,x,y,r,cor,a=1){g.save();g.globalAlpha=a;g.globalCompositeOperation='lighter';const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,cor);q.addColorStop(.3,cor+'55');q.addColorStop(1,cor+'00');g.fillStyle=q;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore();}
// traço com brilho; pts [[x,y]], k = fração desenhada; devolve a ponta
function traco(g,pts,{cor=C.texto,esp=5,k=1,a=1,luz=16,tracejado=null}={}){k=clamp(k);const n=(pts.length-1)*k,i0=Math.floor(n),q=pts.slice(0,i0+1);if(i0<pts.length-1){const f=n-i0;q.push([lerp(pts[i0][0],pts[i0+1][0],f),lerp(pts[i0][1],pts[i0+1][1],f)]);}g.save();g.globalAlpha=a;g.lineWidth=esp;g.lineJoin=g.lineCap='round';g.strokeStyle=cor;if(luz){g.shadowColor=cor;g.shadowBlur=luz;}if(tracejado)g.setLineDash(tracejado);g.beginPath();q.forEach((v,i)=>i?g.lineTo(...v):g.moveTo(...v));if(k>0)g.stroke();g.restore();return q[q.length-1];}
function ceu2d(g,t=0,s=1){const q=g.createRadialGradient(W*.5,H*.42,100,W*.5,H*.5,1200);q.addColorStop(0,'#0b1330');q.addColorStop(1,'#02040a');g.fillStyle=q;g.fillRect(0,0,W,H);g.save();g.fillStyle='#fff';for(let i=0;i<420;i++){const z=rnd(i*3.7+s);g.globalAlpha=(.1+.6*z*z*z)*(.8+.2*Math.sin(t*1.5+i));g.beginPath();g.arc((rnd(i+s*99)*W+t*6*z)%W,rnd(i+.5+s*99)*H,.5+z*1.5,0,7);g.fill();}g.restore();}
function cena(o){const c=document.createElement('canvas');c.width=W;c.height=H;document.body.style.cssText='margin:0;background:#000';c.style.cssText='width:100vw;height:auto;display:block';document.body.appendChild(c);const g=c.getContext('2d',{willReadFrequently:true});let S=null,comp=null,obj=null,R=null;
 if(!o.so2d){const T=THREE;R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.1;S={THREE:T,R,scene:new T.Scene(),camera:new T.PerspectiveCamera(o.fov||45,W/H,.01,4000)};S.camera.position.set(...(o.pos||[0,0,10]));S.camera.lookAt(...(o.olha||[0,0,0]));if(o.ceu!==false)ceu3d(S);
  comp=true;}
 const B={forca:.55,raio:22,...o.bloom},peq=document.createElement('canvas');peq.width=W/6;peq.height=H/6;const pq=peq.getContext('2d',{willReadFrequently:true});
 if(o.monta)obj=o.monta(S);
 const v=g.createRadialGradient(W/2,H/2,H*.55,W/2,H/2,W*.62);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.5)');
 const cam=document.createElement('canvas');cam.width=W;cam.height=H;const h=cam.getContext('2d',{willReadFrequently:true});
 window.DUR=o.dur;window.quadro=t=>{h.reset();o.quadro(t,S,h,obj);g.reset();if(comp){R.render(S.scene,S.camera);g.drawImage(R.domElement,0,0);
  // bloom barato: cópia pequena, realça o que é claro (multiplica por si mesma), desfoca e soma
  pq.globalCompositeOperation='copy';pq.filter='none';pq.drawImage(g.canvas,0,0,W/6,H/6);pq.globalCompositeOperation='multiply';pq.drawImage(peq,0,0);pq.globalCompositeOperation='copy';pq.filter=`blur(${B.raio/6}px)`;pq.drawImage(peq,0,0);g.globalCompositeOperation='lighter';g.globalAlpha=B.forca;g.drawImage(peq,0,0,W,H);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=v;g.fillRect(0,0,W,H);}g.drawImage(cam,0,0);const e=Math.min(1,t/.35);if(e<1&&o.entrada!==false){g.fillStyle=`rgba(0,0,0,${1-e})`;g.fillRect(0,0,W,H);}};
 window.jpg=t=>{quadro(t);return c.toDataURL('image/jpeg',.94).slice(23);};
 document.fonts.ready.then(()=>{window.PRONTO=true;if(!location.hash.includes('render')){const t0=performance.now();(function f(){quadro(((performance.now()-t0)/1000)%o.dur);requestAnimationFrame(f)})();}});}
