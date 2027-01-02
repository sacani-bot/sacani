/* Interface do Estúdio de Cortes. Sem dependências. */
'use strict';

const $ = (s) => document.querySelector(s);
const $$ = (s) => Array.from(document.querySelectorAll(s));

const estado = { config: null, modo: 'transcricao', jobId: null, job: null,
                 timer: null, timerPacote: null, aba: 'arquivo' };

async function api(caminho, opcoes = {}) {
  const r = await fetch(caminho, { headers: { 'Content-Type': 'application/json' }, ...opcoes });
  const bruto = await r.text();
  let dados = null;
  try { dados = bruto ? JSON.parse(bruto) : null; } catch { dados = { detail: bruto }; }
  if (!r.ok) {
    const d = dados && dados.detail;
    throw new Error(Array.isArray(d) ? d.map((x) => x.msg || x).join('; ')
                                     : (d || `Erro ${r.status}`));
  }
  return dados;
}

const tamanhoLegivel = (b) => {
  if (!b) return '—';
  const un = ['B', 'KB', 'MB', 'GB']; let i = 0, n = b;
  while (n >= 1024 && i < un.length - 1) { n /= 1024; i += 1; }
  return `${n.toFixed(n >= 10 || i === 0 ? 0 : 1)} ${un[i]}`;
};

const relogio = (s) => {
  const t = Math.max(0, Math.round(s || 0));
  const ss = String(t % 60).padStart(2, '0');
  const m = Math.floor(t / 60) % 60, h = Math.floor(t / 3600);
  return h ? `${h}:${String(m).padStart(2, '0')}:${ss}` : `${String(m).padStart(2, '0')}:${ss}`;
};

const escapar = (t) => { const d = document.createElement('div');
  d.textContent = t == null ? '' : String(t); return d.innerHTML; };

let torradaAtual = null;
function avisar(mensagem, tipo = '') {
  if (torradaAtual) torradaAtual.remove();
  const el = document.createElement('div');
  el.className = `torrada ${tipo}`;
  el.setAttribute('role', 'status');
  el.textContent = mensagem;
  document.body.appendChild(el);
  torradaAtual = el;
  setTimeout(() => { if (el === torradaAtual) { el.remove(); torradaAtual = null; } }, 4200);
}

function mostrarTela(nome) {
  $('#tela-entrada').classList.toggle('oculto', nome !== 'entrada');
  $('#tela-progresso').classList.toggle('oculto', nome !== 'progresso');
  $('#tela-resultado').classList.toggle('oculto', nome !== 'resultado');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

const urlBaixar = (id, c) => `/api/jobs/${id}/baixar?arquivo=${encodeURIComponent(c)}`;
const urlPreview = (id, c) => `/api/jobs/${id}/preview?arquivo=${encodeURIComponent(c)}`;

/** No Chrome e no Edge abre o seletor de pastas do sistema; nos demais cai no
 *  download comum, que respeita a opção "sempre perguntar onde salvar". */
async function salvarArquivo(id, caminho, nome) {
  const url = urlBaixar(id, caminho);
  if (window.showSaveFilePicker) {
    try {
      const handle = await window.showSaveFilePicker({ suggestedName: nome });
      const resposta = await fetch(url);
      if (!resposta.ok) throw new Error(`Erro ${resposta.status}`);
      await resposta.body.pipeTo(await handle.createWritable());
      avisar(`Salvo: ${handle.name}`, 'ok');
      return;
    } catch (erro) {
      if (erro && erro.name === 'AbortError') return;   // usuário desistiu
    }
  }
  const a = document.createElement('a');
  a.href = url; a.download = nome;
  document.body.appendChild(a); a.click(); a.remove();
}

/* ------------------------------------------------------------- entrada -- */

async function carregarConfig() {
  try { estado.config = await api('/api/config'); }
  catch { estado.config = { tem_ffmpeg: false, tem_whisper: false, tem_ia: false,
                            modelos_whisper: [], versao: '?' }; }
  const c = estado.config;

  $('#capacidades').innerHTML =
    `<span class="pilula" title="versão deste aplicativo">versão ${escapar(c.versao || '?')}</span>`
    + [['ffmpeg', c.tem_ffmpeg], ['transcrição', c.tem_whisper], ['IA', c.tem_ia]]
      .map(([n, ativo]) => `<span class="pilula ${ativo ? 'on' : 'off'}" title="${
        ativo ? 'disponível' : 'ainda sendo preparado'}">${ativo ? '●' : '○'} ${n}</span>`)
      .join('');

  $('#modelo_whisper').innerHTML = (c.modelos_whisper || []).map((m) =>
    `<option value="${m}" ${m === c.modelo_whisper ? 'selected' : ''}>${m}${
      m === c.modelo_whisper ? ' (padrão)' : ''}</option>`).join('');

  if (c.dur_min) $('#dur_min').value = c.dur_min;
  if (c.dur_max) $('#dur_max').value = c.dur_max;
  if (c.qtd_cortes) $('#qtd_cortes').value = c.qtd_cortes;

  if (!c.tem_whisper) {
    $('#transcrever').checked = false; $('#transcrever').disabled = true;
    $('#check-transcrever-wrap').classList.add('desabilitado');
  }
  if (!c.tem_ffmpeg) {
    $('#gerar_cortes').checked = false; $('#gerar_cortes').disabled = true;
    $('#check-cortes-wrap').classList.add('desabilitado');
  }
  if (!c.tem_ia) {
    $('#usar_ia').disabled = true;
    $('#check-ia-wrap').classList.add('desabilitado');
  }
  if (!c.tem_whisper || !c.tem_ffmpeg) vigiarPreparo();
  selecionarModo(estado.modo);
}

/** O aplicativo abre antes de terminar de baixar o motor de transcrição e o
 *  programa de vídeo; a interface se destrava sozinha quando cada um chega. */
function vigiarPreparo() {
  const pendentes = [
    { cap: 'tem_whisper', campo: '#transcrever', caixa: '#check-transcrever-wrap',
      rotulo: 'Transcrever o áudio', pilula: 'transcrição',
      aviso: 'A transcrição ficou pronta.' },
    { cap: 'tem_ffmpeg', campo: '#gerar_cortes', caixa: '#check-cortes-wrap',
      rotulo: 'Gerar os cortes automáticos', pilula: 'ffmpeg',
      aviso: 'Os cortes já podem ser gerados.' },
  ].filter((i) => !estado.config?.[i.cap]);

  for (const item of pendentes) {
    const caixa = $(item.caixa);
    caixa.dataset.preparando = '1';
    caixa.querySelector('span:last-child').textContent = `${item.rotulo} (preparando…)`;
  }

  const relogioId = setInterval(async () => {
    let c; try { c = await api('/api/config'); } catch { return; }
    estado.config = c;
    for (let i = pendentes.length - 1; i >= 0; i -= 1) {
      const item = pendentes[i];
      if (!c[item.cap]) continue;
      const caixa = $(item.caixa);
      delete caixa.dataset.preparando;
      caixa.classList.remove('desabilitado');
      caixa.querySelector('span:last-child').textContent = item.rotulo;
      $(item.campo).disabled = false; $(item.campo).checked = true;
      $(`#capacidades`).innerHTML = $('#capacidades').innerHTML.replace(
        `<span class="pilula off" title="ainda sendo preparado">○ ${item.pilula}</span>`,
        `<span class="pilula on" title="disponível">● ${item.pilula}</span>`);
      avisar(item.aviso, 'ok');
      pendentes.splice(i, 1);
    }
    if (!pendentes.length) clearInterval(relogioId);
  }, 12000);
}

function selecionarModo(modo) {
  estado.modo = modo;
  $$('#modos .modo').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.modo === modo)));
  // No modo "só transcrição" não existe arquivo de vídeo: nada a cortar.
  const soTexto = modo === 'transcricao';
  $('#check-transcrever-wrap').classList.toggle('oculto', soTexto);
  $('#check-cortes-wrap').classList.toggle('oculto', soTexto);
  $('#campo-qualidade').classList.toggle('oculto', soTexto);
  if (soTexto) $('#gerar_cortes').checked = false;
}

async function verificarUrl() {
  const url = $('#url').value.trim();
  $('#erro-url').classList.add('oculto'); $('#preview').classList.add('oculto');
  if (!url) return;
  const botao = $('#btn-verificar');
  botao.disabled = true; botao.textContent = 'Verificando…';
  try {
    const info = await api(`/api/info?url=${encodeURIComponent(url)}`);
    $('#preview').innerHTML = `
      ${info.thumb ? `<img src="${escapar(info.thumb)}" alt="">` : ''}
      <div><div class="titulo">${escapar(info.titulo)}</div>
        <div class="meta">${escapar(info.canal)} · ${relogio(info.duracao)}
          ${info.tem_legendas ? ' · tem legendas' : ' · sem legendas no YouTube'}
          ${info.resolucoes?.length ? ` · até ${info.resolucoes[0]}p` : ''}</div></div>`;
    $('#preview').classList.remove('oculto');
  } catch (erro) {
    if (/pedindo login|Opções avançadas/i.test(erro.message)) mostrarAlertaLogin(erro.message);
    else {
      $('#erro-url').textContent = erro.message;
      $('#erro-url').classList.remove('oculto');
    }
  } finally { botao.disabled = false; botao.textContent = 'Verificar'; }
}

async function comecar() {
  const url = $('#url').value.trim();
  if (!url) { avisar('Cole o link do vídeo primeiro.', 'ruim'); $('#url').focus(); return; }
  const durMin = Number($('#dur_min').value) || 30;
  const durMax = Number($('#dur_max').value) || 60;
  if (durMin > durMax) { avisar('A duração mínima não pode ser maior que a máxima.', 'ruim'); return; }

  const corpo = {
    url, modo: estado.modo,
    transcrever: estado.modo === 'transcricao' ? true : $('#transcrever').checked,
    gerar_cortes: estado.modo !== 'transcricao'
      && $('#gerar_cortes').checked && !$('#gerar_cortes').disabled,
    usar_ia: $('#usar_ia').checked && !$('#usar_ia').disabled,
    idioma: $('#idioma').value, modelo_whisper: $('#modelo_whisper').value || '',
    altura_max: $('#altura_max').value ? Number($('#altura_max').value) : null,
    qtd_cortes: Number($('#qtd_cortes').value) || 8, dur_min: durMin, dur_max: durMax,
  };

  const botao = $('#btn-comecar');
  botao.disabled = true; botao.textContent = 'Enviando…';
  try { acompanhar((await api('/api/jobs', { method: 'POST', body: JSON.stringify(corpo) })).id); }
  catch (erro) { avisar(erro.message, 'ruim'); }
  finally { botao.disabled = false; botao.textContent = 'Processar vídeo'; }
}

/* ----------------------------------------------------------- progresso -- */

function acompanhar(id) {
  estado.jobId = id;
  mostrarTela('progresso');
  $('#prog-registro').innerHTML = '';
  clearInterval(estado.timer);
  atualizarProgresso();
  estado.timer = setInterval(atualizarProgresso, 1000);
}

async function atualizarProgresso() {
  if (!estado.jobId) return;
  let job; try { job = await api(`/api/jobs/${estado.jobId}`); } catch { return; }
  estado.job = job;

  $('#prog-etapa').textContent = job.etapa || job.status;
  $('#prog-pct').textContent = `${Math.round(job.progresso)}%`;
  $('#prog-barra').querySelector('i').style.width = `${job.progresso}%`;
  $('#prog-detalhe').textContent = job.detalhe || '';

  const reg = $('#prog-registro');
  reg.innerHTML = (job.registro || []).filter((l) => l.nivel !== 'debug')
    .map((l) => `<div class="${escapar(l.nivel)}">${escapar(l.mensagem)}</div>`).join('');
  reg.scrollTop = reg.scrollHeight;

  if (job.finalizado) {
    clearInterval(estado.timer); estado.timer = null;
    carregarHistorico();
    if (job.status === 'erro') {
      mostrarTela('entrada');
      if (job.precisa_login) mostrarAlertaLogin(job.erro);
      else avisar(`Falhou: ${job.erro}`, 'ruim');
    }
    else if (job.status === 'cancelado') { mostrarTela('entrada'); avisar('Cancelado.'); }
    else mostrarResultado(job);
  }
}

/* ----------------------------------------------------------- resultado -- */

function mostrarResultado(job) {
  estado.job = job;
  mostrarTela('resultado');
  $('#res-avisos').innerHTML = (job.avisos || [])
    .map((a) => `<div class="aviso-caixa">${escapar(a)}</div>`).join('');
  $('#res-cabecalho').innerHTML = `
    <div style="margin-bottom:18px">
      <div style="font-size:17px;font-weight:650;line-height:1.35">${escapar(job.titulo)}</div>
      <div style="color:var(--texto-fraco);font-size:13px;margin-top:3px">
        ${escapar(job.canal)} · ${relogio(job.duracao)} ·
        ${{ transcricao: 'só a transcrição', audio: 'só áudio',
            video: 'só vídeo' }[job.modo] || 'vídeo + áudio'}</div></div>`;

  $('#cont-transcricao').textContent = job.transcricao?.segmentos?.length || 0;
  $('#cont-momentos').textContent = (job.momentos || []).length;
  $('#cont-cortes').textContent = (job.cortes || []).length;
  $('#cont-pacote').textContent = (job.arquivos?.pacote || []).length;

  renderArquivo(job); renderTranscricao(job); renderMomentos(job);
  renderCortes(job); renderPacote(job);
  trocarAba(estado.aba);
}

function trocarAba(nome) {
  estado.aba = nome;
  $$('.aba').forEach((b) => b.setAttribute('aria-selected', String(b.dataset.aba === nome)));
  for (const alvo of ['arquivo', 'transcricao', 'momentos', 'cortes', 'pacote']) {
    $(`#painel-${alvo}`).classList.toggle('oculto', alvo !== nome);
  }
}

function renderArquivo(job) {
  const arq = job.arquivos?.principal;
  const painel = $('#painel-arquivo');
  if (!arq) {
    painel.innerHTML = job.modo === 'transcricao'
      ? `<div class="vazio">Neste modo nenhum vídeo é baixado — só a transcrição.<br>
           Veja as abas <strong>Transcrição</strong> e <strong>Momentos</strong>.</div>`
      : '<div class="vazio">Nenhum arquivo foi produzido.</div>';
    return;
  }
  const ehVideo = job.tem_video;
  painel.innerHTML = `
    <div style="margin-bottom:16px">${ehVideo
      ? `<video id="player" controls preload="metadata" src="${urlPreview(job.id, arq.caminho)}"></video>`
      : `<audio id="player" controls preload="metadata" src="${urlPreview(job.id, arq.caminho)}"></audio>`}</div>
    <div class="arquivo">
      <span style="font-size:22px">${ehVideo ? '🎞️' : '🎵'}</span>
      <div class="info"><div class="nome">${escapar(arq.nome)}</div>
        <div class="meta">${tamanhoLegivel(arq.tamanho)}</div></div>
      <div class="acoes"><button class="principal pequeno" data-salvar="${escapar(arq.caminho)}"
        data-nome="${escapar(arq.nome)}">Salvar como…</button></div>
    </div>
    <div class="chave-caixa" style="margin-top:20px">
      <strong style="font-size:14.5px">Salvar tudo numa pasta do computador</strong>
      <div class="linha-url" style="margin-top:10px">
        <input type="text" id="pasta-destino" placeholder="/home/voce/Downloads" spellcheck="false">
        <button id="btn-salvar-pasta" class="pequeno">Copiar para lá</button>
      </div>
      <div class="rodape-nota">O servidor roda na sua própria máquina, então ele copia
        o vídeo, a transcrição, os cortes e o pacote direto para a pasta indicada.</div>
    </div>`;

  api('/api/pasta/verificar', { method: 'POST', body: JSON.stringify({ pasta: '~' }) })
    .then((r) => { if (r.sugestao_downloads) $('#pasta-destino').placeholder = r.sugestao_downloads; })
    .catch(() => {});

  $('#btn-salvar-pasta').addEventListener('click', async () => {
    const campo = $('#pasta-destino');
    const botao = $('#btn-salvar-pasta');
    botao.disabled = true; botao.textContent = 'Copiando…';
    try {
      const r = await api(`/api/jobs/${job.id}/salvar-em`, { method: 'POST',
        body: JSON.stringify({ pasta: campo.value.trim() || campo.placeholder }) });
      avisar(`${r.total} arquivo(s) copiados para ${r.pasta}`, 'ok');
    } catch (erro) { avisar(erro.message, 'ruim'); }
    finally { botao.disabled = false; botao.textContent = 'Copiar para lá'; }
  });
}

function renderTranscricao(job) {
  const painel = $('#painel-transcricao');
  const segmentos = job.transcricao?.segmentos || [];
  if (!segmentos.length) {
    painel.innerHTML = '<div class="vazio">Nenhuma fala foi transcrita.</div>';
    return;
  }
  painel.innerHTML = `
    <div class="barra-acoes">
      ${(job.arquivos?.transcricao || []).map((a) =>
        `<button class="pequeno" data-salvar="${escapar(a.caminho)}" data-nome="${escapar(a.nome)}"
          >${escapar(a.nome.split('.').pop().toUpperCase())}</button>`).join('')}
      <button class="pequeno" id="btn-copiar-transcricao">Copiar texto</button>
    </div>
    <div class="rodape-nota" style="margin:0 0 12px">
      Origem: <strong>${escapar(job.transcricao.modelo || '')}</strong> ·
      idioma <strong>${escapar(job.transcricao.idioma || '?')}</strong> ·
      ${segmentos.length} falas</div>
    <div class="transcricao">${segmentos.map((s) => `
      <div class="fala-linha"><button class="marca" data-tempo="${s.inicio}">${relogio(s.inicio)}</button>
        <span>${escapar(s.texto)}</span></div>`).join('')}</div>`;

  $('#btn-copiar-transcricao').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(segmentos.map((s) => s.texto).join(' '));
          avisar('Transcrição copiada.', 'ok'); }
    catch { avisar('O navegador bloqueou a cópia. Use o botão TXT.', 'ruim'); }
  });
}

function renderMomentos(job) {
  const painel = $('#painel-momentos');
  const momentos = job.momentos || [];
  if (!momentos.length) { painel.innerHTML = '<div class="vazio">Nenhum momento identificado.</div>'; return; }
  const maior = Math.max(...momentos.map((m) => m.pontuacao || 0), 0.0001);
  painel.innerHTML = `
    <div class="rodape-nota" style="margin:0 0 12px">
      ${momentos.length} momento(s) ${momentos.some((m) => m.origem === 'ia')
        ? 'escolhidos pela IA' : 'da análise local da transcrição'}.
      Clique no tempo para pular no player.</div>
    ${(job.palavras_chave || []).length ? `<div class="chaves">${
      job.palavras_chave.map((p) => `<span class="chave">${escapar(p)}</span>`).join('')}</div>` : ''}
    ${momentos.map((m) => `
      <div class="momento">
        <div class="cabecalho"><span class="ordem">#${m.ordem}</span>
          <span class="titulo">${escapar(m.titulo)}</span>
          <button class="marca" data-tempo="${m.inicio}">${relogio(m.inicio)} → ${relogio(m.fim)}
            (${Math.round(m.duracao)}s)</button></div>
        <div class="forca"><i style="width:${Math.min(100, (m.pontuacao / maior) * 100)}%"></i></div>
        ${m.texto ? `<div class="fala">${escapar(m.texto.slice(0, 400))}${
          m.texto.length > 400 ? '…' : ''}</div>` : ''}
        ${(m.motivos || []).length ? `<div class="motivos">${
          m.motivos.map((r) => `<span class="tag">${escapar(r)}</span>`).join('')}</div>` : ''}
      </div>`).join('')}`;
}

function renderCortes(job) {
  const painel = $('#painel-cortes');
  const cortes = job.cortes || [];
  if (!cortes.length) {
    painel.innerHTML = `<div class="vazio">${job.modo === 'transcricao'
      ? 'Neste modo os cortes saem como lista de tempos, na aba Momentos.'
      : 'Nenhum corte foi gerado.'}</div>`;
    return;
  }
  painel.innerHTML = `
    <div class="barra-acoes"><button class="pequeno" id="btn-zip-cortes"
      >Baixar os ${cortes.length} cortes (.zip)</button></div>
    <div class="cortes">${cortes.map((c) => {
      const caminho = `cortes/${c.arquivo}`;
      return `<div class="corte">
        ${c.tem_video ? `<video controls preload="none" src="${urlPreview(job.id, caminho)}"></video>`
          : `<audio controls preload="none" src="${urlPreview(job.id, caminho)}"
               style="margin:12px;width:calc(100% - 24px)"></audio>`}
        <div class="corpo"><div class="titulo">#${c.ordem} · ${escapar(c.titulo)}</div>
          <div class="meta">${relogio(c.inicio)} → ${relogio(c.fim)} ·
            ${Math.round(c.duracao)}s · ${tamanhoLegivel(c.tamanho)}</div>
          <button class="pequeno" style="width:100%" data-salvar="${escapar(caminho)}"
            data-nome="${escapar(c.arquivo)}">Salvar como…</button></div></div>`;
    }).join('')}</div>`;
  $('#btn-zip-cortes').addEventListener('click', () => {
    window.location.href = `/api/jobs/${job.id}/zip?apenas=cortes`;
  });
}

/* -------------------------------------------------------------- pacote -- */

const PECAS = { artigo: 'Artigo de portal', 'roteiro-youtube': 'Roteiro de YouTube',
  'roteiro-podcast': 'Roteiro de podcast', divulgacao: 'Título, resumo, tags e redes',
  relatorio: 'Relatório de produção' };

async function renderPacote(job) {
  const painel = $('#painel-pacote');
  if (!job.transcricao?.segmentos?.length) {
    painel.innerHTML = '<div class="vazio">O pacote parte da transcrição, e este vídeo ainda não tem uma.</div>';
    return;
  }
  let chave = { configurada: false, final: '' };
  try { chave = await api('/api/chave'); } catch { }

  const gerando = job.pacote_status === 'gerando';
  const pronto = job.pacote_status === 'pronto' && job.pacote;
  const arquivos = job.arquivos?.pacote || [];

  painel.innerHTML = `
    ${pronto ? '' : `<div class="pacote-apresenta">
      <h3>Gerar o pacote completo de conteúdo</h3>
      <p>A partir da transcrição deste vídeo, a IA escreve e entrega em DOCX e PDF:</p>
      <ul class="pacote-lista">
        <li>Título otimizado, subtítulo e resumo</li>
        <li>Artigo de portal com no mínimo 4.000 palavras, em texto corrido</li>
        <li>Roteiro de YouTube para 15 a 20 minutos, com deixas visuais</li>
        <li>Roteiro de podcast de cerca de 10.000 palavras</li>
        <li>30 tags e o texto de divulgação para redes sociais</li>
        <li>Relatório com a contagem de palavras de cada peça</li>
      </ul>
      ${chave.configurada ? `<div class="chave-estado ok">
          Chave configurada (termina em ${escapar(chave.final)}) ·
          <button id="btn-trocar-chave" style="background:none;border:none;color:var(--destaque);
            cursor:pointer;font:inherit;padding:0">trocar</button></div>`
        : `<div class="chave-caixa">
          <strong style="font-size:14.5px">Antes de começar: a chave da API</strong>
          <div style="font-size:13.5px;color:var(--texto-fraco);margin-top:6px">
            A escrita usa o Claude. Pegue sua chave em
            <a href="https://console.anthropic.com/settings/keys" target="_blank"
               rel="noopener">console.anthropic.com</a> e cole aqui — ela fica
            guardada só neste computador.</div>
          <div class="linha-url" style="margin-top:10px">
            <input type="password" id="campo-chave" placeholder="sk-ant-..." autocomplete="off">
            <button class="pequeno" id="btn-salvar-chave">Salvar</button></div>
          <div class="chave-estado" id="estado-chave"></div></div>`}
      <div style="margin-top:16px">
        <button class="principal" id="btn-gerar-pacote" ${
          !chave.configurada || gerando ? 'disabled' : ''}>${
          gerando ? 'Gerando…' : 'Gerar pacote completo'}</button>
        ${gerando ? '<button class="pequeno perigo" id="btn-cancelar-pacote">Cancelar</button>' : ''}
      </div>
      <div class="aviso-custo">A escrita consome créditos da sua conta Anthropic e leva
        alguns minutos — são mais de 15 mil palavras por pacote.</div></div>`}

    ${gerando ? `<div class="painel" style="background:var(--painel-2)">
      <div class="status-linha"><span class="etapa">${escapar(job.pacote_detalhe || 'preparando')}</span>
        <span class="pct">${Math.round(job.pacote_progresso || 0)}%</span></div>
      <div class="barra"><i style="width:${job.pacote_progresso || 0}%"></i></div></div>` : ''}
    ${job.pacote_status === 'erro' ? `<div class="erro-caixa">${escapar(job.pacote_erro)}</div>` : ''}

    ${pronto ? `<div class="barra-acoes">
        <button class="pequeno" id="btn-zip-pacote">Baixar o pacote (.zip)</button>
        <button class="pequeno" id="btn-refazer-pacote">Gerar de novo</button></div>
      <div class="pacote-apresenta">
        <h3>${escapar(job.pacote.titulo)}</h3>
        <p style="margin-bottom:10px">${escapar(job.pacote.subtitulo || '')}</p>
        <div style="font-size:14.5px;line-height:1.6">${escapar(job.pacote.resumo || '')}</div>
        ${(job.pacote.tags || []).length ? `<div class="chaves" style="margin-top:14px">${
          job.pacote.tags.map((t) => `<span class="tag">${escapar(t)}</span>`).join('')}</div>` : ''}
        ${job.pacote.meta_social ? `<div style="margin-top:14px;padding-top:14px;
          border-top:1px solid var(--borda)"><div class="rodape-nota" style="margin:0 0 6px"
          >Para as redes:</div><div style="font-size:14.5px;white-space:pre-wrap"
          >${escapar(job.pacote.meta_social)}</div></div>` : ''}</div>
      ${(job.pacote.assuntos_distintos || []).length > 1 ? `<div class="aviso-caixa">
        O material tem mais de um assunto independente:
        ${job.pacote.assuntos_distintos.map(escapar).join(' · ')}.
        Vale gerar um pacote por assunto.</div>` : ''}
      ${arquivos.map((a) => {
        const peca = Object.keys(PECAS).find((k) => a.nome.includes(k));
        const palavras = peca && job.pacote.contagens?.[peca];
        return `<div class="pacote-peca">
          <span style="font-size:20px">${a.nome.endsWith('.pdf') ? '📕' : '📄'}</span>
          <div class="info"><div class="nome">${escapar(PECAS[peca] || a.nome)}</div>
            <div class="meta">${a.nome.split('.').pop().toUpperCase()} ·
              ${tamanhoLegivel(a.tamanho)}${palavras ? ` · ${palavras.toLocaleString('pt-BR')} palavras` : ''}
            </div></div>
          <div class="acoes"><button class="pequeno" data-salvar="${escapar(a.caminho)}"
            data-nome="${escapar(a.nome)}">Salvar</button></div></div>`;
      }).join('')}` : ''}`;

  ligarPacote(job);
}

function ligarPacote(job) {
  const salvar = $('#btn-salvar-chave');
  if (salvar) salvar.addEventListener('click', async () => {
    const valor = $('#campo-chave').value.trim();
    if (!valor) { $('#estado-chave').textContent = 'Cole a chave no campo.'; return; }
    salvar.disabled = true;
    try { await api('/api/chave', { method: 'POST', body: JSON.stringify({ chave: valor }) });
          avisar('Chave guardada neste computador.', 'ok'); renderPacote(job); }
    catch (erro) { $('#estado-chave').textContent = erro.message; }
    finally { salvar.disabled = false; }
  });

  const trocar = $('#btn-trocar-chave');
  if (trocar) trocar.addEventListener('click', async () => {
    await api('/api/chave', { method: 'POST', body: JSON.stringify({ chave: '' }) });
    renderPacote(job);
  });

  const gerar = $('#btn-gerar-pacote') || $('#btn-refazer-pacote');
  if (gerar) gerar.addEventListener('click', async () => {
    gerar.disabled = true;
    try { await api(`/api/jobs/${job.id}/pacote`, { method: 'POST' }); acompanharPacote(job.id); }
    catch (erro) { avisar(erro.message, 'ruim'); gerar.disabled = false; }
  });

  const cancelar = $('#btn-cancelar-pacote');
  if (cancelar) cancelar.addEventListener('click', async () => {
    try { await api(`/api/jobs/${job.id}/pacote/cancelar`, { method: 'POST' }); }
    catch (erro) { avisar(erro.message, 'ruim'); }
  });

  const zip = $('#btn-zip-pacote');
  if (zip) zip.addEventListener('click', () => {
    window.location.href = `/api/jobs/${job.id}/zip?apenas=pacote`;
  });
}

function acompanharPacote(id) {
  clearInterval(estado.timerPacote);
  estado.timerPacote = setInterval(async () => {
    let job; try { job = await api(`/api/jobs/${id}`); } catch { return; }
    estado.job = job;
    renderPacote(job);
    if (job.pacote_status !== 'gerando') {
      clearInterval(estado.timerPacote); estado.timerPacote = null;
      $('#cont-pacote').textContent = (job.arquivos?.pacote || []).length;
      if (job.pacote_status === 'pronto') avisar('Pacote pronto.', 'ok');
    }
  }, 2500);
}

/* -------------------------------------------------------------- cookies -- */

async function carregarCookies() {
  let e = { configurado: false };
  try { e = await api('/api/cookies'); } catch { return; }
  $('#estado-cookies').textContent = e.configurado
    ? `✓ ${e.total} cookie(s) guardados em ${e.quando}`
    : 'Nenhum cookie guardado ainda.';
  $('#estado-cookies').classList.toggle('ok', !!e.configurado);
  $('#btn-apagar-cookies').classList.toggle('oculto', !e.configurado);
  if (estado.config) estado.config.tem_cookies = e.configurado;
}

function abrirCookies() {
  const avancado = $('.avancado');
  avancado.open = true;
  $('#secao-cookies').scrollIntoView({ behavior: 'smooth', block: 'center' });
  setTimeout(() => $('#campo-cookies').focus(), 420);
}

async function salvarCookies(conteudo) {
  const retorno = $('#retorno-cookies');
  retorno.classList.remove('ok');
  retorno.textContent = 'Conferindo…';
  try {
    const e = await api('/api/cookies', { method: 'POST',
      body: JSON.stringify({ conteudo }) });
    retorno.textContent = `✓ ${e.total} cookie(s) guardados. Pode tentar o vídeo de novo.`;
    retorno.classList.add('ok');
    $('#campo-cookies').value = '';
    $('#alerta-login').classList.add('oculto');
    await carregarCookies();
    avisar('Cookies guardados.', 'ok');
  } catch (erro) {
    retorno.textContent = erro.message;
  }
}

function mostrarAlertaLogin(mensagem) {
  $('#alerta-login-texto').textContent = mensagem;
  $('#alerta-login').classList.remove('oculto');
  $('#alerta-login').scrollIntoView({ behavior: 'smooth', block: 'center' });
}

/* ------------------------------------------------------------ histórico - */

async function carregarHistorico() {
  let jobs = []; try { jobs = await api('/api/jobs'); } catch { return; }
  const alvo = $('#historico');
  if (!jobs.length) { alvo.innerHTML = '<div class="vazio" style="padding:16px">Nada ainda.</div>'; return; }
  alvo.innerHTML = jobs.slice(0, 12).map((j) => {
    const classe = j.status === 'concluido' ? 'concluido'
      : (j.status === 'erro' || j.status === 'cancelado') ? 'erro' : 'rodando';
    return `<div class="historico-item"><span class="ponto ${classe}"></span>
      <span class="nome" title="${escapar(j.titulo || j.url)}">${escapar(j.titulo || j.url)}</span>
      <span style="color:var(--texto-fraco);font-size:12px;white-space:nowrap">${escapar(j.status)}${
        j.finalizado ? '' : ` ${Math.round(j.progresso)}%`}</span>
      <button class="pequeno" data-abrir="${j.id}">Abrir</button>
      <button class="pequeno perigo" data-apagar="${j.id}" title="Apagar">✕</button></div>`;
  }).join('');
}

/* --------------------------------------------------------------- eventos */

function ligarEventos() {
  $('#modos').addEventListener('click', (e) => {
    const b = e.target.closest('.modo'); if (b) selecionarModo(b.dataset.modo);
  });
  $('#btn-verificar').addEventListener('click', verificarUrl);
  $('#url').addEventListener('keydown', (e) => { if (e.key === 'Enter') comecar(); });
  $('#url').addEventListener('paste', () => setTimeout(verificarUrl, 60));
  $('#btn-comecar').addEventListener('click', comecar);

  $('#btn-ir-cookies').addEventListener('click', abrirCookies);
  $('#btn-salvar-cookies').addEventListener('click', () => {
    const v = $('#campo-cookies').value.trim();
    if (!v) { $('#retorno-cookies').textContent = 'Cole o conteúdo do arquivo primeiro.'; return; }
    salvarCookies(v);
  });
  $('#btn-arquivo-cookies').addEventListener('click', () => $('#arquivo-cookies').click());
  $('#arquivo-cookies').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    if (f) salvarCookies(await f.text());
    e.target.value = '';
  });
  $('#btn-apagar-cookies').addEventListener('click', async () => {
    await api('/api/cookies', { method: 'DELETE' });
    $('#retorno-cookies').textContent = 'Cookies apagados.';
    carregarCookies();
  });
  // colar o arquivo inteiro já salva, sem precisar clicar em nada
  $('#campo-cookies').addEventListener('paste', (e) => {
    const t = (e.clipboardData || window.clipboardData).getData('text');
    if (t && t.split('\n').length > 3) { e.preventDefault(); salvarCookies(t); }
  });

  $('#btn-cancelar').addEventListener('click', async () => {
    if (!estado.jobId) return;
    try { await api(`/api/jobs/${estado.jobId}/cancelar`, { method: 'POST' }); }
    catch (erro) { avisar(erro.message, 'ruim'); }
  });
  $('#btn-segundo-plano').addEventListener('click', () => {
    clearInterval(estado.timer); estado.timer = null;
    mostrarTela('entrada'); carregarHistorico();
    avisar('Continua processando. Ele aparece na lista abaixo.');
  });
  $('#btn-novo').addEventListener('click', () => { mostrarTela('entrada'); carregarHistorico(); });
  $('#btn-zip-tudo').addEventListener('click', () => {
    if (estado.job) window.location.href = `/api/jobs/${estado.job.id}/zip?apenas=tudo`;
  });
  $$('.aba').forEach((b) => b.addEventListener('click', () => trocarAba(b.dataset.aba)));

  document.addEventListener('click', async (e) => {
    const salvar = e.target.closest('[data-salvar]');
    if (salvar && estado.job) {
      await salvarArquivo(estado.job.id, salvar.dataset.salvar, salvar.dataset.nome); return;
    }
    const tempo = e.target.closest('[data-tempo]');
    if (tempo) {
      trocarAba('arquivo');
      const player = $('#player');
      if (player) { player.currentTime = Number(tempo.dataset.tempo) || 0;
                    player.play().catch(() => {});
                    player.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
      else avisar('Este modo não baixou vídeo — os tempos servem para cortar depois.');
      return;
    }
    const abrir = e.target.closest('[data-abrir]');
    if (abrir) {
      try {
        const job = await api(`/api/jobs/${abrir.dataset.abrir}`);
        if (!job.finalizado) acompanhar(job.id);
        else if (job.status === 'concluido') mostrarResultado(job);
        else avisar(job.erro || `Job ${job.status}.`, 'ruim');
      } catch (erro) { avisar(erro.message, 'ruim'); }
      return;
    }
    const apagar = e.target.closest('[data-apagar]');
    if (apagar && confirm('Apagar este vídeo e todos os arquivos gerados?')) {
      try { await api(`/api/jobs/${apagar.dataset.apagar}`, { method: 'DELETE' });
            carregarHistorico(); }
      catch (erro) { avisar(erro.message, 'ruim'); }
    }
  });
}

(async function iniciar() {
  ligarEventos();
  await carregarConfig();
  await carregarCookies();
  await carregarHistorico();
  setInterval(() => {
    if (!$('#tela-entrada').classList.contains('oculto')) carregarHistorico();
  }, 5000);
})();
