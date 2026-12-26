// Base comum das animações do Space Today: canvas 1920x1080, tudo função pura do tempo t (segundos).
const W=1920,H=1080;
const C={fundo:'#050813',texto:'#F4F6FB',apoio:'#A9B4CC',estrela:'#FF6B4A',planeta:'#5CC8FF',gaia:'#FFD166',ok:'#7CE0A3',alerta:'#FF8FA3'};
const F='"Inter Display","Inter",sans-serif';
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,k)=>a+(b-a)*k;
const ease=k=>{k=clamp(k);return k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;};
// p(t,ini,fim): progresso suavizado de 0 a 1 entre dois instantes
const p=(t,a,b)=>ease((t-a)/(b-a));
// aparece e some: 0→1 em [a,a+d], 1→0 em [b-d,b]
const janela=(t,a,b,d=.6)=>Math.min(p(t,a,a+d),1-p(t,b-d,b));
function rnd(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x);}
function fundo(ctx,t=0,seed=1){ctx.globalAlpha=1;ctx.fillStyle=C.fundo;ctx.fillRect(0,0,W,H);
 for(let i=0;i<260;i++){const x=rnd(i+seed*1000)*W,y=rnd(i+.5+seed*1000)*H,r=.5+rnd(i*3.3)*1.4;
  ctx.globalAlpha=.18+.4*rnd(i*7.7)*(.75+.25*Math.sin(t*1.3+i));ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();}ctx.globalAlpha=1;}
function texto(ctx,s,x,y,{tam=48,cor=C.texto,peso=600,alinha='center',a=1,max=1700,linha=1.25}={}){ctx.save();ctx.globalAlpha=a;ctx.fillStyle=cor;
 ctx.font=`${peso} ${tam}px ${F}`;ctx.textAlign=alinha;ctx.textBaseline='middle';
 const L=[];for(const par of String(s).split('\n')){let l='';for(const w of par.split(' ')){const n=l?l+' '+w:w;if(l&&ctx.measureText(n).width>max){L.push(l);l=w;}else l=n;}L.push(l);}
 L.forEach((l,i)=>ctx.fillText(l,x,y+(i-(L.length-1)/2)*tam*linha));ctx.restore();}
function brilho(ctx,x,y,r,cor,a=1){ctx.save();ctx.globalAlpha=a;const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,cor);g.addColorStop(1,'rgba(0,0,0,0)');ctx.globalCompositeOperation='lighter';ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();ctx.restore();}
function estrela(ctx,x,y,r,cor=C.estrela,a=1){brilho(ctx,x,y,r*2.8,cor+'88',a);ctx.save();ctx.globalAlpha=a;const g=ctx.createRadialGradient(x-r*.2,y-r*.2,r*.1,x,y,r);g.addColorStop(0,'#FFE9D6');g.addColorStop(.45,cor);g.addColorStop(1,cor);ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();ctx.restore();}
// luz: ângulo (rad) de onde vem a luz
function planeta(ctx,x,y,r,cor=C.planeta,luz=Math.PI,a=1){ctx.save();ctx.globalAlpha=a;const g=ctx.createRadialGradient(x+Math.cos(luz)*r*.5,y+Math.sin(luz)*r*.5,r*.1,x,y,r*1.15);g.addColorStop(0,'#fff');g.addColorStop(.3,cor);g.addColorStop(1,'#08101f');ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill();ctx.restore();}
function nota(ctx,s='Ilustração fora de escala',a=.9){texto(ctx,s,1840,1030,{tam:26,cor:C.apoio,peso:500,alinha:'right',a});}
// Cada página chama: animacao({dur:12, desenha(ctx,t){...}})
function animacao({dur,desenha}){const c=document.createElement('canvas');c.width=W;c.height=H;document.body.style.cssText='margin:0;background:#000';c.style.cssText='width:100vw;height:auto;display:block';document.body.appendChild(c);
 const ctx=c.getContext('2d');window.DUR=dur;window.quadro=t=>{ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.shadowBlur=0;ctx.setLineDash([]);fundo(ctx,t);desenha(ctx,t);};
 window.jpg=t=>{quadro(t);return c.toDataURL('image/jpeg',.93).slice(23);};
 document.fonts.ready.then(()=>{window.PRONTO=true;if(!location.hash.includes('render')){const t0=performance.now();(function f(){quadro(((performance.now()-t0)/1000)%dur);requestAnimationFrame(f)})();}});}
