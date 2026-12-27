// Gera os infográficos 1920x1080 (escala 2). Uso: node infograficos.js [pasta de saída]
const path = require('path');
const { chromium } = require('playwright');
const OUT = path.resolve(process.argv[2] || path.join(__dirname, '../imagens/infograficos'));
const C = { bg:'#0B0E14', w:'#F2EDE4', g:'#9A9A96', o:'#E8743B', b:'#6FA8DC', l:'#2A2F3A', p:'#151A23' };

const page = (titulo, sub, corpo, fonte) => `<!doctype html><meta charset=utf-8><style>
*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;background:${C.bg};color:${C.w};font:400 32px/1.3 Inter;position:relative;overflow:hidden}
h1{position:absolute;left:96px;top:80px;width:1728px;font:600 60px/1.12 "Inter Display",Inter;letter-spacing:-.015em}
.s{position:absolute;left:96px;top:162px;width:1728px;color:${C.g};font-size:34px}
.f{position:absolute;left:96px;right:96px;bottom:60px;color:${C.g};font-size:32px;line-height:1.25}
.a{position:absolute}.g{color:${C.g}}.o{color:${C.o}}.b{color:${C.b}}b,.m{font-weight:600}
svg{position:absolute;left:0;top:0}svg text{font-family:Inter;fill:${C.w};font-size:32px}svg .tg{fill:${C.g}}
</style><h1>${titulo}</h1><div class=s>${sub}</div>${corpo}<div class=f>${fonte}</div>`;
const T = (x,y,s,o='') => `<div class=a style="left:${x}px;top:${y}px;${o}">${s}</div>`;
const svg = s => `<svg width=1920 height=1080 viewBox="0 0 1920 1080">${s}</svg>`;

/* ---------- 1. linha do tempo ---------- */
function linha() {
  const ev = [ // [dia, hora, min, rótulo]
    [16,12,54,'Decolagem do Centro Espacial Kennedy*'],[16,15,28,'Motor aceso rumo à Lua'],[19,15,23,'Entrada em órbita lunar'],
    [20,21,23,'Pouso do Orion em Descartes'],[21,11,47,'Início da 1ª caminhada (7h11)'],[22,11,33,'Início da 2ª caminhada (7h23)'],
    [23,10,25,'Início da 3ª caminhada (5h40)'],[23,20,25,'Orion decola da Lua'],[24,21,15,'Motor aceso rumo à Terra'],
    [25,15,33,'Mattingly sai da nave (1h24)*'],[27,14,45,'Pouso no Pacífico']];
  const X = (d,h,m) => 110 + ((d-16)+(h+m/60)/24)*(1700/12);
  const y = 372; let s = '';
  for (let d=16; d<=28; d++) { const x=X(d,0,0); s += `<line x1=${x} x2=${x} y1=${y-14} y2=${y+14} stroke="${C.g}" stroke-width=2 />`;
    if (d<28) s += `<text class=tg x=${x+70.8} y=${y+62} text-anchor=middle>${d}</text>`; }
  s += `<line x1=${X(16,0,0)} x2=${X(28,0,0)} y1=${y} y2=${y} stroke="${C.g}" stroke-width=2 />`;
  const a=X(20,21,23), b=X(23,20,25);
  s += `<rect x=${a} y=${y-9} width=${b-a} height=18 rx=4 fill="${C.o}"/>`;
  s += `<text x=${(a+b)/2} y=${y-72} text-anchor=middle style="fill:${C.o};font-weight:600">71h02 na superfície</text>`;
  ev.forEach((e,i)=>{ const x=X(...e), lua=i>=3&&i<=7;
    s += `<circle cx=${x} cy=${y} r=10 fill="${C.bg}" stroke="${lua?C.o:C.w}" stroke-width=5 />`;
    // evita números sobrepostos nos pares próximos
    const dx = {0:-6,1:12,6:-8,7:8}[i]||0;
    s += `<text x=${x+dx} y=${y-28} text-anchor=middle style="font-weight:600">${i+1}</text>`; });
  let t = '';
  ev.forEach((e,i)=>{ const col=i<6?0:1, r=i<6?i:i-6, x=96+col*970, yy=498+r*68;
    t += T(x,yy,`${i+1}`,`width:44px;text-align:right;font-weight:600;color:${i>=3&&i<=7?C.o:C.w}`)
      + T(x+72,yy,`${e[0]} abr`,`color:${C.g};width:110px`) + T(x+190,yy,`${String(e[1]).padStart(2,'0')}h${String(e[2]).padStart(2,'0')}`,'width:110px')
      + T(x+304,yy,e[3],'white-space:nowrap;letter-spacing:-.01em'); });
  return page('Onze dias entre a Flórida e o Pacífico','Principais eventos da Apollo 16, abril de 1972. Hora padrão do leste dos EUA; em Brasília, 2 horas a mais.', svg(s)+t,
   '*O folheto imprime 12h45 e 15h43. Aqui valem os registros da NASA, 12h54 e 15h33; o primeiro é o que fecha com a duração total impressa, 11 dias e 1h51.');
}

/* ---------- 2. três caminhadas ---------- */
function eva() {
  const d=[['1ª','21 de abril','7h11',431,'Estação científica, crateras Flag e Spook','4,2 km','29,9 kg'],
           ['2ª','22 de abril','7h23',443,'Encosta da montanha Stone','11,3 km','29,0 kg'],
           ['3ª','23 de abril','5h40',340,'Borda da cratera North Ray','11,4 km','35,4 kg']];
  const x0=390, k=960/480; let s='',t='';
  for(let h=0;h<=8;h+=2){const x=x0+h*60*k; s+=`<line x1=${x} x2=${x} y1=300 y2=800 stroke="${C.l}" stroke-width=2 /><text class=tg x=${x} y=286 text-anchor=middle>${h?h+' h':'0'}</text>`;}
  t+=T(1424,254,'no jipe','width:180px;text-align:right;color:'+C.g)+T(1644,254,'amostras','width:180px;text-align:right;color:'+C.g);
  d.forEach((e,i)=>{const y=328+i*160;
    s+=`<rect x=${x0} y=${y} width=${e[3]*k} height=64 rx=4 fill="${C.o}"/><text x=${x0+20} y=${y+45} style="fill:${C.bg};font-weight:700;font-size:38px">${e[2]}</text>`;
    t+=T(96,y-4,`<b style="font-size:38px">${e[0]}</b><br><span class=g>${e[1]}</span>`,'width:260px;line-height:1.2')+T(x0,y+72,e[4],`background:${C.bg};padding:2px 14px 2px 0;margin-left:2px`)
     +T(1424,y+8,e[5],'width:180px;text-align:right;font-size:36px')+T(1644,y+8,e[6],'width:180px;text-align:right;font-size:36px');});
  t+=`<div class=a style="left:96px;top:822px;width:1728px;height:2px;background:${C.l}"></div>`
   +T(96,838,'Total','font-size:38px;font-weight:600')+T(x0,828,'20h14','font-size:56px;font-weight:600;line-height:1.1;color:'+C.o)+T(x0+210,844,'fora do módulo lunar',`color:${C.g}`)
   +T(1424,840,'26,9 km','width:180px;text-align:right;font-size:36px;font-weight:600')+T(1644,840,'95,7 kg','width:180px;text-align:right;font-size:36px;font-weight:600');
  return page('Três caminhadas, 20 horas e 14 minutos','Tempo de John Young e Charles Duke fora do Orion em cada saída', svg(s)+t,
   'Durações: folheto MR-11. Distâncias e massas: resumo da missão da NASA. O total de 95,7 kg é a pesagem oficial e supera em pouco a soma das três parcelas registradas.');
}

/* ---------- 3. números ---------- */
function numeros() {
  let s='',t='';
  t+=T(90,248,'71h02','font:600 200px/1 Inter Display;letter-spacing:-.04em;color:'+C.o)+T(96,460,'na superfície da Lua, o maior tempo até então','font-size:36px');
  [['20h14','fora do módulo lunar,<br>em três caminhadas'],['95 kg','de rochas e solo,<br>aproximadamente']].forEach((e,i)=>{const x=96+i*440;
    t+=T(x-3,580,e[0],'font:600 100px/1 Inter Display;letter-spacing:-.03em')+T(x,696,e[1],`color:${C.g};width:420px`);});
  const x0=1090,p=68; for(let i=0;i<33;i++){const c=i%11,r=Math.floor(i/11),x=x0+26+c*p,y=520+r*p*1.05-228;
    s+= i<32?`<circle cx=${x} cy=${y} r=21 fill="${C.w}"/>`:`<circle cx=${x} cy=${y} r=19 fill="none" stroke="${C.o}" stroke-width=4 /><path d="M${x-13} ${y+13}L${x+13} ${y-13}" stroke="${C.o}" stroke-width=4 />`;}
  t+=T(x0,488,'33 experimentos principais','font-size:36px;font-weight:600;width:730px')
   +T(x0,540,'32 realizados e <span class=o>1 perdido</span>: o fluxo de calor, depois que o cabo se rompeu',`color:${C.g};width:734px`);
  t+=T(x0-3,664,'313 gamas','font:600 72px/1 Inter Display;letter-spacing:-.02em')+T(x0,748,'o magnetismo mais forte medido até então na Lua. Na Terra, vai de 30 mil a 50 mil gamas',`color:${C.g};width:734px`);
  s+=`<line x1=1020 x2=1020 y1=262 y2=860 stroke="${C.l}" stroke-width=2 />`;
  return page('A Apollo 16 em números','O balanço que a NASA publicou em 1972', svg(s)+t,
   'Fonte: NASA, folheto MR-11 (1972). Recordes válidos naquela data, antes da Apollo 17. 1 gama = 1 nanotesla.');
}

/* ---------- 4. anatomia ---------- */
function anatomia() {
  const k=66, L=C.w, D='#C9C5BD', M='#8B8A86', E='#3A404C';
  // Casper: cone (3,5 m), cilindro (4,7 m), tubeira (2,8 m); diâmetro 3,9 m
  const cy=520, x0=126, R=1.95*k; let s='';
  const xc=x0+3.4*k, xs=xc+4.75*k, xn=xs+2.75*k;
  s+=`<path d="M${x0-26} ${cy-9}h20v-7l10-6v44l-10-6v-7h-20z" fill="${M}"/>`; // sonda de acoplamento
  s+=`<path d="M${x0+4} ${cy-30} Q${x0+8} ${cy-40} ${x0+22} ${cy-44} L${xc-16} ${cy-R+3} Q${xc-4} ${cy-R} ${xc} ${cy-R+10} V${cy+R-10} Q${xc-4} ${cy+R} ${xc-16} ${cy+R-3} L${x0+22} ${cy+44} Q${x0+8} ${cy+40} ${x0+4} ${cy+30}Z" fill="${L}"/>`;
  s+=`<path d="M${x0+22} ${cy+44}L${x0+22} ${cy+14}L${xc} ${cy+46}V${cy+R-10}Q${xc-4} ${cy+R} ${xc-16} ${cy+R-3}Z" fill="${M}" opacity=".45"/>`;
  s+=`<path d="M${x0+72} ${cy-62}V${cy+62}" stroke="${M}" stroke-width=2 />`;
  s+=`<path d="M${x0+112} ${cy-52}l26 -11 v24 l-26 7z" fill="${E}"/><rect x=${x0+126} y=${cy-20} width=62 height=56 rx=10 fill="none" stroke="${M}" stroke-width=3 /><circle cx=${x0+157} cy=${cy+4} r=9 fill="${E}"/>`;
  s+=`<rect x=${xc+4} y=${cy-R} width=${4.75*k-4} height=${2*R} fill="${D}"/><rect x=${xc+4} y=${cy+48} width=${4.75*k-4} height=${R-48} fill="${M}" opacity=".5"/>`;
  s+=`<rect x=${xc+4} y=${cy-R} width=26 height=${2*R} fill="${L}"/><path d="M${xc+34} ${cy-R}V${cy+R}M${xs-46} ${cy-R}V${cy+R}" stroke="${M}" stroke-width=3 />`;
  // radiadores
  for(let i=0;i<4;i++) s+=`<path d="M${xs-46} ${cy-96+i*64}H${xs}" stroke="${M}" stroke-width=2 />`;
  // propulsores de controle
  const quad=(x,y,h)=>`<rect x=${x-14} y=${y-14} width=28 height=28 fill="${L}" stroke="${E}" stroke-width=2 /><path d="M${x-14} ${y-5}l-22 -8v26l22 -8zM${x+14} ${y-5}l22 -8v26l-22 -8z${h?'':`M${x-5} ${y-14}l-8 -22h26l-8 22zM${x-5} ${y+14}l-8 22h26l-8 -22z`}" fill="${M}" stroke="${E}" stroke-width=2 />`;
  const xq=xc+100; s+=quad(xq,cy,0);
  s+=`<rect x=${xq-12} y=${cy-R-12} width=24 height=12 fill="${L}"/><path d="M${xq-12} ${cy-R-9}l-20 -6v16l20-4zM${xq+12} ${cy-R-9}l20 -6v16l-20-4z" fill="${M}"/>`;
  s+=`<rect x=${xq-12} y=${cy+R} width=24 height=12 fill="${L}"/><path d="M${xq-12} ${cy+R+9}l-20 6v-16l20 4zM${xq+12} ${cy+R+9}l20 6v-16l-20 4z" fill="${M}"/>`;
  // tubeira
  s+=`<path d="M${xs} ${cy-34}h16v68h-16z" fill="${E}"/><path d="M${xs+16} ${cy-20}C${xs+56} ${cy-60} ${xs+110} ${cy-76} ${xn} ${cy-84}V${cy+84}C${xs+110} ${cy+76} ${xs+56} ${cy+60} ${xs+16} ${cy+20}Z" fill="${M}"/><path d="M${xs+106} ${cy-75}V${cy+75}" stroke="${E}" stroke-width=3 /><path d="M${xn-5} ${cy-84}h7v168h-7z" fill="${D}"/>`;
  // antena de alto ganho (quatro pratos) sob a traseira
  s+=`<path d="M${xs-14} ${cy+R}v34" stroke="${M}" stroke-width=6 /><path d="M${xs-52} ${cy+R+34}h36l-5 14h-26zM${xs-12} ${cy+R+34}h36l-5 14h-26z" fill="${L}"/>`;

  // Orion de frente: altura 7,0 m; 9,4 m entre pés opostos
  const lx=1500, gy=790, m=v=>v*k;
  const px=(a)=>lx+m(a), py=(b)=>gy-m(b); const P=a=>a.map(q=>px(q[0]).toFixed(1)+','+py(q[1]).toFixed(1)).join(' ');
  const poly=(a,f,e='')=>`<polygon points="${P(a)}" fill="${f}" ${e}/>`, ln=(a,w,c)=>`<polyline points="${P(a)}" fill="none" stroke="${c}" stroke-width=${w} stroke-linejoin=round />`;
  s+=`<line x1=${px(-4.9)} x2=${px(4.9)} y1=${gy+1} y2=${gy+1} stroke="${C.g}" stroke-width=2 />`;
  for(const q of [-1,1]){ // pernas laterais
    s+=ln([[q*2.05,2.75],[q*3.0,2.45],[q*4.2,.16]],12,M)+ln([[q*2.0,1.35],[q*3.62,1.25]],6,M)+ln([[q*2.1,2.7],[q*3.4,1.68]],5,M);
    s+=`<path d="M${px(q*4.2)-31} ${py(.16)}h62l-9 ${m(.16)}h-44z" fill="${D}"/>`; }
  s+=poly([[-.55,1.25],[.55,1.25],[.78,.5],[-.78,.5]],E); // tubeira de descida
  s+=poly([[-2.1,1.3],[2.1,1.3],[2.1,2.95],[-2.1,2.95]],C.o)+poly([[-2.1,1.3],[-1.0,1.3],[-1.0,2.95],[-2.1,2.95]],'#000','opacity=".22"')+poly([[1.0,1.3],[2.1,1.3],[2.1,2.95],[1.0,2.95]],'#000','opacity=".22"');
  // perna da frente com escada
  s+=ln([[-.16,2.9],[-.16,.9]],4,L)+ln([[.16,2.9],[.16,.9]],4,L); for(let i=0;i<9;i++) s+=ln([[-.16,1.0+i*.22],[.16,1.0+i*.22]],3,L);
  s+=ln([[0,.95],[0,.16]],12,M)+`<path d="M${px(0)-31} ${py(.16)}h62l-9 ${m(.16)}h-44z" fill="${D}"/>`;
  s+=poly([[-.55,2.95],[.55,2.95],[.62,3.12],[-.62,3.12]],L); // plataforma
  // estágio de subida
  s+=poly([[-2.15,3.35],[-1.2,3.2],[-1.2,4.95],[-1.75,5.05],[-2.25,4.6]],M)+poly([[1.2,3.2],[1.75,3.35],[1.95,4.0],[1.75,4.9],[1.2,4.95]],M);
  s+=poly([[-.95,3.12],[.95,3.12],[1.45,3.75],[1.45,4.95],[.95,5.65],[-.95,5.65],[-1.45,4.95],[-1.45,3.75]],D);
  s+=poly([[-.55,3.12],[.55,3.12],[.55,5.65],[-.55,5.65]],L);
  s+=poly([[-1.22,5.0],[-.62,5.12],[-.62,4.35]],C.bg)+poly([[1.22,5.0],[.62,5.12],[.62,4.35]],C.bg);
  s+=`<rect x=${px(-.41)} y=${py(4.02)} width=${m(.82)} height=${m(.82)} rx=4 fill="none" stroke="${M}" stroke-width=4 />`;
  s+=poly([[-.5,5.65],[.5,5.65],[.42,5.95],[-.42,5.95]],M); // túnel de acoplamento
  // quadras de propulsores
  for(const q of [-1,1]) {const x=px(q*2.55),y=py(4.75); s+=ln([[q*1.7,4.7],[q*2.55,4.75]],5,M)+`<rect x=${x-8} y=${y-9} width=16 height=18 fill="${L}"/><path d="M${x-4} ${y-9}l-6 -15h20l-6 15zM${x-4} ${y+9}l-6 15h20l-6 -15z" fill="${D}"/>`;}
  // radar de aproximação e antena em banda S
  s+=ln([[0,5.65],[0,6.35]],6,M)+`<path d="M${px(-.33)} ${py(6.62)}a${m(.33)} ${m(.36)} 0 0 0 ${m(.66)} 0z" fill="${L}"/>`;
  s+=ln([[1.1,5.4],[1.55,6.1]],5,M)+`<ellipse cx=${px(1.62)} cy=${py(6.25)} rx=22 ry=13 transform="rotate(-32 ${px(1.62)} ${py(6.25)})" fill="${L}"/>`;
  s+=ln([[-1.05,5.5],[-1.25,6.95]],3,D);
  // chamadas
  const ld=(a)=>`<polyline points="${a}" fill="none" stroke="${C.g}" stroke-width=2 />`;
  s+=ld(`${x0+120},${cy-86} ${x0+120},352`)+ld(`${xc+190},${cy-R-4} ${xc+190},352`)+ld(`${xs+110},${cy+80} ${xs+110},700`)+ld(`${xc+100},${cy+R+18} ${xc+100},700`);
  let t=T(96,300,'Módulo de comando','white-space:nowrap')+T(xc+130,300,'Módulo de serviço')+T(x0+40,704,'Propulsores<br>de controle','width:260px;text-align:center').replace(`left:${x0+40}px`,`left:${xc+100-130}px`)
   +T(xs-40,704,'Motor principal','width:300px;text-align:center');
  t+=T(910,442,'Estágio<br>de subida','width:270px;text-align:right')+T(910,582,'Estágio<br>de descida','width:270px;text-align:right');
  s+=ld(`1196,${py(4.6)} ${px(-2.8)},${py(4.6)}`)+ld(`1196,${py(2.35)} ${px(-3.15)},${py(2.35)}`);
  // legendas das naves
  t+=T(96,812,`<b style="font-size:38px">Casper</b> <span class=g>levou os três até a órbita lunar e trouxe os três de volta. Só o cone chegou à Terra.</span>`,'width:880px')
   +T(1064,812,`<b style="font-size:38px">Orion</b> <span class=g>levou Young e Duke à superfície. A parte de baixo ficou em Descartes.</span>`,'width:760px');
  // escala
  const ex=1824-2*k; s+=`<path d="M${ex} 236v14h${2*k}v-14" fill="none" stroke="${C.g}" stroke-width=3 />`; t+=T(ex-90,226,'2 m',`width:70px;text-align:right;color:${C.g}`);
  return page('Casper e Orion, as duas naves da missão','Silhuetas simplificadas, na mesma escala aproximada', svg(s)+t,
   'Dimensões aproximadas: Casper, 11 m de comprimento e 3,9 m de diâmetro; Orion, 7 m de altura.');
}

/* ---------- 5. cabo ---------- */
function cabo() {
  let s='',t=''; const g=470;
  s+=`<path d="M96 ${g} Q300 ${g-8} 520 ${g} T1120 ${g} V812 H96Z" fill="#23262C"/><path d="M96 ${g} Q300 ${g-8} 520 ${g} T1120 ${g}" fill="none" stroke="${C.g}" stroke-width=3 />`;
  // estação central
  s+=`<rect x=170 y=${g-78} width=110 height=66 fill="${C.w}"/><path d="M180 ${g-12}v12M270 ${g-12}v12" stroke="${C.g}" stroke-width=6 /><path d="M225 ${g-78}V${g-158}" stroke="${C.w}" stroke-width=7 />`;
  // caixa eletrônica
  s+=`<rect x=690 y=${g-42} width=84 height=42 fill="${C.w}"/>`;
  // cabo rompido
  s+=`<rect x=280 y=${g-54} width=20 height=30 fill="${C.o}"/><path d="M690 ${g-16}C620 ${g-6} 540 ${g-6} 460 ${g-6}S385 ${g-12} 362 ${g-34}" fill="none" stroke="${C.o}" stroke-width=9 stroke-linecap=round />`;
  // sondas
  [850,1020].forEach((x,i)=>{s+=`<rect x=${x-11} y=${g+2} width=22 height=208 fill="${C.bg}"/><rect x=${x-5} y=${g+70} width=10 height=132 fill="${C.b}"/><path d="M774 ${g-20+i*8}C${800+i*60} ${g-34} ${x} ${g-34} ${x} ${g+70}" fill="none" stroke="${C.g}" stroke-width=4 />`;
    for(let q=0;q<4;q++) s+=`<circle cx=${x} cy=${g+80+q*38} r=8 fill="${C.b}"/>`;});
  // calor subindo
  for(let i=0;i<4;i++){const x=180+i*140;s+=`<path d="M${x} 742V${646}M${x-14} 664l14 -20 14 20" fill="none" stroke="${C.g}" stroke-width=4 stroke-linecap=round stroke-linejoin=round />`;}
  t+=T(96,266,'Estação central')+T(300,336,'Cabo solto no conector',`width:330px;white-space:nowrap;text-align:center;font-weight:600;color:${C.o}`)+T(622,376,'Eletrônica','width:220px;text-align:center')
   +T(590,690,'Duas sondas previstas,<br>com sensores de temperatura','width:520px;text-align:right;color:'+C.b)+T(150,560,'Calor que sobe do interior','color:'+C.w)+T(96,826,'Esquema fora de escala','color:'+C.g);
  // gráfico
  const bx=1240, by=742, u=14.5;
  s+=`<line x1=1170 x2=1170 y1=262 y2=812 stroke="${C.l}" stroke-width=2 /><line x1=${bx} x2=1824 y1=${by} y2=${by} stroke="${C.g}" stroke-width=2 />`;
  [['Apollo 15',21,1],['Apollo 16',0,0],['Apollo 17',16,1]].forEach((e,i)=>{const x=bx+22+i*195,w=150; if(e[2]) s+=`<rect x=${x} y=${by-e[1]*u} width=${w} height=${e[1]*u} fill="${C.b}"/><text x=${x+w/2} y=${by-e[1]*u-16} text-anchor=middle style="font-size:44px;font-weight:600">${e[1]}</text>`;
    else s+=`<rect x=${x} y=${by-18.5*u} width=${w} height=${18.5*u} fill="none" stroke="${C.o}" stroke-width=3 stroke-dasharray="10 9"/><text x=${x+w/2} y=${by-128} text-anchor=middle style="fill:${C.o};font-weight:600">sem</text><text x=${x+w/2} y=${by-88} text-anchor=middle style="fill:${C.o};font-weight:600">medida</text>`;
    s+=`<text class=tg x=${x+w/2} y=${by+46} text-anchor=middle>${e[0]}</text>`;});
  t+=T(bx,258,'<b>Fluxo de calor da Lua</b><br><span class=g>miliwatts por metro quadrado</span>','width:590px')+T(bx,806,'Só a 16 pousou em plenas terras altas','width:600px;white-space:nowrap');
  return page('Um tropeço no cabo e a medida que faltou','John Young enroscou o pé no fio e o experimento de fluxo de calor da Apollo 16 se perdeu', svg(s)+t,
   'O calor que escapa ajuda a estimar os elementos radioativos no interior da Lua. Valores revisados por Langseth e colegas em 1976. Fontes: folheto MR-11 e NASA NTRS.');
}

/* ---------- 6. 1972 x hoje ---------- */
function hoje() {
  const r=[['Rochas de Descartes','Esperava-se lava. Vieram brechas, fragmentos soldados pelo calor.','Origem em impactos; material lançado por grandes bacias.'],
   ['Magnetismo','As medições sugeriam um campo antigo, acima de 2.000 gamas.','Em debate: dínamo duradouro, surtos fortes e breves ou efeito de impactos.'],
   ['Calor interno','Só a Apollo 15 tinha medido. O cabo da 16 se rompeu.','Apollo 17 mediu em 1972; a Blue Ghost, em 2025, com resultado ainda preliminar.'],
   ['Hidrogênio da Terra','Câmera ultravioleta fotografa a nuvem a partir da Lua.','Observatório Carruthers, lançado em 2025 para estudar a mesma nuvem.'],
   ['Gente na Lua','Faltava a Apollo 17, marcada para dezembro.','Artemis II contornou a Lua em abril de 2026; pouso previsto para 2028.']];
  let t=''; const y0=314,h=122;
  t+=`<div class=a style="left:1100px;top:226px;width:724px;height:${h*5+94}px;background:${C.p};border-radius:6px"></div>`;
  t+=T(440,240,'1972','font-size:44px;font-weight:600;line-height:1.2')+T(1128,240,'Hoje',`font-size:44px;font-weight:600;line-height:1.2;color:${C.o}`);
  r.forEach((e,i)=>{const y=y0+i*h; t+=`<div class=a style="left:96px;top:${y-6}px;width:1728px;height:2px;background:${C.l}"></div>`
    +T(96,y+12,e[0],'width:320px;font-weight:600')+T(440,y+12,e[1],`width:620px;color:${C.g}`)+T(1128,y+12,e[2],'width:676px');});
  return page('O que mudou de 1972 para cá','As perguntas do folheto da NASA e o estado delas em dezembro de 2026', t,
   'Fontes: folheto MR-11 (NASA, 1972); NASA; Science Advances (2025); Nature Geoscience (2026); resumos da EGU (2026).');
}

(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
  for (const [n,f] of [['01_linha_do_tempo',linha],['02_tres_caminhadas',eva],['03_numeros_da_missao',numeros],['04_anatomia_casper_orion',anatomia],['05_cabo_do_fluxo_de_calor',cabo],['06_1972_e_hoje',hoje]]) {
    await p.setContent(f()); await p.evaluate(()=>document.fonts.ready); await p.screenshot({path:`${OUT}/${n}.png`}); console.log(n); }
  await b.close(); })();
