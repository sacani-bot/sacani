export const meta = {
  name: 'podcast-astronomy-daily',
  description: 'Roteiro corrido de 20 a 30 minutos com as notícias da edição, escrito por um agente e checado por outro',
  phases: [{ title: 'Roteiro' }, { title: 'Checagem' }],
}
// args: { raiz, pasta, tmp, hoje, slugs: [na ordem do roteiro], fio }
const { raiz, pasta, tmp, hoje, slugs, fio } = args
if (!raiz || !tmp || !/^\d{4}-\d{2}-\d{2}-astronomy-daily(-\d)?$/.test(pasta || '') || !slugs?.length) throw new Error('args incompletos')
const E = `${raiz}/edicoes/${pasta}`, md = `${E}/roteiro-podcast.md`
const confere = `python3 ${raiz}/tools/roteiro/podcast_docx.py ${md} ${tmp}/roteiro-podcast.docx "Space Today — roteiro de podcast" --noticias ${slugs.length}`
const saida = { type: 'object', properties: { palavras: { type: 'number' }, ok: { type: 'boolean' }, correcoes: { type: 'array', items: { type: 'string' } }, pendencias: { type: 'array', items: { type: 'string' } } }, required: ['palavras', 'ok', 'correcoes', 'pendencias'] }
const lista = slugs.map((s, i) => `${i + 1}. ${E}/${s}/`).join('\n')
const base = `Edição Astronomy Daily da newsletter Space Today, de Sérgio Sacani. Hoje é ${hoje}. As notícias, na ordem do roteiro:\n${lista}\nEscreva só em ${md} e em ${tmp}; sem commit. Trabalhe rápido, com leituras em paralelo.\n`
await agent(`${base}
Leia ${raiz}/.claude/agents/roteirista-podcast.md e trabalhe como ele. Leia materia.md e editorial.json de cada notícia (o dossie.md, só na dúvida). Escreva ${md}: de 3.700 a 4.200 palavras de fala, o que dá de 25 a 28 minutos, com a introdução e as ${slugs.length} notícias na ordem acima. Fio condutor sugerido: ${fio || 'escolha um que nasça dos fatos'}. Rode ${confere} até passar. Devolva a contagem.`, { label: 'roteirista', phase: 'Roteiro', schema: saida })
return await agent(`${base}
Confira ${md} contra materia.md e dossie.md de cada notícia, como adversário do texto: cada número, nome, data, fala, estágio (preprint, plano, resultado) e comparação do dia a dia. Leia ${raiz}/.claude/agents/roteirista-podcast.md e confira também o formato e o ouvido: frase longa demais para falar, transição mecânica, trecho que perde o ouvinte. Corrija direto, com a menor edição possível, e rode ${confere} até passar.`, { label: 'checagem do roteiro', phase: 'Checagem', effort: 'medium', schema: saida })
