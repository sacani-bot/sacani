// Desenha um slide em HTML a partir dos elementos em polegadas. Serve à tela e ao PDF, com a mesma geometria do PowerPoint.
function slideHTML(s, url) {
  const d = document.createElement('div'); d.className = 'slide';
  d.style.cssText = `position:relative;overflow:hidden;background:${s.cor};container-type:inline-size`;
  const L = 13.333, u = v => (v / L * 100).toFixed(4) + 'cqw', pt = v => u(v / 72);
  for (const e of s.el) {
    const x = document.createElement(e.t === 'img' ? 'img' : 'div');
    x.style.cssText = `position:absolute;left:${u(e.x)};top:${u(e.y)};width:${u(e.w)};height:${u(e.h)};`;
    if (e.t === 'ret') x.style.background = e.cor;
    else if (e.t === 'img') { x.src = url(e.src); x.alt = ''; }
    else {
      x.style.cssText += `display:flex;flex-direction:column;justify-content:${e.ancora === 'base' ? 'flex-end' : 'flex-start'};white-space:pre-line;overflow-wrap:break-word;color:${e.cor};font:${e.neg ? 700 : 400} ${pt(e.tam)}/${pt(e.entre)} ${e.fonte === 'titulo' ? "Georgia,'Liberation Serif',serif" : 'Arial,Helvetica,sans-serif'};text-align:${{ esq: 'left', centro: 'center', dir: 'right' }[e.alinha]}`;
      const t = document.createElement('div'); t.textContent = e.texto; x.append(t);
    }
    d.append(x);
  }
  return d;
}
