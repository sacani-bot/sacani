const {chromium}=require('playwright');const fs=require('fs');
const U=Object.fromEntries(fs.readFileSync(process.argv[2],'utf8').split('\n').filter(l=>/http/.test(l)).map(l=>l.split(' ').slice(0,2)));
(async()=>{const b=await chromium.launch({args:['--no-proxy-server']});let ok=0,ruim=0;const c=(n,v,x)=>{v?ok++:ruim++;console.log(v?'ok  ':'RUIM',n,v?'':JSON.stringify(x))};
 const abre=async()=>{const x=await b.newContext();const pedidos=[],erros=[];await x.route(/googletagmanager|facebook|googlesyndication/,r=>{pedidos.push(r.request().url());r.fulfill({contentType:'text/javascript',body:''})});const p=await x.newPage();p.on('pageerror',e=>erros.push(String(e)));p.on('request',r=>{if(/burst-falso/.test(r.url()))pedidos.push(r.url())});return{x,p,pedidos,erros}};
 const nomes=async x=>(await x.cookies()).map(k=>k.name+'='+k.value).join(' ');
 let {x,p,pedidos,erros}=await abre();await p.goto(U.bom);await p.waitForTimeout(500);
 c('antes de escolher: nenhum pedido',!pedidos.length,pedidos);c('antes: nenhum cookie',!(await nomes(x)),await nomes(x));c('aviso aparece',await p.isVisible('.sta-aviso'));
 const n=await p.locator('.sta-anuncio').count();c('blocos na matéria entre 2 e 5',n>=2&&n<=5,n);c('blocos escondidos antes',await p.locator('.sta-anuncio:visible').count()==0);
 const [w1,w2]=[await p.locator('[data-sta=aceitar]').boundingBox(),await p.locator('[data-sta=recusar]').boundingBox()];c('aceitar e recusar do mesmo tamanho',Math.abs(w1.width-w2.width)<1&&w1.height==w2.height);
 await p.click('[data-sta=recusar]');await p.waitForTimeout(400);await p.reload();await p.waitForTimeout(400);c('recusar: zero pedidos, aviso some',!pedidos.length&&!(await p.isVisible('.sta-aviso')),pedidos);c('cookie m0a0',/sta_escolha=m0a0/.test(await nomes(x)));
 await p.click('[data-sta-abrir]');await p.check('[name=medicao]');await p.click('[data-sta=salvar]');await p.waitForTimeout(500);
 c('só medição: google e burst, sem meta nem anúncio',pedidos.some(u=>/gtag/.test(u))&&pedidos.some(u=>/burst/.test(u))&&!pedidos.some(u=>/facebook|syndication/.test(u)),pedidos);
 const dl=await p.evaluate(()=>JSON.stringify([].map.call(dataLayer,a=>[].slice.call(a))));c('consent mode negando anúncio, antes do config',/"consent","default".*"ad_storage":"denied"/.test(dl)&&dl.indexOf('consent')<dl.indexOf('config'),dl);
 await p.click('[data-sta-abrir]');await p.uncheck('[name=medicao]');await Promise.all([p.waitForNavigation(),p.click('[data-sta=salvar]')]);await p.waitForTimeout(400);c('retirar a permissão apaga burst_uid',!/burst_uid/.test(await nomes(x)),await nomes(x));c('sem erro de script',!erros.length,erros);await x.close();
 ({x,p,pedidos,erros}=await abre());await p.goto(U.bom);await p.click('[data-sta=aceitar]');await p.waitForTimeout(500);
 c('aceitar: google, meta, burst, adsense',['gtag','fbevents','burst','adsbygoogle'].every(k=>pedidos.some(u=>u.includes(k))),pedidos);c('blocos visíveis com ins',await p.locator('.sta-anuncio:visible ins').count()==n);
 for(const k of ['getty','antigo','nc']){pedidos.length=0;await p.goto(U[k]);await p.waitForTimeout(300);c(k+': sem anúncio',await p.locator('.sta-anuncio').count()==0&&!pedidos.some(u=>/syndication/.test(u)))}
 await p.goto(U.caixa);c('não entra dentro de citação',await p.locator('blockquote .sta-anuncio').count()==0);
 pedidos.length=0;await p.goto('http://127.0.0.1:8123/');await p.waitForTimeout(300);c('capa sem AdSense',!pedidos.some(u=>/syndication/.test(u)));c('rodapé com 4 links',await p.locator('.sta-rodape a').count()==4);
 await p.goto(U.bom+'?sta_previa=1');c('prévia só para admin',await p.locator('.sta-previa').count()==0);c('sem erro de script (2)',!erros.length,erros);
 console.log(ok,'ok',ruim,'ruins');await b.close()})()
