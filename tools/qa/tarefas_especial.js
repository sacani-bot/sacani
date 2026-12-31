#!/usr/bin/env node
// tarefas_especial: monta, sem chamar agente nenhum, os textos de tarefa dos roteiros do vídeo especial (tools/rotina/especial-*.workflow.js).
//
// Uso:
//   node tools/qa/tarefas_especial.js                          confere os três roteiros com argumentos de mentira (sintaxe, "undefined", argumento que falta)
//   node tools/qa/tarefas_especial.js pesquisa ARGS.json SAIDA grava SAIDA/<agente>.txt com os argumentos reais: é o plano B da skill
//                                                              video-especial numa sessão sem a ferramenta Workflow (cada texto vira a tarefa de um subagente)
'use strict';
const fs = require('fs'), path = require('path');
const AF = Object.getPrototypeOf(async function () {}).constructor;
const A = { S: '/s', raiz: '/r', hoje: '1º de janeiro de 2026', tema: 'um tema' };
const TESTE = {
  pesquisa: { ...A, temas: [{ n: '01', chave: 'a', rotulo: 'a', texto: 'perguntas' }], acervo: { n: '02', momentos: 'começo, meio, fim' }, leitores: [{ n: '03', chave: 'b', rotulo: 'b', trecho: 'x.txt', foco: 'y' }], base: { n: '04', arquivo: '/s/fontes/base.txt' } },
  revisao: { ...A, partes: 'p00 a p02', palavras: 1500, blocos: [{ id: 'A', partes: 'p00 a p02' }], base: '/s/fontes/base.txt', curta: { id: '1-hora', palavras: 900 }, relogio: 'some 3 horas', fontes: 'fonte primária em x.txt' },
  prova: { ...A, novas: [{ id: 'A', arquivo: '/s/prova/novas-A.txt', faixa: 'p00 a p02' }], curta: { id: '1-hora', nome: 'versão de 1 hora' }, metades: [{ id: '1', faixa: 'p00 a p02' }], dossie: true, costura: 'p01' },
};
const MAUS = {     // argumento torto tem de parar antes de gastar agente
  pesquisa: [[{ acervo: { n: '02' } }, 'momentos'], [{ base: { n: '04' } }, 'arquivo'], [{ base: { n: '01', arquivo: 'x' } }, 'mesmo número']],
  revisao: [[{ so: ['voz', 'história'] }, 'não existe: história'], [{ palavras: '18.000' }, 'número inteiro'], [{ relogio: { zero: 'x' } }, 'é uma frase'], [{ base: { arquivo: 'x' } }, 'é o caminho do arquivo']],
  prova: [[{ curta: { pasta: 'x' } }, 'falta "id"'], [{ novas: [{ id: 'A' }] }, 'falta "arquivo"'], [{ metades: ['p00 a p18'] }, 'falta "id"']],
};
const ESPERADOS = { pesquisa: 4, revisao: 6, prova: 5 };

async function monta(qual, args) {
  const src = fs.readFileSync(path.join(__dirname, '..', 'rotina', `especial-${qual}.workflow.js`), 'utf8').replace(/^export const meta\b/m, 'const meta');
  const textos = [];
  const agent = async (p, o) => { textos.push([o.label, p, o.schema]); return { achados: [] }; };
  await new AF('args', 'agent', 'pipeline', 'parallel', 'phase', 'log', src)(args, agent, null, fs_ => Promise.all(fs_.map(f => f())), () => {}, () => {});
  return textos;
}

(async () => {
  const [qual, arq, saida] = process.argv.slice(2);
  if (qual) {
    if (!TESTE[qual] || !saida) { console.error('uso: node tools/qa/tarefas_especial.js [pesquisa|revisao|prova ARGS.json SAIDA]'); process.exit(2); }
    const ts = await monta(qual, JSON.parse(fs.readFileSync(arq, 'utf8'))); fs.mkdirSync(saida, { recursive: true });
    for (const [l, p, e] of ts) {
      const f = path.join(saida, l.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-zA-Z0-9]+/g, '-').toLowerCase() + '.txt');
      fs.writeFileSync(f, `${p}\n\nTermine a resposta com um objeto JSON neste esquema, e só com ele:\n${JSON.stringify(e)}\n`); console.log(f);
    }
    return;
  }
  let ruim = 0;
  for (const q of Object.keys(TESTE)) {
    const ts = await monta(q, TESTE[q]), maus = ts.filter(([, p]) => /undefined|\[object|NaN|\$\{/.test(p)); let recusou = false;
    try { await monta(q, { S: '/s' }); } catch (e) { recusou = /args incompletos/.test(e.message); }
    for (const [mau, frase] of MAUS[q]) try { await monta(q, { ...TESTE[q], ...mau }); recusou = false; } catch (e) { if (!e.message.includes(frase)) recusou = false; }
    const ok = ts.length === ESPERADOS[q] && !maus.length && recusou; ruim += !ok;
    console.log(`${ok ? 'ok   ' : 'FALHA'} ${q}: ${ts.length} tarefas, de ${Math.min(...ts.map(t => t[1].length))} a ${Math.max(...ts.map(t => t[1].length))} caracteres${maus.length ? '; texto defeituoso: ' + maus.map(m => m[0]).join(', ') : ''}${recusou ? '' : '; não recusou argumento que falta'}`);
  }
  process.exit(ruim ? 1 : 0);
})().catch(e => { console.error('ERRO: ' + e.message); process.exit(1); });
