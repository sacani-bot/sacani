#!/usr/bin/env node
// textos_tarefa — monta, sem chamar agente nenhum, os textos de tarefa que o roteiro de produção
// (tools/rotina/producao.workflow.js) entregaria aos seis agentes de cada matéria.
//
// Uso:
//   node tools/qa/textos_tarefa.js                  confere o roteiro com três matérias de mentira
//                                                   (uma "artigo", uma "sem-artigo", uma "resumo"): sintaxe e os
//                                                   dezoito textos; depois, num bloco próprio, as mesmas três no modo da matéria
//                                                   avulsa (pasta "2026-01-01-teste", pauta "editor")
//   node tools/qa/textos_tarefa.js ARGS.json SAIDA  com os args reais (o mesmo objeto que a ferramenta Workflow
//                                                   recebe), grava SAIDA/<slug>/etapa1.txt … etapa6.txt
//
// Serve para conferir o roteiro depois de alterá-lo e para o plano B das skills edicao-diaria e
// materia-avulsa (produção sem a ferramenta Workflow: cada etapaN.txt vira a tarefa de um subagente,
// na ordem). O texto da etapa 6 ganha no fim o esquema JSON do retorno, que a ferramenta Workflow
// passaria à parte. Com pauta "editor" (matéria avulsa), cada texto também tem de citar a pasta
// /edicoes/<pasta>/ e não pode citar astrobiology_post.txt nem post.html.
// Só lê o roteiro; não altera nada no repositório. Código de saída: 0 se cada matéria teve seis textos
// sem "undefined"; 1 se o roteiro falhou ou um texto saiu defeituoso; 2 se os argumentos são inválidos.
'use strict';
const fs = require('fs');
const path = require('path');

const ROTEIRO = path.join(__dirname, '..', 'rotina', 'producao.workflow.js');
const ETAPA = { dossie: 1, redacao: 2, checagem: 3, revisao: 4, kit: 5, auditoria: 6, imagens: '1b', seo: '5b', postagem: '5c' };
const cli = process.argv.slice(2);
if (cli.length === 1 || cli.length > 2) {
  console.error('uso: node tools/qa/textos_tarefa.js [ARGS.json SAIDA]');
  process.exit(2);
}
const args = cli.length
  ? JSON.parse(fs.readFileSync(cli[0], 'utf8'))
  : { raiz: '/r', data: '2026-01-01', tmp: '/t', materias: [
      { slug: '01-teste', tipo: 'artigo', titulo: 'T' },
      { slug: '02-teste', tipo: 'sem-artigo', titulo: 'T' },
      { slug: '03-teste', tipo: 'resumo', titulo: 'T' }] };
const saida = cli[1];
// sem argumentos, a segunda rodada: as mesmas matérias de mentira, no modo da matéria avulsa
const argsEditor = cli.length ? null : { ...args, pasta: '2026-01-01-teste', pauta: 'editor' };

const pipeline = async (itens, ...etapas) => Promise.all(itens.map(async (it) => {
  let r;
  for (let i = 0; i < etapas.length; i++) r = await (i ? etapas[i](r, it) : etapas[0](it));
  return r;
}));
const parallel = async (fs_) => Promise.all(fs_.map((f) => f()));
const phase = () => {};
const log = () => {};

const fonte = fs.readFileSync(ROTEIRO, 'utf8').replace(/^export const meta\b/m, 'const meta');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
let roteiro;
try {
  roteiro = new AsyncFunction('args', 'agent', 'pipeline', 'parallel', 'phase', 'log', fonte);
} catch (e) {
  console.error('ERRO de sintaxe no roteiro: ' + e.message);
  process.exit(1);
}

// executa o roteiro com os args dados, com um agente de mentira, e devolve os textos de tarefa montados
async function montar(a) {
  const textos = [];
  const agent = async (texto, o) => {
    const extra = o.schema ? '\n\nFORMATO DO RETORNO — devolva só um objeto JSON que siga este esquema:\n' + JSON.stringify(o.schema, null, 2) : '';
    textos.push({ label: o.label, texto: texto + extra });
    return o.schema ? { validadores_ok: true } : 'ok';
  };
  await roteiro(a, agent, pipeline, parallel, phase, log);
  return textos;
}

// confere (e, com SAIDA, grava) os textos de uma rodada; imprime o bloco da rodada e devolve o número de problemas
function conferir(a, textos) {
  const editor = a.pauta === 'editor' || a.pauta === 'universetoday';
  const esperados = a.pauta === 'universetoday' ? 9 : 6;
  const pastaEd = '/edicoes/' + (a.pasta || a.data) + '/';
  let problemas = 0;
  for (const m of a.materias || []) {
    if (!/^\d{2}-[a-z0-9-]+$/.test(m.slug || '')) {
      console.error('ERRO : slug fora do padrão NN-assunto: ' + m.slug);
      problemas++;
      continue;
    }
    const meus = textos.filter((t) => t.label.slice(t.label.indexOf(':') + 1) === m.slug);
    console.log('== ' + m.slug + ' (' + m.tipo + '): ' + meus.length + ' texto(s) de tarefa');
    if (meus.length !== esperados) { console.error('   ERRO : eram esperados ' + esperados); problemas++; }
    for (const t of meus) {
      const n = ETAPA[t.label.split(':')[0]];
      const defeitos = [];
      if (/undefined|\[object Object\]/.test(t.texto)) defeitos.push('"undefined" no texto');
      // matéria avulsa: nada do post do Astrobiology.com, e o destino é a pasta da avulsa
      if (editor && /astrobiology_post\.txt|\bpost\.html\b/.test(t.texto)) defeitos.push('cita astrobiology_post.txt ou post.html');
      if (editor && !t.texto.includes(pastaEd)) defeitos.push('não cita a pasta ' + pastaEd);
      console.log('   etapa ' + n + ' (' + t.label + '): ' + t.texto.length + ' caracteres' + (defeitos.length ? '  ERRO: ' + defeitos.join('; ') : ''));
      if (defeitos.length) problemas++;
      if (saida) {
        fs.mkdirSync(path.join(saida, m.slug), { recursive: true });
        fs.writeFileSync(path.join(saida, m.slug, 'etapa' + n + '.txt'), t.texto);
      }
    }
  }
  if (saida) console.log('textos gravados em ' + path.resolve(saida) + '/<slug>/etapaN.txt');
  console.log(problemas ? '-> REPROVADO (' + problemas + ' problema(s))' : '-> OK');
  return problemas;
}

(async () => {
  let problemas = conferir(args, await montar(args));
  if (argsEditor) {
    console.log('');
    console.log('modo matéria avulsa (pasta ' + argsEditor.pasta + ', pauta ' + argsEditor.pauta + '):');
    problemas += conferir(argsEditor, await montar(argsEditor));
    const argsUT = { ...args, pasta: '2026-01-01-universe-today', pauta: 'universetoday' };
    console.log('');
    console.log('modo Universe Today (pasta ' + argsUT.pasta + ', pauta ' + argsUT.pauta + '):');
    problemas += conferir(argsUT, await montar(argsUT));
  }
  process.exit(problemas ? 1 : 0);
})().catch((e) => {
  console.error('ERRO ao montar os textos: ' + e.message);
  process.exit(1);
});
