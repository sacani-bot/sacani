(function () {
  'use strict';
  var C = window.STA || {}, d = document, caixa = d.querySelector('.sta-aviso'), feito = {}, volta = null;
  function ler() {
    var m = d.cookie.match(new RegExp('(?:^|; )' + C.cookie + '=m([01])a([01])(?:;|$)'));
    return m ? { medicao: m[1] === '1', anuncios: m[2] === '1' } : null;
  }
  function grava(e) {
    d.cookie = C.cookie + '=m' + (+e.medicao) + 'a' + (+e.anuncios) + '; Max-Age=15552000; Path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  }
  function script(src, attrs) {
    var s = d.createElement('script'); s.async = true; s.src = src;
    for (var k in attrs || {}) s.setAttribute(k, attrs[k]);
    d.head.appendChild(s); return s;
  }
  function gtag() { window.dataLayer.push(arguments); }
  function consent(e) {
    var a = e.anuncios ? 'granted' : 'denied';
    return { analytics_storage: e.medicao ? 'granted' : 'denied', ad_storage: a, ad_user_data: a, ad_personalization: a };
  }
  function aplica(e) {
    if (e.medicao || e.anuncios) {
      window.dataLayer = window.dataLayer || [];
      gtag('consent', feito.consent ? 'update' : 'default', consent(e)); feito.consent = 1;
    }
    if (e.medicao && C.google && !feito.google) {
      feito.google = 1; gtag('js', new Date()); gtag('config', C.google);
      script('https://www.googletagmanager.com/gtag/js?id=' + C.google);
    }
    if (e.medicao && !feito.burst) {
      feito.burst = 1;
      [].forEach.call(d.querySelectorAll('script[data-sta="medicao"]'), function (v) { if (v.src) script(v.src); });
    }
    if (e.anuncios && C.meta && !feito.meta) {
      feito.meta = 1;
      var n = window.fbq = window._fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
      script('https://connect.facebook.net/en_US/fbevents.js');
      n('init', C.meta); n('track', 'PageView');
    }
    if (e.anuncios && C.adsense && !feito.ads) {
      var b = d.querySelectorAll('.sta-anuncio[data-slot]'); if (!b.length) return;
      feito.ads = 1;
      script('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + C.adsense, { crossorigin: 'anonymous' });
      [].forEach.call(b, function (x) {
        var i = d.createElement('ins'); i.className = 'adsbygoogle'; i.style.display = 'block';
        i.setAttribute('data-ad-client', C.adsense); i.setAttribute('data-ad-slot', x.getAttribute('data-slot'));
        i.setAttribute('data-ad-format', 'auto'); i.setAttribute('data-full-width-responsive', 'true');
        x.appendChild(i); x.hidden = false; (window.adsbygoogle = window.adsbygoogle || []).push({});
      });
    }
  }
  if (!caixa) return;
  var op = caixa.querySelector('.sta-escolhas'), bE = caixa.querySelector('[data-sta="escolher"]'), bS = caixa.querySelector('[data-sta="salvar"]');
  function campo(n) { return caixa.querySelector('[name="' + n + '"]'); }
  function detalha(s) { op.hidden = !s; bS.hidden = !s; bE.hidden = s; bE.setAttribute('aria-expanded', String(s)); }
  function apagaCookies() {
    // Some com o que já tinha sido gravado neste domínio.
    d.cookie.split('; ').forEach(function (c) {
      var n = c.split('=')[0];
      if (/^(_ga|_gid|_gcl|_fbp|_fbc|burst_|__gads|__gpi|__eoi)/.test(n)) {
        ['', '; Domain=' + location.hostname, '; Domain=.' + location.hostname].forEach(function (x) { d.cookie = n + '=; Max-Age=0; Path=/' + x; });
      }
    });
  }
  function decide(e) {
    var antes = ler(); grava(e); caixa.hidden = true; if (volta) { volta.focus(); volta = null; }
    if (antes && ((antes.medicao && !e.medicao) || (antes.anuncios && !e.anuncios))) { apagaCookies(); location.reload(); return; }
    if (!e.medicao || !e.anuncios) { if (!e.medicao && !e.anuncios) apagaCookies(); }
    aplica(e);
  }
  caixa.addEventListener('click', function (ev) {
    var b = ev.target.closest('button'); if (!b) return;
    var a = b.getAttribute('data-sta');
    if (a === 'aceitar') decide({ medicao: true, anuncios: true });
    if (a === 'recusar') decide({ medicao: false, anuncios: false });
    if (a === 'escolher') { detalha(true); campo('medicao').focus(); }
    if (a === 'salvar') decide({ medicao: campo('medicao').checked, anuncios: campo('anuncios').checked });
  });
  d.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-sta-abrir]'); if (!b) return;
    var e = ler() || {}; campo('medicao').checked = !!e.medicao; campo('anuncios').checked = !!e.anuncios;
    volta = b; detalha(true); caixa.hidden = false; caixa.querySelector('h2').focus();
  });
  var e = ler(); if (e) aplica(e); else caixa.hidden = false;
})();
