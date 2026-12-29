// Leitor de Artigos: interface. Pergunta o estado ao servidor e mostra cada resultado assim que fica pronto.
const $ = (s, e = document) => e.querySelector(s), app = $('#app');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const CAT = { contexto: 'Contexto', metodo: 'Método', resultado: 'Resultado', discussao: 'Discussão', limite: 'Limite' };
const COR = { grifos: '--contexto', figuras: '--metodo', historia: '--resultado', mapa: '--discussao', podcast: '--limite', storyboard: '--contexto', video: '--metodo', animacoes: '--resultado', slides: '--discussao' };
let P = null, etapa = 'grifos', relogio = null, desenhada = '', pid = null, manual = false, conectado = true, guardado = null;

function avisa(t) { $('#aviso').textContent = t; clearTimeout(avisa.t); avisa.t = setTimeout(() => $('#aviso').textContent = '', 6000); }
async function api(url, op) {
  let r; try { r = await fetch(url, op); } catch { throw new Error('O aplicativo não respondeu. Veja se a janela dele continua aberta.'); }
  const d = await r.json().catch(() => ({})); if (!r.ok) throw new Error(d.erro || 'Algo deu errado.'); return d;
}
const manda = (url, corpo, metodo = 'POST') => api(url, { method: metodo, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corpo || {}) });
const arq = (e, n) => `/arquivos/${pid}/${e}/${encodeURIComponent(n)}?v=${P.etapas[e]?.versao || 0}`;
const dados = async (e, n) => (await fetch(arq(e, n))).json();
const tenta = fn => async (...a) => { try { await fn(...a); } catch (e) { avisa(e.message); } };

/* ---------- entrada ---------- */
async function entrada() {
  clearTimeout(relogio); P = null; pid = null; document.title = 'Leitor de Artigos';
  const [cfg, ps] = await Promise.all([api('/api/config'), api('/api/projetos')]);
  conectado = cfg.conectado;
  app.innerHTML = `<main class="entrada"><header><div class="marca"><span>Leitor de Artigos</span></div><button data-a="ajustes">Ajustes</button></header>
${conectado ? '' : '<div class="pendencia"><div><b>Falta só entrar com a sua conta Claude</b><p>É a mesma conta do claude.ai, em um plano pago. Não precisa de chave: o aplicativo instala o Claude Code, se faltar, e abre a página de login.</p></div><button class="forte" data-a="conectar">Entrar com a minha conta Claude</button></div>'}
  <button class="solta" data-a="escolher"><h1>Solte um artigo científico e <mark>receba a leitura pronta</mark></h1>
  <p>Os agentes grifam o PDF, contam a história, montam o mapa mental, os roteiros, as animações e a apresentação. Cada parte aparece assim que fica pronta.</p><span class="botao">Escolher PDF</span></button>
  ${ps.length ? `<section class="lista"><h2>Artigos lidos</h2><ul>${ps.map(p => `<li><a href="#${p.id}"><b>${esc(p.titulo || p.nome)}</b><small>${p.paginas} páginas · ${new Date(p.criado * 1000).toLocaleDateString('pt-BR')} · ${p.rodando ? 'em leitura, ' : ''}${p.feitas} de ${p.total} partes prontas</small></a><button data-a="apagar" data-id="${p.id}" aria-label="Apagar ${esc(p.titulo || p.nome)}">Apagar</button></li>`).join('')}</ul></section>` : ''}</main>`;
}
async function envia(f) {
  if (!f) return; if (!/\.pdf$/i.test(f.name)) return avisa('Envie um arquivo PDF.');
  if (!conectado) { guardado = f; return conectar(); }
  const d = new FormData(); d.append('arquivo', f); avisa('Abrindo o artigo…');
  const r = await api('/api/projetos', { method: 'POST', body: d }); $('#aviso').textContent = ''; location.hash = r.id;
}
$('#arquivo').onchange = tenta(async e => { const f = e.target.files[0]; e.target.value = ''; await envia(f); });
addEventListener('dragover', e => { e.preventDefault(); $('.solta')?.classList.add('sobre'); });
addEventListener('dragleave', e => { if (!e.relatedTarget) $('.solta')?.classList.remove('sobre'); });
addEventListener('drop', tenta(async e => { e.preventDefault(); $('.solta')?.classList.remove('sobre'); await envia(e.dataTransfer.files[0]); }));

/* ---------- conta Claude ---------- */
async function conectar() {
  const d = $('#ajustes'); d.onclose = null; if (d.open) d.close();
  d.innerHTML = `<form><h2>Conectar a conta Claude</h2><p class="passo" role="status">Verificando…</p>
  <div class="ajuda" hidden><p>A página não abriu? <a target="_blank" rel="noopener">Abrir a página de login</a></p><label>Se a página mostrar um código, cole aqui<input type="text" autocomplete="off"></label><button>Enviar código</button></div>
  <div class="fim"><button type="button" data-f>Cancelar</button><button type="button" class="forte" data-r hidden>Tentar de novo</button></div></form>`;
  let vivo = true; const passo = $('.passo', d), ajuda = $('.ajuda', d);
  $('form', d).onsubmit = tenta(async e => { e.preventDefault(); const i = $('input', d); await manda('/api/conectar/codigo', { codigo: i.value }); i.value = ''; passo.textContent = 'Conferindo o código…'; });
  $('[data-f]', d).onclick = () => d.close(); $('[data-r]', d).onclick = tenta(conectar);
  d.onclose = () => { if (d.open) return; d.onclose = null; if (vivo) { vivo = false; guardado = null; api('/api/conectar', { method: 'DELETE' }).catch(() => {}); } };
  d.showModal(); await manda('/api/conectar'); let antes = '';
  while (vivo) {
    let s; try { s = await api('/api/conectar'); } catch (e) { s = { fase: 'erro', texto: e.message, link: '' }; } if (!vivo) return;
    if (s.fase + s.texto !== antes) { antes = s.fase + s.texto; passo.textContent = s.texto; passo.className = 'passo ' + s.fase; }
    ajuda.hidden = !s.link; if (s.link) $('a', ajuda).href = s.link; $('[data-r]', d).hidden = s.fase !== 'erro';
    if (s.fase === 'erro') { d.onclose = () => { if (d.open) return; d.onclose = null; guardado = null; }; return; }
    if (s.fase === 'pronto') { vivo = false; d.close(); conectado = true; avisa(s.texto); const f = guardado; guardado = null; if (f) return envia(f); return pid ? atualiza() : entrada(); }
    await new Promise(r => setTimeout(r, 1000));
  }
}

/* ---------- mesa ---------- */
async function abre(id) {
  pid = id; etapa = 'grifos'; desenhada = ''; manual = false;
  app.innerHTML = `<div class="mesa"><aside class="trilho"><div class="topo"><button class="link" data-a="inicio">Todos os artigos</button><h1></h1></div><nav aria-label="Partes"></nav><div class="pe"></div></aside><main class="palco"><div class="cab"></div><div class="faixas"></div><div class="cont"></div></main></div>`;
  await atualiza();
}
async function atualiza() {
  clearTimeout(relogio); const id = pid; if (!id) return;
  try { const d = await api('/api/projetos/' + id); if (id !== pid) return; P = d; trilho(); await palco(); }
  catch (e) { if (/não encontrado/.test(e.message)) return location.hash = ''; avisa(e.message); }
  if (id === pid) relogio = setTimeout(atualiza, P && Object.values(P.etapas).some(r => r.estado === 'rodando') ? 1200 : 4000);
}
const dura = s => s < 60 ? Math.round(s) + ' s' : Math.floor(s / 60) + ' min ' + String(Math.round(s % 60)).padStart(2, '0') + ' s';
function situacao(e) {
  const r = P.etapas[e]; if (r.estado === 'rodando') { const a = r.agentes.filter(x => x.estado === 'rodando').length; return a ? `${a} agente${a > 1 ? 's' : ''} trabalhando` : 'começando'; }
  if (r.estado === 'feita') return r.desatualizada ? 'pronta, com base antiga' : 'pronta em ' + dura(r.fim - r.inicio);
  if (r.estado === 'erro') return 'parou, precisa de você'; if (r.estado === 'pausada') return 'pausada';
  const f = P.ordem.find(o => o[0] === e)[2].filter(d => P.etapas[d].estado !== 'feita').map(d => P.ordem.find(o => o[0] === d)[1].toLowerCase()); return f.length ? 'espera: ' + f.join(' e ') : 'na fila';
}
function trilho() {
  document.title = (P.titulo || P.nome) + ' · Leitor'; $('.trilho h1').textContent = P.titulo || P.nome;
  const ls = Object.values(P.etapas), foco = document.activeElement?.dataset?.e;
  $('.trilho nav').innerHTML = P.ordem.map(([e, n]) => `<button class="et ${P.etapas[e].estado}" style="--c:var(${COR[e]})" data-a="etapa" data-e="${e}" aria-current="${e === etapa}"><b>${n}</b><small>${esc(situacao(e))}</small></button>`).join('');
  if (foco) $(`.et[data-e=${foco}]`)?.focus();
  const roda = ls.some(r => r.estado === 'rodando'), para = ls.some(r => r.estado === 'pausada' || r.estado === 'erro');
  $('.trilho .pe').innerHTML = `${ls.some(r => r.estado === 'feita') ? `<button data-a="tudo">Baixar tudo que está pronto</button>` : ''}${roda ? '<button data-a="pausar">Pausar</button>' : para ? '<button class="forte" data-a="continuar">Continuar a leitura</button>' : ''}<small>Uso do Claude: cerca de US$ ${P.custo.toFixed(2).replace('.', ',')} em preço de API</small>`;
}
function agentes(r) { return `<div class="agentes">${r.agentes.map(a => `<div class="ag ${a.estado}"><b>${esc(a.nome)}</b><span>${esc(a.tarefa)}</span><i>${a.estado === 'rodando' ? (a.letras < 0 ? 'na fila' : a.letras ? a.letras.toLocaleString('pt-BR') + ' letras' : 'lendo') : a.estado === 'feito' ? dura(a.fim - a.inicio) : 'parou'}</i></div>`).join('')}</div>`; }
async function palco() {
  const e = etapa, r = P.etapas[e], nome = P.ordem.find(o => o[0] === e)[1], prontos = r.arquivos.filter(a => a.rotulo);
  const chave = [e, r.versao, r.estado].join(), viva = r.estado === 'rodando';
  if (chave === desenhada) { if (viva) { const q = $('.cont .agentes'); if (q) q.outerHTML = agentes(r); } return; }
  const outra = !desenhada.startsWith(e + ','); desenhada = chave;
  $('.cab').innerHTML = `<h2>${nome}</h2>${r.estado === 'feita' || r.estado === 'erro' || r.estado === 'pausada' ? `<button data-a="refazer">${r.estado === 'feita' ? 'Refazer com um pedido' : 'Tentar de novo'}</button>` : ''}${prontos.length ? `<div class="baixar"><button class="forte" data-a="menu" aria-expanded="false">Exportar</button><div hidden>${prontos.map(a => `<a href="/arquivos/${pid}/${e}/${encodeURIComponent(a.nome)}?baixar=1" download>${esc(a.rotulo)}</a>`).join('')}</div></div>` : ''}`;
  $('.faixas').innerHTML = (r.erro ? `<div class="faixa erro"><p>${esc(r.erro)}</p></div>` : '') + (r.desatualizada ? '<div class="faixa"><p>Uma etapa anterior foi refeita depois desta. Refaça para usar a versão nova.</p></div>' : '') + (r.avisos.length ? `<div class="faixa">${r.avisos.map(a => `<p>${esc(a)}</p>`).join('')}</div>` : '');
  const aberto = !outra && !!$('.quem')?.open, c = $('.cont'), rolagem = $('.palco').scrollTop; if (outra) c.innerHTML = '';
  const tela = document.createElement('div'); let ok = false;
  if (r.arquivos.length) try { ok = await TELAS[e](tela, r); } catch (x) { console.error(x); }
  if (desenhada !== chave) return;
  if (ok === 'mantida') { const q = $('.cont .agentes'); if (q) q.outerHTML = agentes(r); return; }
  c.innerHTML = r.agentes.length ? (ok ? `<details class="quem" ${aberto ? 'open' : ''}><summary>${viva ? 'Ver os agentes em ação' : 'Agentes que trabalharam aqui'} (${r.agentes.length})</summary>${agentes(r)}</details>` : agentes(r)) : ok ? '' : `<p class="vazio">Esta parte começa sozinha. ${esc(situacao(e)[0].toUpperCase() + situacao(e).slice(1))}.</p>`;
  if (ok) { c.append(tela); tela.pronta?.(); } $('.palco').scrollTop = outra ? 0 : rolagem;
}

/* ---------- telas ---------- */
let G = [];
const pega = async () => G = await dados('grifos', 'grifos.json');
const TELAS = {
  async grifos(t, r) {
    if (!r.arquivos.some(a => a.nome === 'grifos.json')) return false; await pega();
    t.className = 'grifos';
    t.innerHTML = `<div>${P.tamanhos.map(([w, h], i) => `<div class="pag" id="pag${i + 1}"><img loading="lazy" width="${w}" height="${h}" src="/arquivos/${pid}/paginas/${i + 1}.jpg" alt="Página ${i + 1}">${G.filter(g => g.pag === i + 1).map(g => g.caixas.map((c, k) => `<button class="gr" data-a="grifo" data-g="${g.id}" data-c="${g.cat}" ${k ? 'tabindex="-1"' : ''} aria-label="Grifo ${g.id}" style="left:${c[0] * 100}%;top:${c[1] * 100}%;width:${(c[2] - c[0]) * 100}%;height:${(c[3] - c[1]) * 100}%;background:var(--${g.cat})"></button>`).join('')).join('')}</div>`).join('')}</div>
    <div class="notas"><div class="filtros">${Object.entries(CAT).map(([k, n]) => `<button data-a="filtro" data-c="${k}" aria-pressed="true" style="--c:var(--${k})">${n} ${G.filter(g => g.cat === k).length}</button>`).join('')}</div>
    ${G.map(g => `<button class="nota" data-a="nota" data-g="${g.id}" data-c="${g.cat}" style="--c:var(--${g.cat})"><small>${g.id} · página ${g.pag}</small><p><b>${esc(g.nota)}</b></p><p>${esc(g.traducao)}</p></button>`).join('')}</div>`;
    return true;
  },
  async figuras(t, r) {
    if (!r.arquivos.some(a => a.nome === 'figuras.json')) return false; const f = await dados('figuras', 'figuras.json'); if (!f.length) { t.innerHTML = '<p class="vazio">Este artigo não tem figuras nem tabelas.</p>'; return true; }
    t.className = 'figs'; t.innerHTML = f.map(x => `<figure><a href="${arq('figuras', x.arquivo)}" target="_blank"><img loading="lazy" src="${arq('figuras', x.arquivo)}" alt="${esc(x.titulo_pt)}"></a><figcaption><b>${esc(x.rotulo)}. ${esc(x.titulo_pt)}</b><p>${esc(x.legenda_pt)}</p><p>${esc(x.explicacao)}</p><p>Página ${x.pag} · ${x.largura} x ${x.altura} px · <a href="${arq('figuras', x.arquivo)}&baixar=1" download>Baixar PNG</a></p></figcaption></figure>`).join(''); return true;
  },
  async historia(t, r) {
    if (!r.arquivos.some(a => a.nome === 'historia.json')) return false; const h = await dados('historia', 'historia.json'); await pega(); const m = Object.fromEntries(G.map(g => [g.id, g]));
    t.className = 'folha'; t.innerHTML = `<h1>${esc(h.titulo)}</h1><p class="fina">${esc(h.linha_fina)}</p>` + h.paragrafos.map(p => `<p>${esc(p.texto)}${p.grifos.filter(x => m[x]).map(x => `<button class="ref" data-a="vai" data-g="${x}" style="--c:var(--${m[x].cat})" title="${esc(m[x].traducao)}">${x}</button>`).join('')}</p>`).join(''); return true;
  },
  async mapa(t, r) {
    if (!r.arquivos.some(a => a.nome === 'mapa.json')) return false; const m = await dados('mapa', 'mapa.json'), pais = new Set(m.nos.map(n => n.pai)), nivel1 = new Set(m.nos.filter(n => n.pai === 'centro').map(n => n.id));
    const op = { detalhes: true, fechados: new Set(m.nos.filter(n => nivel1.has(n.pai) && pais.has(n.id)).map(n => n.id)) }; let z = 1, x = 0, y = 0, d;
    t.innerHTML = `<div class="barra"><button data-m="caber">Ver inteiro</button><button data-m="mais" aria-label="Aproximar">+</button><button data-m="menos" aria-label="Afastar">−</button><button data-m="fechar">Só os ramos</button><button data-m="abrir">Abrir tudo</button><label><input type="checkbox" checked> Mostrar detalhes</label><small>Arraste para andar e clique num item para abrir ou fechar.</small></div><div class="mapa"></div>`;
    const q = $('.mapa', t), poe = () => { $('svg', q).style.transform = `translate(${x}px,${y}px) scale(${z})`; }, caber = () => { z = Math.min(q.clientWidth / d.largura, q.clientHeight / d.altura); x = (q.clientWidth - d.largura * z) / 2; y = (q.clientHeight - d.altura * z) / 2; poe(); };
    const pinta = () => { const a = d?.centro; d = mapaSVG(m, op); q.innerHTML = d.svg; if (a) { x += (a[0] - d.centro[0]) * z; y += (a[1] - d.centro[1]) * z; poe(); } };
    const zoom = (f, px = q.clientWidth / 2, py = q.clientHeight / 2) => { const n = Math.min(3, Math.max(.05, z * f)); x = px - (px - x) * n / z; y = py - (py - y) * n / z; z = n; poe(); };
    q.addEventListener('wheel', e => { e.preventDefault(); const b = q.getBoundingClientRect(); zoom(Math.exp(-e.deltaY * .0015), e.clientX - b.left, e.clientY - b.top); }, { passive: false });
    let pega = null; q.onpointerdown = e => { pega = { x: e.clientX - x, y: e.clientY - y, sx: e.clientX, sy: e.clientY, no: e.target.closest('.no') }; q.setPointerCapture(e.pointerId); };
    q.onpointermove = e => { if (pega) { x = e.clientX - pega.x; y = e.clientY - pega.y; poe(); } };
    q.onpointerup = e => { if (pega?.no && Math.hypot(e.clientX - pega.sx, e.clientY - pega.sy) < 5) { const i = pega.no.dataset.id; if (pais.has(i)) { op.fechados.has(i) ? op.fechados.delete(i) : op.fechados.add(i); pinta(); } } pega = null; };
    t.onclick = e => { const b = e.target.dataset.m; if (b === 'caber') caber(); if (b === 'mais') zoom(1.3); if (b === 'menos') zoom(1 / 1.3); if (b === 'fechar') { op.fechados = new Set(nivel1); pinta(); caber(); } if (b === 'abrir') { op.fechados.clear(); pinta(); caber(); } };
    $('input', t).onchange = e => { op.detalhes = e.target.checked; pinta(); caber(); }; t.pronta = () => { pinta(); caber(); if (z < .58) { z = .58; x = q.clientWidth / 2 - d.centro[0] * z; y = q.clientHeight / 2 - d.centro[1] * z; poe(); } }; return true;
  },
  podcast: (t, r) => roteiro(t, r, 'podcast'), video: (t, r) => roteiro(t, r, 'video'),
  async storyboard(t) {
    const cs = await dados('storyboard', 'cenas.json'), tipo = { grifo: 'Trecho grifado', figura: 'Figura do artigo', conceito: 'Ilustração animada' };
    t.className = 'agentes'; t.innerHTML = cs.map(c => `<div class="ag"><b>${c.codigo} · ${esc(c.titulo)}</b><span><em>${tipo[c.tipo]}${c.referencia ? ' ' + esc(c.referencia) : ''}, ${esc(c.parte)}.</em> ${esc(c.fala)}</span><span>${esc(c.roteiro_visual)}</span></div>`).join(''); return true;
  },
  async animacoes(t, r) {
    if (!r.arquivos.some(a => a.nome === 'animacoes.json')) return false; const as = await dados('animacoes', 'animacoes.json');
    const html = a => `<figure data-cod="${a.codigo}"><video controls preload="none" poster="${arq('animacoes', a.arquivo.replace('.mp4', '.jpg'))}" src="${arq('animacoes', a.arquivo)}"></video><figcaption><b>${a.codigo} · ${esc(a.titulo)}</b><p>${esc(a.parte)}. ${esc(a.fala)}</p><p><a href="${arq('animacoes', a.arquivo)}&baixar=1" download>Baixar MP4</a></p></figcaption></figure>`, atual = $('.cont .anims');
    if (atual && r.estado === 'rodando') { for (const a of as) if (!$(`[data-cod=${a.codigo}]`, atual)) { const n = document.createElement('div'); n.innerHTML = html(a); const f = n.firstChild; atual.insertBefore(f, [...atual.children].find(x => x.dataset.cod > a.codigo) || null); } return 'mantida'; }
    t.className = 'figs anims'; t.innerHTML = as.map(html).join(''); return true;
  },
  async slides(t, r) {
    if (!r.arquivos.some(a => a.nome === 'elementos.json')) return false; const [ap, el] = await Promise.all([dados('slides', 'apresentacao.json'), dados('slides', 'elementos.json')]);
    const url = n => n.startsWith('../figuras/') ? arq('figuras', n.slice(11)) : arq('slides', n); let i = Math.min(TELAS.pos?.[pid] || 0, 29); t.className = 'deck';
    t.innerHTML = `<div class="minis">${el.slides.map((_, k) => `<button data-n="${k}" aria-label="Slide ${k + 1}"></button>`).join('')}</div><div><div class="barra"><button data-s="-1">Anterior</button><span></span><button data-s="1">Próximo</button><button data-s="tela">Apresentar</button></div><div class="grande"></div><div class="sob"></div></div>`;
    t.querySelectorAll('.minis button').forEach((b, k) => { b.append(slideHTML(el.slides[k], url)); b.append(k + 1); });
    const mostra = k => {
      i = Math.max(0, Math.min(el.slides.length - 1, k)); (TELAS.pos ||= {})[pid] = i; const s = ap.slides[i];
      $('.grande', t).replaceChildren(slideHTML(el.slides[i], url)); $('.barra span', t).textContent = `${i + 1} de ${el.slides.length}`;
      t.querySelectorAll('.minis button').forEach((b, k) => { b.setAttribute('aria-current', k === i); if (k === i) b.scrollIntoView({ block: 'nearest' }); });
      $('.sob', t).innerHTML = `<div><h3>O que dizer</h3><p>${esc(s.notas)}</p></div>` + (s.imagem ? `<div><h3>Imagem ultrarrealista deste slide</h3>${s.erro_imagem ? `<p>${esc(s.erro_imagem)}</p>` : ''}<textarea aria-label="Descrição da imagem">${esc(s.imagem)}</textarea><div class="barra"><button data-i="gerar">Gerar imagem</button><button data-i="enviar">Enviar a minha</button><button data-i="copiar">Copiar descrição</button></div></div>` : '');
      const viva = P.etapas.slides.estado === 'rodando'; t.querySelectorAll('[data-i=gerar],[data-i=enviar]').forEach(b => b.disabled = viva);
    };
    const troca = async (fd, b) => { b.disabled = true; avisa('Trocando a imagem. Pode levar um minuto…'); try { await api(`/api/projetos/${pid}/slides/${ap.slides[i].id}/imagem`, { method: 'POST', body: fd }); avisa('Imagem trocada. O PowerPoint e o PDF já foram refeitos.'); await atualiza(); } finally { b.disabled = false; } };
    t.onclick = tenta(async e => {
      const b = e.target.closest('button'); if (!b) return; const d = b.dataset;
      if (d.n) mostra(+d.n); if (d.s === 'tela') apresenta(el.slides, url, i, mostra); else if (d.s) mostra(i + +d.s);
      if (d.i === 'copiar') { await navigator.clipboard.writeText($('.sob textarea', t).value); avisa('Descrição copiada.'); }
      if (d.i === 'gerar') { const f = new FormData(); f.append('descricao', $('.sob textarea', t).value); await troca(f, b); }
      if (d.i === 'enviar') { const n = document.createElement('input'); n.type = 'file'; n.accept = 'image/*'; n.onchange = tenta(async () => { const f = new FormData(); f.append('arquivo', n.files[0]); await troca(f, b); }); n.click(); }
    });
    t.pronta = () => mostra(i); return true;
  }
};
async function roteiro(t, r, tipo) {
  if (!r.arquivos.some(a => a.nome === `roteiro-${tipo}.md`)) return false; const md = await (await fetch(arq(tipo, `roteiro-${tipo}.md`))).text(), ls = md.split('\n').map(l => l.trim()).filter(Boolean);
  const n = ls.filter(l => !/^[#[]/.test(l)).join(' ').split(/\s+/).length; t.className = 'folha';
  t.innerHTML = `<p class="medida">${n.toLocaleString('pt-BR')} palavras, cerca de ${Math.round(n / 145)} minutos de fala</p>` + ls.map(l => l.startsWith('## ') ? `<h2>${esc(l.slice(3))}</h2>` : l.startsWith('[') ? `<p class="m">${esc(l.slice(1, -1))}</p>` : l.startsWith('#') ? '' : `<p>${esc(l.replaceAll('**', ''))}</p>`).join(''); return true;
}
function apresenta(ss, url, i, volta) {
  const d = document.createElement('div'); d.className = 'tela'; const p = k => { i = Math.max(0, Math.min(ss.length - 1, k)); d.replaceChildren(slideHTML(ss[i], url)); }; p(i); document.body.append(d); d.requestFullscreen?.().catch(() => { });
  const sai = () => { removeEventListener('keydown', tecla); document.removeEventListener('fullscreenchange', fs); d.remove(); if (document.fullscreenElement) document.exitFullscreen(); volta(i); };
  const tecla = e => { if (['ArrowRight', ' ', 'PageDown'].includes(e.key)) { e.preventDefault(); p(i + 1); } if (['ArrowLeft', 'PageUp'].includes(e.key)) p(i - 1); if (e.key === 'Escape') sai(); }, fs = () => { if (!document.fullscreenElement) sai(); };
  addEventListener('keydown', tecla); document.addEventListener('fullscreenchange', fs); d.onclick = () => p(i + 1);
}

/* ---------- ações ---------- */
function acende(g, rola) { document.querySelectorAll('.on').forEach(x => x.classList.remove('on')); document.querySelectorAll(`[data-g="${g}"]`).forEach(x => x.classList.add('on')); (rola === 'nota' ? $(`.nota[data-g="${g}"]`) : $(`.gr[data-g="${g}"]`))?.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
const ACOES = {
  ajustes, conectar, escolher: () => $('#arquivo').click(), inicio: () => location.hash = '',
  apagar: async b => { if (confirm('Apagar este artigo e tudo o que foi feito a partir dele?')) { await api('/api/projetos/' + b.dataset.id, { method: 'DELETE' }); await entrada(); } },
  etapa: async b => { etapa = b.dataset.e; trilho(); await palco(); },
  pausar: async () => { await manda(`/api/projetos/${pid}/pausar`); avisa('Pausando os agentes…'); await atualiza(); },
  continuar: async () => { await manda(`/api/projetos/${pid}/continuar`); await atualiza(); },
  tudo: () => location.href = `/api/projetos/${pid}/pacote`,
  menu: b => { const m = b.nextElementSibling; m.hidden = !m.hidden; b.setAttribute('aria-expanded', !m.hidden); },
  refazer: async () => { const e = etapa, feita = P.etapas[e].estado === 'feita', d = $('#ajustes'); if (!feita) { await manda(`/api/projetos/${pid}/etapas/${e}/refazer`); return atualiza(); }
    d.innerHTML = `<form method="dialog"><h2>Refazer esta parte</h2><p>A versão atual será substituída. Exporte antes, se quiser guardar.</p><label>O que mudar (opcional)<textarea rows="4" placeholder="Ex.: explique melhor o método e cite menos números"></textarea></label><div class="fim"><button value="nao">Cancelar</button><button class="forte" value="sim">Refazer</button></div></form>`;
    d.onclose = tenta(async () => { d.onclose = null; if (d.returnValue === 'sim') { await manda(`/api/projetos/${pid}/etapas/${e}/refazer`, { instrucao: $('textarea', d).value }); await atualiza(); } }); d.returnValue = ''; d.showModal(); },
  grifo: b => acende(b.dataset.g, 'nota'), nota: b => acende(b.dataset.g),
  filtro: b => { const v = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', v); document.querySelectorAll(`.gr[data-c=${b.dataset.c}],.nota[data-c=${b.dataset.c}]`).forEach(x => x.hidden = !v); },
  vai: async b => { const g = b.dataset.g; etapa = 'grifos'; trilho(); await palco(); acende(g); }
};
document.addEventListener('click', e => { const b = e.target.closest('[data-a]'); if (!b?.dataset.a || b.dataset.a !== 'menu') document.querySelectorAll('.baixar>div').forEach(m => m.hidden = true); if (b && ACOES[b.dataset.a]) tenta(async () => ACOES[b.dataset.a](b))(); });

async function ajustes() {
  const c = await api('/api/config'), d = $('#ajustes'), sel = (n, ops) => `<select name="${n}">${ops.map(([v, t]) => `<option value="${v}" ${c[n] === v ? 'selected' : ''}>${t}</option>`).join('')}</select>`, chave = (n, r) => `<label>${r}<input type="password" name="${n}" autocomplete="off" placeholder="${c['tem_' + n] ? 'guardada nesta máquina' : 'cole a chave aqui'}"></label>`;
  d.innerHTML = `<form><h2>Ajustes</h2>
  <div class="conta"><span>${c.conectado ? (c.motor_em_uso === 'api' ? 'Claude conectado por chave de API.' : 'Conta Claude conectada. Não falta nada.') : 'A conta Claude ainda não está conectada.'}</span>${c.conectado ? '' : '<button type="button" class="forte" data-a="conectar">Entrar com a minha conta Claude</button>'}</div>
  <label>Palavras em cada roteiro<input type="number" name="palavras_roteiro" min="400" max="6000" step="50" value="${c.palavras_roteiro}"></label>
  <details><summary>Opcional: fotos geradas por IA nos slides</summary><small>O Claude não gera fotografias. Sem isto, o slide sai com um fundo de cor e você pode enviar a sua imagem.</small>
  <label>Gerador${sel('imagens', [['nenhum', 'Nenhum (eu envio as imagens)'], ['gemini', 'Google Gemini'], ['openai', 'OpenAI']])}</label>
  ${chave('chave_gemini', 'Chave do Gemini')}${chave('chave_openai', 'Chave da OpenAI')}<label>Slides com imagem de IA<input type="number" name="imagens_ia" min="4" max="24" value="${c.imagens_ia}"></label></details>
  <details><summary>Avançado: não precisa mexer</summary><div class="dois"><label>Modelo do Claude${sel('modelo', [['claude-opus-5-6', 'Opus 5.6 (recomendado)'], ['claude-sonnet-5-6', 'Sonnet 5.6 (mais barato)'], ['claude-fable-5-2', 'Fable 5.2 (mais capaz, mais caro)'], ...(['claude-opus-5-6', 'claude-sonnet-5-6', 'claude-fable-5-2'].includes(c.modelo) ? [] : [[c.modelo, c.modelo]])])}</label><label>Agentes ao mesmo tempo<input type="number" name="paralelo" min="1" max="12" value="${c.paralelo}"></label>
  <label>Conexão com o Claude${sel('motor', [['auto', 'Automática'], ['assinatura', 'Minha conta Claude'], ['api', 'Chave de API (paga por uso)']])}</label>${chave('chave_anthropic', 'Chave da API da Anthropic')}
  <label>Modelo do Gemini<input type="text" name="modelo_gemini" value="${esc(c.modelo_gemini)}"></label><label>Modelo da OpenAI<input type="text" name="modelo_openai" value="${esc(c.modelo_openai)}"></label></div><small>As chaves ficam só nesta máquina.</small></details>
  <ul class="res"></ul><div class="fim"><button type="button" data-t>Salvar e testar</button><button type="button" data-f>Fechar</button><button class="forte">Salvar</button></div></form>`;
  for (const g of ['gemini', 'openai']) $(`[name=chave_${g}]`, d).oninput = e => { if (e.target.value) $('[name=imagens]', d).value = g; };
  const f = $('form', d), salva = () => manda('/api/config', Object.fromEntries(new FormData(f)));
  f.onsubmit = tenta(async e => { e.preventDefault(); await salva(); d.close(); avisa('Ajustes salvos.'); if (!pid) await entrada(); });
  $('[data-f]', d).onclick = () => d.close();
  $('[data-t]', d).onclick = tenta(async e => { const b = e.target; b.disabled = true; b.textContent = 'Testando…'; try { await salva(); const r = await manda('/api/testar'); $('.res', d).innerHTML = Object.values(r).map(x => `<li class="${x.ok ? '' : 'nao'}">${esc(x.texto)}</li>`).join(''); $('.fim', d).scrollIntoView(); } finally { b.disabled = false; b.textContent = 'Salvar e testar'; } });
  d.showModal();
}
const rota = tenta(async () => { $('#ajustes').open && $('#ajustes').close(); const h = location.hash.slice(1); h ? await abre(h) : await entrada(); });
addEventListener('hashchange', rota); rota();
