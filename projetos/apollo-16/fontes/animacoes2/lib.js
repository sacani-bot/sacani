// Base comum das animacoes 05 a 10 (Apollo 16). Tudo e funcao do tempo t: nenhum estado entre quadros.
const W=1920,H=1080,C={bg:'#0B0E14',w:'#F2EDE4',g:'#9A9A96',o:'#E8743B',b:'#6FA8DC'};
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)};
const vis=(t,a,b=1e9,d=.6)=>ss(a,a+d,t)*(1-ss(b-d,b,t));
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function hex(c,a){const n=parseInt(c.slice(1),16);return`rgba(${n>>16},${n>>8&255},${n&255},${a})`}
function lerpC(a,b,k){const p=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));a=p(a);b=p(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],k)).toString(16).padStart(2,'0')).join('')}
function txt(x,s,px,py,o={}){const{size=36,wt=400,col=C.w,al='left',a=1,ls=0,bg}=o;if(a<=0)return;x.save();x.globalAlpha*=a;x.font=`${wt} ${size}px Inter`;x.letterSpacing=ls+'px';x.textAlign=al;x.textBaseline='alphabetic';if(bg){x.strokeStyle=bg;x.lineWidth=10;x.lineJoin='round';String(s).split('\n').forEach((l,i)=>x.strokeText(l,px,py+i*size*1.3))}x.fillStyle=col;String(s).split('\n').forEach((l,i)=>x.fillText(l,px,py+i*size*1.3));x.restore()}
function title(x,s,sub,a=1){txt(x,s,96,148,{size:58,wt:600,a,ls:-1});if(sub)txt(x,sub,96,204,{size:36,col:C.g,a})}
function foot(x,s,a=1){txt(x,s,W-96,H-60,{size:32,col:C.w,al:'right',a:a*.75,bg:hex(C.bg,.55)})}
function line(x,p,col,w,a=1,dash){if(a<=0)return;x.save();x.globalAlpha*=a;x.strokeStyle=col;x.lineWidth=w;x.lineJoin=x.lineCap='round';if(dash){x.setLineDash(dash);x.lineCap='butt'}x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.stroke();x.restore()}
// ruido fractal repetivel
function noiseF(seed){const r=rng(seed),P=new Float32Array(65536);for(let i=0;i<65536;i++)P[i]=r();const h=(i,j)=>P[((i&255)|((j&255)<<8))];
 const n=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mix(mix(h(i,j),h(i+1,j),u),mix(h(i,j+1),h(i+1,j+1),u),v)};
 return(x,y,o=5)=>{let s=0,a=.5;for(let k=0;k<o;k++){s+=a*n(x,y);x=x*2.03+17;y=y*2.03+31;a*=.5}return s/(1-Math.pow(.5,o))}}
function rockTex(w,h,seed,base,ctr,sx=.012,sy=.012){const c=cv(w,h),x=c.getContext('2d'),d=x.createImageData(w,h),f=noiseF(seed),r=rng(seed+9),b=[1,3,5].map(i=>parseInt(base.slice(i,i+2),16));
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){const wx=f(i*.006,j*.006,3)*30;let v=f(i*sx+wx*.02,j*sy+wx*.05,6)-.5;const ed=f((i+1.5)*sx+wx*.02,(j+1.5)*sy+wx*.05,6)-.5;const k=1+ctr*(v*1.4+(v-ed)*5)+(r()-.5)*ctr*.13,q=(j*w+i)*4;for(let m=0;m<3;m++)d.data[q+m]=b[m]*k;d.data[q+3]=255}
 x.putImageData(d,0,0);return c}
let grain;function mkGrain(){grain=cv(W,H);const x=grain.getContext('2d'),d=x.createImageData(W,H),r=rng(77);for(let i=0;i<W*H;i++){const v=r()<.5?0:255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=r()*7}x.putImageData(d,0,0)}
const img=s=>new Promise((k,n)=>{const i=new Image;i.onload=()=>k(i);i.onerror=n;i.src=s});
// WebGL2: compila um fragment shader e devolve uma funcao de desenho
function GL(frag,w,h,texs=[]){const c=cv(w,h),g=c.getContext('webgl2',{alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:true});
 const p=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,'#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'],[g.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;out vec4 O;uniform vec2 R;uniform float T;\n'+frag]]){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));g.attachShader(p,o)}
 g.linkProgram(p);g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(p,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
 texs.forEach((im,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.SRGB8_ALPHA8,g.RGBA,g.UNSIGNED_BYTE,im);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.REPEAT);g.uniform1i(g.getUniformLocation(p,'t'+i),i)});
 g.viewport(0,0,w,h);g.uniform2f(g.getUniformLocation(p,'R'),w,h);
 return(T=0,u={},tile=0)=>{g.uniform1f(g.getUniformLocation(p,'T'),T);for(const k in u){const v=[].concat(u[k]);g['uniform'+v.length+'fv'](g.getUniformLocation(p,k),v)}
  if(tile){g.enable(g.SCISSOR_TEST);for(let y=0;y<h;y+=tile){g.scissor(0,y,w,tile);g.drawArrays(g.TRIANGLES,0,3);g.finish()}}else g.drawArrays(g.TRIANGLES,0,3);return c}}
// esfera texturizada, iluminacao simples. sun em coordenadas da camera (x direita, y cima, z para nos)
function sphere(im,size,lon,lat,sun,o={}){const d=GL(`uniform sampler2D t0;uniform vec3 S;uniform vec2 L;uniform vec3 K;
 void main(){vec4 A=vec4(0);for(int i=0;i<9;i++){vec2 q=(gl_FragCoord.xy+vec2(i%3,i/3)/3.-.33)/R*2.-1.;q*=1.03;float r2=dot(q,q);if(r2>1.)continue;vec3 n=vec3(q,sqrt(1.-r2));
 float c=cos(L.y),s=sin(L.y);vec3 m=vec3(n.x,c*n.y+s*n.z,-s*n.y+c*n.z);vec2 uv=vec2(.5+(atan(m.x,m.z)+L.x)/6.28318,.5-asin(clamp(m.y,-1.,1.))/3.14159);
 vec3 a=textureLod(t0,uv,0.).rgb;float l=dot(n,normalize(S));float e=mix(max(l,0.),smoothstep(-.02,.25,l)*.75+.1*l,K.y);vec3 c3=a*e*K.x+a*.012;
 if(K.z>.5){float f=pow(1.-n.z,3.);c3+=vec3(.25,.45,.8)*f*smoothstep(-.1,.5,l)*.9;}A+=vec4(pow(clamp(c3,0.,1.),vec3(1./2.2)),1.);}O=A/9.;}`,size,size,[im]);
 const src=d(0,{S:sun,L:[lon*Math.PI/180,lat*Math.PI/180],K:[o.exp||1.6,o.flat||0,o.atm?1:0]});const c=cv(size,size);c.getContext('2d').drawImage(src,0,0);return c}
const SDF=`float sdBox(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
float sdCap(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-r;}
float sdCyl(vec3 p,vec3 a,vec3 b,float r){vec3 ba=b-a,pa=p-a;float L=length(ba);ba/=L;float y=dot(pa,ba);float x=length(pa-ba*y)-r;vec2 d=vec2(x,abs(y-L*.5)-L*.5);return min(max(d.x,d.y),0.)+length(max(d,0.));}
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
`;
