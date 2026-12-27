// Eixo linear que se abre: 0-400, 0-3.500, 0-50.000 gammas. Barras sempre proporcionais ao eixo mostrado.
const DUR=17.5;let lua,terra;const X0=96,WD=1728;
async function init(){lua=sphere(await img('tex/lua.jpg'),240,0,0,[-.6,.3,.75],{exp:1.5});terra=sphere(await img('tex/terra.jpg'),240,60,10,[-.6,.3,.75],{exp:1.5,atm:1})}
const fmt=n=>String(n).replace(/\B(?=(\d{3})+$)/g,'.');
function draw(x,t){const lg=a=>Math.log(a),mx=Math.exp(mix(mix(lg(400),lg(3500),ss(4.0,5.8,t)),lg(50000),ss(8.2,10.4,t)));const P=v=>X0+WD*v/mx;
 title(x,'Magnetismo: Lua e Terra','Intensidade do campo, em gamas (1 gama = 1 nanotesla)',vis(t,.1));
 // eixo
 const ax=vis(t,.6),yA=948;x.save();x.globalAlpha=ax;line(x,[[X0,yA],[X0+WD,yA]],C.g,2,.7);
 for(const[st,lo,hi]of[[100,0,900],[500,900,5000],[2500,5000,16000],[10000,16000,1e6]]){// passos com transicao suave
  const a=ss(lg(lo||1)-.12,lg(lo||1)+.12,lg(mx))*(1-ss(lg(hi)-.12,lg(hi)+.12,lg(mx)));if(a<=0)continue;for(let v=0;v<=mx*1.0001;v+=st){const u=P(v);line(x,[[u,250],[u,yA+10]],C.g,1.5,.22*a);if(v===0)continue;txt(x,fmt(v),Math.min(u,X0+WD),yA+50,{size:32,col:C.g,al:u>X0+WD-60?'right':'center',a})}}txt(x,'0',X0,yA+50,{size:32,col:C.g});x.restore();
 const row=(y,im,nome,val,a,v0,v1,col,open,g)=>{if(a<=0)return;x.save();x.globalAlpha=a;x.drawImage(im,X0,y-92,72,72);txt(x,nome,X0+92,y-42,{size:38});
  const w0=P(v0),w1=mix(w0,Math.max(P(v1),w0),g);
  if(open){const ab=WD*400/mx,gr=x.createLinearGradient(w1,0,w1+ab,0);gr.addColorStop(0,hex(col,.55));gr.addColorStop(1,hex(col,0));x.fillStyle=gr;x.fillRect(w1,y,ab*g,64)}
  x.fillStyle=col;x.fillRect(X0,y,Math.max(w1-X0,0),64);x.restore();return w1};
 // 1
 let g=ss(1.3,2.8,t),w=row(372,lua,'Lua, perto da cratera North Ray: medido em 1972',0,vis(t,.8),0,313,C.o,false,g);
 txt(x,fmt(Math.round(313*g)),w+24,372+50,{size:52,wt:600,a:vis(t,1.2)});
 g=ss(5.0,6.4,t);w=row(572,lua,'Lua, há entre 3 e 4,6 bilhões de anos: inferência de 1972',0,vis(t,4.4),0,2000,C.o,true,g);
 if(w)txt(x,g<1?fmt(Math.round(2000*g)):'mais de 2.000',mix(w+24,w+24+WD*400/mx,g),572+50,{size:52,wt:600,a:vis(t,4.9)});
 // 3: faixa
 const a3=vis(t,8.8);if(a3>0){g=ss(9.2,11.2,t);row(772,terra,'Terra: faixa citada no folheto de 1972',0,a3,0,30000*Math.min(1,g/.7),C.b,false,1);
  const wa=P(30000),wb=mix(wa,P(50000),cl((g-.7)/.3));if(g>.7){x.save();x.globalAlpha=a3;x.fillStyle=hex(C.b,.38);x.fillRect(wa,772,wb-wa,64);x.strokeStyle=C.b;x.lineWidth=2;x.strokeRect(wa,773,wb-wa,62);x.restore();
  }txt(x,'30.000 a 50.000',wa-26,772+50,{size:52,wt:600,col:C.bg,al:'right',a:vis(t,11)})}
 const z=vis(t,12.6);txt(x,'Na mesma escala, o campo da Lua quase some:\nem North Ray, cerca de 100 a 160 vezes mais fraco.',700,372+20,{size:38,a:z,bg:C.bg});
}
