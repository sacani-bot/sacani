/* Space Today Coletor: sem cookies, sem identificador guardado. */
(function (w, d) {
	"use strict";
	function tudo() {
		var CHAVE = "stc_fora", n = w.navigator, l = w.location,
			el = d.getElementById("stc-d"), cfg, partes, parado = false,
			id, pronto, fila, vistos, reserva = false,
			soma, desde, ultima, faixa, pulsos, enviado, faixaEnviada, fez60, espera;

		var seguro = function (f) {
			return function (e) { try { f(e); } catch (x) {} };
		};
		var ouvir = function (alvo, nome, f, captura) {
			alvo.addEventListener(nome, seguro(f), captura ? true : { passive: true });
		};
		var fora = function () {
			try { return w.localStorage.getItem(CHAVE) === "1"; } catch (e) { return false; }
		};

		/* Link "Não contar minhas visitas": única gravação no aparelho, a pedido do leitor. */
		var rotular = function () {
			var x = d.querySelectorAll("[data-stc-fora]"), i;
			for (i = 0; i < x.length; i++) {
				x[i].textContent = fora() ? "Suas visitas não são contadas. Voltar a contar" : "Não contar minhas visitas";
			}
		};
		d.addEventListener("click", seguro(function (e) {
			if (!subir(e.target, function (x) { return x.hasAttribute("data-stc-fora"); })) { return; }
			e.preventDefault();
			if (fora()) { w.localStorage.removeItem(CHAVE); } else { w.localStorage.setItem(CHAVE, "1"); parado = true; }
			rotular();
		}));
		rotular();

		if (!el || n.webdriver || n.globalPrivacyControl || n.doNotTrack === "1" || fora() || !w.crypto || !w.crypto.getRandomValues) { return; }
		cfg = JSON.parse(el.textContent);
		partes = cfg.d.split("|");

		function subir(x, f) {
			while (x && x !== d) {
				if (x.nodeType === 1 && f(x)) { return x; }
				x = x.parentNode;
			}
			return null;
		}
		function semWww(h) { return (h || "").toLowerCase().replace(/^www\./, ""); }
		function par(nome) {
			var m = new RegExp("[?&]" + nome + "=([^&#]*)").exec(l.search);
			try { return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : ""; } catch (e) { return ""; }
		}
		function corpo(o) {
			var s = [], k;
			for (k in o) { if (o[k] !== "") { s.push(k + "=" + encodeURIComponent(o[k])); } }
			return s.join("&");
		}
		function pedir(url, s) {
			return w.fetch(url, {
				method: "POST", body: s, keepalive: true, credentials: "same-origin",
				headers: { "Content-Type": "application/x-www-form-urlencoded" }
			});
		}
		/* Pulsos e eventos esperam a visualização chegar; se a página vai embora, saem assim mesmo. */
		function mandar(o) {
			o.id = id;
			/* Página isolada: cada envio leva a assinatura, no lugar da origem que o navegador esconde. */
			if (cfg.o) { o.d = cfg.d; o.s = cfg.s; }
			if (pronto) { despachar(corpo(o)); } else { fila.push(corpo(o)); }
		}
		function despachar(s) {
			var url = reserva ? cfg.x : cfg.u, ok = false;
			if (n.sendBeacon) { ok = n.sendBeacon(url, new Blob([s], { type: "application/x-www-form-urlencoded" })); }
			if (!ok && w.fetch) { pedir(url, s)["catch"](function () {}); }
		}
		function esvaziar() {
			pronto = true;
			while (fila.length) { despachar(fila.shift()); }
		}

		function vista(volta) {
			var b = new Uint8Array(8), i, r, m, o, s, minha;
			w.crypto.getRandomValues(b);
			for (id = "", i = 0; i < 8; i++) { id += ("0" + b[i].toString(16)).slice(-2); }
			minha = id;
			pronto = false; fila = []; vistos = {};
			soma = 0; ultima = Date.now(); desde = d.visibilityState === "hidden" ? 0 : ultima;
			faixa = 0; pulsos = 0; enviado = -1; faixaEnviada = -1; fez60 = false;

			m = /^[a-z\-]+:\/\/([^\/?#:]+)/i.exec(volta ? "" : d.referrer);
			r = m ? semWww(m[1]) : "";
			o = {
				t: "v", id: id, d: cfg.d, s: cfg.s,
				r: r === semWww(l.hostname) ? "" : r.slice(0, 100),
				us: volta ? "" : par("utm_source").slice(0, 60),
				um: volta ? "" : par("utm_medium").slice(0, 60),
				uc: volta ? "" : par("utm_campaign").slice(0, 60),
				tp: n.maxTouchPoints > 1 ? 1 : 0,
				/* Veio de outra página daqui: se a sessão já tiver vencido, é retomada, não acesso direto. */
				ri: volta || (r && r === semWww(l.hostname)) ? 1 : ""
			};
			if (partes[1] === "busca") { o.q = par("s").slice(0, 80); o.z = cfg.z; }
			if (partes[1] === "404") { o.n = l.pathname.slice(0, 160); }
			s = corpo(o);
			if (!w.fetch) { despachar(s); esvaziar(); return; }
			var fim = function () { if (id === minha) { esvaziar(); } };
			var outra = function () {
				if (reserva) { fim(); return; }
				reserva = true;
				pedir(cfg.x, s).then(fim, fim);
			};
			pedir(reserva ? cfg.x : cfg.u, s).then(function (x) {
				if (x.status === 401 || (x.status > 402 && x.status < 406)) { outra(); } else { fim(); }
			}, outra);
		}

		/* Soma o trecho visível, até 60 s depois da última atividade. */
		function contar() {
			var agora = Date.now(), ate = Math.min(agora, ultima + 60000);
			if (desde && ate > desde) { soma += ate - desde; }
			desde = d.visibilityState === "hidden" ? 0 : agora;
		}
		function atividade() { contar(); ultima = Date.now(); }

		function texto() {
			var x, i, maior = null;
			if (partes[1] === "post" || partes[1] === "page") {
				x = d.querySelectorAll("article");
				for (i = 0; i < x.length; i++) { if (!maior || x[i].offsetHeight > maior.offsetHeight) { maior = x[i]; } }
				maior = maior || d.querySelector(".entry-content");
			}
			return maior || d.querySelector("main") || d.body;
		}
		function medir() {
			var b = texto().getBoundingClientRect(), f;
			if (b.height > 0) {
				f = (w.innerHeight - b.top) / b.height;
				/* 1% de folga: medidas quebradas nunca chegariam a 100. */
				faixa = Math.max(faixa, Math.floor(Math.max(0, Math.min(1, f + 0.01)) * 4) * 25);
			}
		}
		function pulso() {
			var e;
			if (parado || !id) { return; }
			contar();
			medir();
			e = Math.min(1800, Math.round(soma / 1000));
			if (pulsos >= 20 || (enviado >= 0 && e - enviado < 5 && faixa === faixaEnviada)) { return; }
			pulsos++; enviado = e; faixaEnviada = faixa;
			mandar({ t: "p", e: e, k: faixa });
		}
		function sair() {
			pulso();
			if (id) { esvaziar(); }
		}
		function evento(o, chave) {
			if (parado || !id || vistos[chave]) { return; }
			vistos[chave] = 1;
			o.t = "e";
			mandar(o);
		}
		function marcado(x) {
			var c = x.getAttribute("data-st-evento");
			evento({ ev: "conv", c: c, nm: (x.getAttribute("data-st-nome") || "").slice(0, 60) }, "c" + c);
		}
		function clique(e) {
			var a, m;
			if (e.type === "auxclick" && e.button !== 1) { return; }
			a = subir(e.target, function (x) { return x.tagName === "A" && x.hasAttribute("href"); });
			if (a && /^https?:$/.test(a.protocol) && semWww(a.hostname) !== semWww(l.hostname)) {
				a = (a.host + a.pathname).slice(0, 200);
				evento({ ev: "saida", a: a }, "s" + a);
			}
			m = subir(e.target, function (x) { return x.hasAttribute("data-st-evento"); });
			if (m && m.tagName !== "FORM") { marcado(m); }
		}

		function comecar() {
			vista(false);
			var i, nomes = ["scroll", "touchstart", "keydown", "pointermove", "pointerdown"];
			for (i = 0; i < nomes.length; i++) { ouvir(w, nomes[i], atividade); }
			ouvir(w, "scroll", function () {
				if (!espera) { espera = setTimeout(seguro(function () { espera = 0; medir(); }), 200); }
			});
			ouvir(d, "visibilitychange", function () {
				if (d.visibilityState === "hidden") { sair(); } else { contar(); ultima = Date.now(); }
			});
			ouvir(w, "pagehide", sair);
			ouvir(w, "pageshow", function (e) { if (e.persisted && !parado) { vista(true); } });
			ouvir(d, "click", clique, true);
			ouvir(d, "auxclick", clique, true);
			ouvir(d, "submit", function (e) {
				var f = subir(e.target, function (x) { return x.hasAttribute("data-st-evento"); });
				if (f && f.tagName === "FORM") { marcado(f); }
			}, true);
			setInterval(seguro(function () {
				if (fez60) { return; }
				contar();
				if (soma >= 60000) { fez60 = true; pulso(); }
			}), 5000);
		}
		if (d.prerendering) {
			d.addEventListener("prerenderingchange", seguro(comecar), { once: true });
		} else {
			comecar();
		}
	}
	try { tudo(); } catch (e) {}
})(window, document);
