<?php
/**
 * Página ao vivo. Recebe $nonce, $dentro e $aviso de STC_Vivo::pagina().
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
?>
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#17133f">
<link rel="icon" type="image/jpeg" href="<?php echo esc_url( plugins_url( 'assets/logo.jpg', __DIR__ ) ); ?>">
<title>Ao vivo: Space Today</title>
<style nonce="<?php echo esc_attr( $nonce ); ?>">
:root{color-scheme:dark;--fundo:#17133f;--cartao:#241f55;--tinta:#fff;--tinta2:#dad7f0;--linha:rgba(205,200,255,.28);--vidro:rgba(20,16,56,.62);--serie:#338ced;--acento:#ff7aa2;--bom:#53c556;--aviso:#fbb315}
*{box-sizing:border-box;min-width:0}
body{margin:0;min-height:100vh;color:var(--tinta);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
body::before{content:"";position:fixed;inset:0;z-index:-1;background:linear-gradient(rgba(16,12,46,.42),rgba(16,12,46,.6)),url("<?php echo esc_url( plugins_url( 'assets/ceu.jpg', __DIR__ ) ); ?>") center/cover no-repeat}
html{background:var(--fundo)}h1,h2,p{margin:0}h1{font-size:19px;line-height:1.2}h2{font-size:18px;line-height:1.3}
button,input{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:2px solid var(--acento);outline-offset:2px;border-radius:4px}
[hidden]{display:none!important}
.eixo,.porta{text-shadow:0 0 3px rgba(16,12,46,.95),0 0 10px rgba(16,12,46,.8)}.dica,.porta button,.per [aria-pressed=true]{text-shadow:none}
.so{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.eixo{max-width:1200px;margin:auto;padding:0 24px 48px;overflow-x:clip}
header{display:flex;flex-wrap:wrap;align-items:center;gap:8px 20px;padding:18px 0;border-bottom:1px solid var(--linha)}
h1{display:flex;align-items:center;gap:16px}h1 img{display:block;width:88px;height:88px;border-radius:14px}h1 span{font-weight:600}
header h1{margin-right:auto}
.estado{color:var(--tinta2);font-size:14px;display:flex;align-items:center;gap:8px}
.estado i{width:9px;height:9px;border-radius:50%;background:var(--bom)}
.estado.mau{color:var(--aviso)}.estado.mau i{background:var(--aviso);border-radius:1px}
.simples{background:var(--vidro);border:1px solid var(--linha);border-radius:10px;min-height:44px;padding:0 16px;font-size:14px}
.simples:hover{border-color:var(--tinta2)}
.topo{display:grid;grid-template-columns:minmax(280px,auto) 1fr;gap:32px 56px;padding:36px 0;align-items:end}
.num b{display:block;font-size:clamp(76px,11vw,128px);line-height:.9;letter-spacing:-.04em}
.num span{display:block;color:var(--tinta2);margin-top:14px}
.num .v{display:block;font-size:clamp(34px,4.4vw,48px);line-height:1;letter-spacing:-.02em;margin-top:24px}
.num .v+span{margin-top:8px}
.per{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding-bottom:28px}
.per button{display:block;text-align:left;background:var(--vidro);border:1px solid var(--linha);border-radius:12px;padding:14px 16px;line-height:1.3}
.per button:hover{border-color:var(--tinta2)}
.per button[aria-pressed=true]{background:#fff;border-color:#fff;color:var(--fundo)}
.per span,.per small{display:block;font-size:14px;color:var(--tinta2)}
.per b{display:block;font-size:26px;line-height:1.1;margin-top:10px;font-variant-numeric:tabular-nums}
.per [aria-pressed=true] span,.per [aria-pressed=true] small{color:#4b4580}
.graf{position:relative}
.graf .cab{display:flex;justify-content:space-between;gap:16px;align-items:baseline;margin-bottom:14px}
.graf .cab p{color:var(--tinta2);font-size:14px;text-align:right}
.barras{display:flex;gap:2px;height:170px;border-bottom:1px solid var(--linha)}
.barras div{flex:1;display:flex;align-items:flex-end}
.barras i{display:block;width:100%;max-width:24px;margin:auto auto 0;background:var(--serie);border-radius:4px 4px 0 0}
.barras div:last-child i{opacity:.5}.barras div:hover i,.barras div.on i{background:#8fc2f8}
.eixox{display:flex;justify-content:space-between;color:var(--tinta2);font-size:13px;margin-top:6px}
.dica{position:absolute;top:26px;background:#fff;color:#17133f;border-radius:8px;padding:6px 10px;font-size:14px;pointer-events:none;white-space:nowrap;transform:translateX(-50%)}
.fatos{display:grid;grid-template-columns:repeat(2,1fr);border-block:1px solid var(--linha)}
.fatos div{padding:20px 24px 20px 0}.fatos div+div{padding-left:24px;border-left:1px solid var(--linha)}
.fatos b{display:block;font-size:30px;line-height:1.1}.fatos span{color:var(--tinta2);font-size:14px}
.listas{display:grid;grid-template-columns:1.7fr 1fr;gap:40px 56px;padding-top:36px}
.lado{display:grid;gap:36px;align-content:start}
ol{list-style:none;margin:14px 0 0;padding:0}
li{padding:10px 0;border-top:1px solid var(--linha)}
li .l{display:flex;justify-content:space-between;gap:20px;align-items:baseline}
li a{color:inherit;text-decoration:none}li a:hover{text-decoration:underline}
li b{flex:none;font-variant-numeric:tabular-nums}
.tr{height:4px;margin-top:7px;border-radius:2px;background:rgba(205,200,255,.18)}
.tr i{display:block;height:100%;min-width:4px;border-radius:2px;background:var(--serie)}
.vazio{color:var(--tinta2);padding:16px 0}
footer{color:var(--tinta2);font-size:14px;margin-top:40px;max-width:70ch}
.porta{min-height:100vh;display:grid;place-items:center;padding:24px}
.porta form{width:100%;max-width:360px;display:grid;gap:14px}
.porta h1{font-size:22px;margin-bottom:6px}.porta h1{display:grid;gap:18px}.porta h1 img{width:160px;height:160px;border-radius:20px}.porta p{color:var(--tinta2)}
.porta input{width:100%;min-height:50px;background:var(--cartao);border:1px solid #7c75b8;border-radius:10px;padding:0 14px;margin-top:6px}
.porta button{min-height:50px;border:0;border-radius:10px;background:#fff;color:var(--fundo);font-weight:600}
.porta .erro{color:var(--aviso)}
@media(max-width:800px){.topo,.listas{grid-template-columns:1fr}.eixo{padding-inline:18px}.fatos b{font-size:24px}.fatos div,.fatos div+div{padding:16px 10px 16px 0}.fatos div+div{padding-left:12px}.barras{height:130px}header form{margin-left:auto}header h1{width:100%}.per{grid-template-columns:1fr}.per button{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:12px;align-items:end;padding:12px 14px}.per span{align-self:center}.per b{font-size:20px;margin:0}}
</style>
</head>
<body>
<?php if ( ! $dentro ) : ?>
<main class="porta">
<form method="post" action="<?php echo esc_url( STC_Vivo::url() ); ?>">
	<h1><img src="<?php echo esc_url( plugins_url( 'assets/logo.jpg', __DIR__ ) ); ?>" alt="Space Today" width="400" height="400"><span>Ao vivo</span></h1>
	<p>Página privada. Entre com a senha que você escolheu.</p>
	<?php if ( '' !== $aviso ) : ?>
	<p class="erro" role="alert"><?php echo esc_html( $aviso ); ?></p>
	<?php endif; ?>
	<label>Senha<input type="password" name="senha" required autofocus autocomplete="current-password" maxlength="72"></label>
	<button>Entrar</button>
</form>
</main>
<?php else : ?>
<div class="eixo">
<header>
	<h1><img src="<?php echo esc_url( plugins_url( 'assets/logo.jpg', __DIR__ ) ); ?>" alt="Space Today" width="400" height="400"><span>Ao vivo</span></h1>
	<p class="estado" id="estado" role="status"><i></i><span>Carregando</span></p>
	<form method="post" action="<?php echo esc_url( STC_Vivo::url() ); ?>"><button class="simples" name="sair" value="1">Sair</button></form>
</header>
<main>
<section class="topo">
	<div class="num"><b id="n">0</b><span id="nl">pessoas no site</span>
		<b class="v" id="nv">0</b><span id="nvl">visualizações</span>
	</div>
	<div class="graf" id="graf"><div class="cab"><h2>Visualizações por minuto</h2><p id="pico"></p></div>
		<div class="barras" id="barras" role="img" tabindex="0"></div>
		<div class="eixox" aria-hidden="true"><span id="x0"></span><span id="x1"></span><span>agora</span></div>
		<div class="dica" id="dica" hidden></div>
		<table class="so"><caption>Visualizações por minuto, últimos 30 minutos</caption><thead><tr><th scope="col">Hora</th><th scope="col">Visualizações</th></tr></thead><tbody id="tab"></tbody></table>
	</div>
</section>
<div class="per" role="group" aria-label="Período mostrado na página">
<?php foreach ( array( 5 => 'Últimos 5 min', 30 => 'Últimos 30 min', 60 => 'Última hora', 240 => 'Últimas 4 horas', 1440 => 'Últimas 24 horas' ) as $min => $nome ) : ?>
	<button type="button" data-j="<?php echo (int) $min; ?>" aria-pressed="<?php echo 5 === $min ? 'true' : 'false'; ?>"><span><?php echo esc_html( $nome ); ?></span><div><b data-p>0</b><small>pessoas</small></div><div><b data-v>0</b><small>visualizações</small></div></button>
<?php endforeach; ?>
</div>
<section class="fatos" aria-label="Hoje">
	<div><b id="hv">0</b><span>visualizações hoje</span></div>
	<div><b id="hp">0</b><span>visitantes hoje</span></div>
</section>
<div class="listas">
	<section><h2>O que estão lendo</h2><ol id="paginas"></ol></section>
	<div class="lado">
		<section><h2>De onde vieram</h2><ol id="origens"></ol></section>
		<section><h2>Aparelho</h2><ol id="aparelhos"></ol></section>
		<section><h2>País</h2><ol id="paises"></ol></section>
	</div>
</div>
</main>
<footer>Atualiza sozinha a cada 15 segundos enquanto está aberta. Conta quem abriu uma página ou deu sinal de leitura no período escolhido, cada pessoa na última página em que esteve. Quem começou a ler antes do período conta como pessoa, mas não soma visualização nova. A contagem de pessoas recomeça à meia-noite: quem veio antes e depois dela conta duas vezes. Robôs, a equipe do site e quem pediu para não ser contado ficam de fora.</footer>
</div>
<script nonce="<?php echo esc_attr( $nonce ); ?>" data-cfasync="false" data-no-optimize="1">
(function () {
	"use strict";
	var $ = function (i) { return document.getElementById(i); }, nf = new Intl.NumberFormat("pt-BR"),
		janela = 5, relogio = 0, falhas = 0, pedido = 0, ultima = "", dados = null, marcada = -1,
		paises = null,
		PERIODO = { 5: "nos últimos 5 minutos", 30: "nos últimos 30 minutos", 60: "na última hora", 240: "nas últimas 4 horas", 1440: "nas últimas 24 horas" },
		CANAL = { direto: "Direto", busca: "Busca", youtube: "YouTube", redes: "Redes sociais", ia: "Assistente de IA", newsletter: "Newsletter", indicacao: "Outro site", campanha: "Campanha", retomada: "Continuou no site" },
		FIXAS = { "(busca)": "Busca no site", "(404)": "Página não encontrada", "(arquivo)": "Listagem do site", "/": "Página inicial", "/newsletter-astrobiologia/": "Newsletter de astrobiologia" };
	try { paises = new Intl.DisplayNames(["pt-BR"], { type: "region" }); } catch (e) {}

	function el(tag, texto, classe) {
		var x = document.createElement(tag);
		if (texto !== undefined && texto !== null) { x.textContent = texto; }
		if (classe) { x.className = classe; }
		return x;
	}
	function um(n, s, p) { return nf.format(n) + " " + (n === 1 ? s : p); }
	function estado(texto, mau) { $("estado").className = mau ? "estado mau" : "estado"; $("estado").lastChild.textContent = texto; }

	function lista(id, itens, rotulo, link) {
		var ol = $(id), maior = Math.max.apply(null, itens.map(function (x) { return x.n; }).concat(1));
		ol.textContent = "";
		if (!itens.length) { ol.appendChild(el("li", "Ninguém neste momento.", "vazio")); return; }
		itens.forEach(function (x) {
			var li = el("li"), l = el("div", null, "l"), nome = x.resto ? "Outros" : rotulo(x), a, t = el("div", null, "tr"), i = el("i");
			if (!x.resto && link && /^\/(?!\/)/.test(x.caminho)) {
				a = el("a", nome); a.href = x.caminho; a.target = "_blank"; a.rel = "noopener";
			} else { a = el("span", nome); }
			l.appendChild(a); l.appendChild(el("b", nf.format(x.n)));
			i.style.width = 100 * x.n / maior + "%";
			t.appendChild(i); li.appendChild(l); li.appendChild(t); ol.appendChild(li);
		});
	}
	function hora(i) {
		var p = dados.minuto.split(":"), m = (Number(p[0]) * 60 + Number(p[1]) - 29 + i + 1440) % 1440;
		return ("0" + Math.floor(m / 60)).slice(-2) + ":" + ("0" + m % 60).slice(-2);
	}
	function dica(i) {
		var b = $("barras"), c, g = $("graf").getBoundingClientRect(), r, x;
		if (marcada >= 0 && b.children[marcada]) { b.children[marcada].className = ""; }
		marcada = i;
		if (i < 0 || !dados) { $("dica").hidden = true; return; }
		c = b.children[i]; c.className = "on"; r = c.getBoundingClientRect();
		$("dica").textContent = hora(i) + ": " + um(dados.por_minuto[i], "visualização", "visualizações") + (i === 29 ? " (minuto em curso)" : "");
		$("dica").hidden = false;
		x = $("dica").offsetWidth / 2;
		$("dica").style.left = Math.max(x, Math.min(g.width - x, r.left - g.left + r.width / 2)) + "px";
	}
	function barras(s) {
		var b = $("barras"), t = $("tab"), maior = Math.max.apply(null, s.concat(1)), i, d, h, tr;
		b.textContent = ""; t.textContent = "";
		for (i = 0; i < s.length; i++) {
			d = el("div"); h = el("i"); h.style.height = s[i] ? Math.max(2, 100 * s[i] / maior) + "%" : "0"; d.appendChild(h); b.appendChild(d);
			tr = el("tr"); tr.appendChild(el("th", hora(i))); tr.appendChild(el("td", nf.format(s[i]))); t.appendChild(tr);
		}
		$("pico").textContent = (dados.antes ? nf.format(dados.antes) + " nos 30 min anteriores, " : "") + "pico: " + nf.format(Math.max.apply(null, s)) + " por minuto";
		b.setAttribute("aria-label", "Gráfico de barras dos últimos 30 minutos. Pico de " + um(Math.max.apply(null, s), "visualização", "visualizações") + " em um minuto. Use as setas para ler cada minuto.");
		$("x0").textContent = hora(0); $("x1").textContent = hora(15);
		if (marcada >= 0) { dica(marcada); }
	}
	function mostrar(d) {
		dados = d; ultima = d.hora;
		$("n").textContent = nf.format(d.pessoas);
		$("nl").textContent = (d.pessoas === 1 ? "pessoa no site" : "pessoas no site") + " " + PERIODO[d.janela];
		$("nv").textContent = nf.format(d.vistas);
		$("nvl").textContent = (d.vistas === 1 ? "visualização " : "visualizações ") + PERIODO[d.janela];
		d.periodos.forEach(function (x) {
			var b = document.querySelector('[data-j="' + x.min + '"]');
			b.querySelector("[data-p]").textContent = nf.format(x.pessoas); b.querySelector("[data-v]").textContent = nf.format(x.vistas);
		});
		document.title = nf.format(d.pessoas) + " ao vivo: Space Today";
		$("hv").textContent = nf.format(d.hoje.vistas); $("hp").textContent = nf.format(d.hoje.visitantes);
		barras(d.por_minuto);
		lista("paginas", d.paginas, function (x) { return x.titulo || FIXAS[x.caminho] || x.caminho || "Outra página"; }, true);
		lista("origens", d.origens, function (x) { return x.nome || CANAL[x.canal] || "Outra"; });
		lista("aparelhos", d.aparelhos, function (x) { return x.nome.charAt(0).toUpperCase() + x.nome.slice(1); });
		lista("paises", d.paises, function (x) {
			try { if (/^[A-Z]{2}$/.test(x.codigo) && paises) { return paises.of(x.codigo); } } catch (e) {}
			return x.codigo || "Não informado";
		});
		estado("Atualizado às " + d.hora);
	}
	function marcar(s) { clearTimeout(relogio); relogio = setTimeout(buscar, s * 1000); }
	function buscar() {
		var meu = ++pedido, corta = window.AbortController ? new AbortController() : null,
			prazo = setTimeout(function () { if (corta) { corta.abort(); } }, 12000);
		clearTimeout(relogio);
		if (document.hidden) { clearTimeout(prazo); return; }
		fetch("?dados=1&janela=" + janela, { credentials: "same-origin", cache: "no-store", signal: corta ? corta.signal : undefined }).then(function (r) {
			if (r.status === 401) { location.reload(); throw null; }
			if (!r.ok) { throw new Error(r.status); }
			return r.json();
		}).then(function (d) {
			clearTimeout(prazo);
			if (meu !== pedido) { return; }
			falhas = 0; mostrar(d); marcar(15);
		})["catch"](function (e) {
			clearTimeout(prazo);
			if (e === null || meu !== pedido) { return; }
			falhas++;
			estado((ultima ? "Sem atualizar desde " + ultima : "Não consegui ler os números") + ". Tentando de novo", true);
			marcar(Math.min(120, 15 * Math.pow(2, falhas - 1)));
		});
	}
	document.querySelectorAll("[data-j]").forEach(function (b, i, todos) {
		b.addEventListener("click", function () {
			janela = Number(b.getAttribute("data-j"));
			todos.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
			buscar();
		});
	});
	$("barras").addEventListener("pointermove", function (e) {
		var r = this.getBoundingClientRect();
		dica(Math.max(0, Math.min(29, Math.floor((e.clientX - r.left) / r.width * 30))));
	});
	$("barras").addEventListener("pointerleave", function () { dica(-1); });
	$("barras").addEventListener("blur", function () { dica(-1); });
	$("barras").addEventListener("keydown", function (e) {
		var p = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
		if (p) { e.preventDefault(); dica(Math.max(0, Math.min(29, (marcada < 0 ? 29 : marcada + p)))); }
	});
	window.addEventListener("resize", function () { dica(-1); });
	document.addEventListener("visibilitychange", function () { if (!document.hidden) { buscar(); } });
	buscar();
})();
</script>
<?php endif; ?>
</body>
</html>
