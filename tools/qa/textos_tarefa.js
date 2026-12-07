#!/usr/bin/env node
// textos_tarefa — monta, sem chamar agente nenhum, os textos de tarefa que o roteiro de produção
// (tools/rotina/producao.workflow.js) entregaria aos seis agentes de cada matéria.
//
// Uso:
//   node tools/qa/textos_tarefa.js                  confere o roteiro com duas matérias de mentira
//                                                   (uma "artigo", uma "sem-artigo"): sintaxe e os doze textos
//   node tools/qa/textos_tarefa.js ARGS.json SAIDA  com os args reais (o mesmo objeto que a ferramenta Workflow
//                                                   recebe), grava SAIDA/<slug>/etapa1.txt … etapa6.txt
//
// Serve para conferir o roteiro depois de alterá-lo e para o plano B da skill edicao-diaria (produção
// sem a ferramenta Workflow: cada etapaN.txt vira a tarefa de um subagente, na ordem). O texto da etapa 6
// ganha no fim o esquema JSON do retorno, que a ferramenta Workflow passaria à parte.
// Só lê o roteiro; não altera nada no repositório. Código de saída: 0 se cada matéria teve seis textos
// sem "undefined"; 1 se o roteiro falhou ou um texto saiu defeituoso; 2 se os argumentos são inválidos.
'use strict';
const fs = require('fs');
const path = require('path');

const ROTEIRO = path.join(__dirname, '..', 'rotina', 'producao.workflow.js');
const ETAPA = { dossie: 1, redacao: 2, checagem: 3, revisao: 4, kit: 5, auditoria: 6 };
const cli = process.argv.slice(2);
if (cli.length === 1 || cli.length > 2) {
  console.error('uso: node tools/qa/textos_tarefa.js [ARGS.json SAIDA]');
  process.exit(2);
}
const args = cli.length
  ? JSON.parse(fs.readFileSync(cli[0], 'utf8'))
  : { raiz: '/r', data: '2026-01-01', tmp: '/t', materias: [
      { slug: '01-teste', tipo: 'artigo', titulo: 'T' },
      { slug: '02-teste', tipo: 'sem-artigo', titulo: 'T' }] };
const saida = cli[1];

const textos = [];
const agent = async (texto, o) => {
  const extra = o.schema ? '\n\nFORMATO DO RETORNO — devolva só um objeto JSON que siga este esquema:\n' + JSON.stringify(o.schema, null, 2) : '';
  textos.push({ label: o.label, texto: texto + extra });
  return o.schema ? { validadores_ok: true } : 'ok';
};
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

roteiro(args, agent, pipeline, parallel, phase, log).then(() => {
  let problemas = 0;
  for (const m of args.materias || []) {
    if (!/^\d{2}-[a-z0-9-]+$/.test(m.slug || '')) {
      console.error('ERRO : slug fora do padrão NN-assunto: ' + m.slug);
      problemas++;
      continue;
    }
    const meus = textos.filter((t) => t.label.slice(t.label.indexOf(':') + 1) === m.slug);
    console.log('== ' + m.slug + ' (' + m.tipo + '): ' + meus.length + ' texto(s) de tarefa');
    if (meus.length !== 6) { console.error('   ERRO : eram esperados 6'); problemas++; }
    for (const t of meus) {
      const n = ETAPA[t.label.split(':')[0]];
      const ruim = /undefined|\[object Object\]/.test(t.texto);
      console.log('   etapa ' + n + ' (' + t.label + '): ' + t.texto.length + ' caracteres' + (ruim ? '  ERRO: "undefined" no texto' : ''));
      if (ruim) problemas++;
      if (saida) {
        fs.mkdirSync(path.join(saida, m.slug), { recursive: true });
        fs.writeFileSync(path.join(saida, m.slug, 'etapa' + n + '.txt'), t.texto);
      }
    }
  }
  if (saida) console.log('textos gravados em ' + path.resolve(saida) + '/<slug>/etapaN.txt');
  console.log(problemas ? '-> REPROVADO (' + problemas + ' problema(s))' : '-> OK');
  process.exit(problemas ? 1 : 0);
}).catch((e) => {
  console.error('ERRO ao montar os textos: ' + e.message);
  process.exit(1);
});
