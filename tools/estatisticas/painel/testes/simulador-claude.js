// Roda dentro da página, antes dela: imita window.claude com db e downloads. Só para teste.
module.exports = cfg => {
  let ouvinte; const salvos = (window.__salvos = []); const conge = o => { if (o && typeof o === 'object') { Object.values(o).forEach(conge); Object.freeze(o); } return o; };
  const foto = (docs, cache) => ({ metadata: { fromCache: !!cache }, docs: Object.entries(docs).map(([id, v]) => ({ id, exists: true, data: () => conge(JSON.parse(JSON.stringify(v))) })) });
  window.__assinaturas = 0; window.__envia = (docs, cache) => ouvinte(foto(docs, cache));
  if (cfg.semClaude) return;
  const db = { collection: c => ({ onSnapshot: (ok, erro) => { window.__assinaturas++; ouvinte = ok; window.__erro = erro; if (cfg.docs) setTimeout(() => ok(foto(cfg.docs, cfg.cache)), 30); return () => {}; } }) };
  const downloads = { save: async a => { if (cfg.recusa) throw { code: 'declined', message: 'x' }; salvos.push(a); return { status: 'saved' }; } };
  window.claude = Object.freeze({ use: async n => n === 'db' ? (cfg.dbNulo ? null : db) : n === 'downloads' ? (cfg.semDownloads ? null : downloads) : null });
};
