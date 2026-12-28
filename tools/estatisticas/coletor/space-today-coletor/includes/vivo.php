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
.fech{border-top:1px solid var(--linha);margin-top:48px;padding-top:36px;scroll-margin-top:12px}
.fech>h2{font-size:28px}.fech .quando{color:var(--tinta2);margin-top:4px}
.nota{color:var(--aviso);font-size:14px;margin-top:8px}
.ont{display:grid;grid-template-columns:1.5fr repeat(3,1fr);gap:24px;padding:28px 0;align-items:end}
.ont b{display:block;font-size:34px;line-height:1.1;font-variant-numeric:tabular-nums}.ont div:first-child b{font-size:clamp(52px,7vw,76px);line-height:.95;letter-spacing:-.03em}
.ont span{display:block;color:var(--tinta2);font-size:14px;margin-top:6px}
.var{color:var(--tinta2);font-size:14px;margin-top:8px}
.res{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:8px 0 40px}
.res article{background:var(--vidro);border:1px solid var(--linha);border-radius:12px;padding:20px}
.res h3,.gd h3{margin:0;font-size:18px;line-height:1.3}.res b{display:block;font-size:38px;line-height:1.1;margin-top:14px;font-variant-numeric:tabular-nums}
.res p{color:var(--tinta2);font-size:14px;margin-top:4px}
.gd{position:relative}.gd .cab{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px 20px;margin-bottom:10px}
.modo{display:flex;gap:8px}.modo [aria-pressed=true]{background:#fff;border-color:#fff;color:var(--fundo);text-shadow:none}
.bd{display:flex;gap:2px;height:230px;border-bottom:1px solid var(--linha);padding-top:26px}
.bd div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}
.bd i{display:block;width:100%;max-width:56px;background:var(--serie);border-radius:4px 4px 0 0}
.bd em{font-style:normal;font-size:13px;line-height:20px;white-space:nowrap}
.bd .meio i{background:repeating-linear-gradient(135deg,var(--serie) 0 5px,rgba(51,140,237,.45) 5px 10px)}
.bd div:hover i,.bd div.on i{background:#8fc2f8}
.xd{display:flex;gap:2px;color:var(--tinta2);font-size:13px;margin-top:6px}.xd span{flex:1;display:flex;justify-content:center;white-space:nowrap}.aperta .xd span:first-child{justify-content:flex-start}.aperta .xd span:last-child{justify-content:flex-end}.aperta .bd div:first-child em{align-self:flex-start}.aperta .bd div:last-child em{align-self:flex-end}
.gd .leg{color:var(--tinta2);font-size:14px;margin-top:12px}
details{margin-top:12px}summary{cursor:pointer;color:var(--tinta2);font-size:14px;min-height:32px}
.rol{overflow-x:auto}.rol table{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums}
.rol th,.rol td{text-align:right;padding:8px 0 8px 16px;border-top:1px solid var(--linha);font-weight:400}.rol th:first-child{text-align:left;padding-left:0}.rol thead th{color:var(--tinta2);border:0}
a.simples{display:flex;align-items:center;color:inherit;text-decoration:none}
@media(max-width:800px){.res{grid-template-columns:1fr}.ont{grid-template-columns:repeat(3,1fr);gap:20px 14px}.ont div:first-child{grid-column:1/-1}.ont b{font-size:24px}.bd{height:190px}header a.simples{margin-left:auto}header form{margin-left:0!important}.topo,.listas{grid-template-columns:1fr}.eixo{padding-inline:18px}.fatos b{font-size:24px}.fatos div,.fatos div+div{padding:16px 10px 16px 0}.fatos div+div{padding-left:12px}.barras{height:130px}header form{margin-left:auto}header h1{width:100%}.per{grid-template-columns:1fr}.per button{display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:12px;align-items:end;padding:12px 14px}.per span{align-self:center}.per b{font-size:20px;margin:0}}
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
	<a class="simples" href="#fechados">Dias fechados</a>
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
<section class="fech" id="fechados" aria-labelledby="ft">
	<h2 id="ft">Dias fechados</h2>
	<p class="quando" id="fq">Carregando</p>
	<p class="nota" id="fn" hidden></p>
	<div id="fc" hidden>
		<div class="ont">
			<div><b id="fv"></b><span>visualizações</span><p class="var" id="fd"></p></div>
			<div><b id="fp"></b><span>visitantes</span></div>
			<div><b id="fs"></b><span>visitas</span></div>
			<div><b id="fm"></b><span>tempo médio por página</span></div>
		</div>
		<div class="res"><article id="rs"></article><article id="rm"></article></div>
		<div class="gd" id="gd">
			<div class="cab"><h3 id="gt"></h3><div class="modo" role="group" aria-label="Agrupar por">
				<button type="button" class="simples" data-m="dias" aria-pressed="true">Dia</button>
				<button type="button" class="simples" data-m="semanas" aria-pressed="false">Semana</button>
				<button type="button" class="simples" data-m="meses" aria-pressed="false">Mês</button>
			</div></div>
			<div class="bd" id="bd" role="img" tabindex="0"></div>
			<div class="xd" id="xd" aria-hidden="true"></div>
			<div class="dica" id="dd" hidden></div>
			<p class="leg" id="gl"></p>
			<details><summary>Ver em tabela</summary><div class="rol"><table><thead id="th"></thead><tbody id="tb"></tbody></table></div></details>
		</div>
		<div class="listas">
			<section><h2 id="fpt">Mais vistas do dia</h2><ol id="fpag"></ol></section>
			<section><h2>De onde vieram as visualizações</h2><ol id="fcan"></ol></section>
		</div>
	</div>
</section>
</main>
<footer>A parte ao vivo se atualiza sozinha a cada 15 segundos enquanto está aberta. Conta quem abriu uma página ou deu sinal de leitura no período escolhido, cada pessoa na última página em que esteve. Quem começou a ler antes do período conta como pessoa, mas não soma visualização nova. A contagem de pessoas recomeça à meia-noite: quem veio antes e depois dela conta duas vezes. Robôs, a equipe do site e quem pediu para não ser contado ficam de fora. Os dias fechados mudam uma vez por dia, de madrugada, e nunca incluem o dia de hoje. Como a contagem de pessoas recomeça à meia-noite, semana e mês mostram a média de visitantes por dia.</footer>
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

	function lista(id, itens, rotulo, link, nada) {
		var ol = $(id), maior = Math.max.apply(null, itens.map(function (x) { return x.n; }).concat(1));
		ol.textContent = "";
		if (!itens.length) { ol.appendChild(el("li", nada || "Ninguém neste momento.", "vazio")); return; }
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
		if (Date.now() - lidos > 600000) { fechados(); }
	}

	/* ---------- Dias fechados ---------- */
	var lidos = 0, F = null, modo = "dias", sobre = -1, SEM = ["dom", "seg", "ter", "qua", "qui", "sex", "sáb"],
		SEMANA = ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"],
		MES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"];
	function data(s) { var p = s.split("-"); return { a: p[0], m: Number(p[1]), d: Number(p[2]), s: new Date(Date.UTC(p[0], p[1] - 1, p[2])).getUTCDay() }; }
	function curta(s) { var x = data(s); return x.d + "/" + x.m; }
	function longa(s) { var x = data(s); return SEMANA[x.s] + ", " + x.d + " de " + MES[x.m - 1]; }
	function nome(x, m) {
		var a = data(x.de), b = data(x.ate);
		if (m === "dias") { return SEM[a.s] + ", " + curta(x.de); }
		if (m === "semanas") { return curta(x.de) + " a " + curta(x.ate); }
		return MES[a.m - 1] + " de " + b.a;
	}
	function varia(n, base) {
		var p;
		if (!base || n === null) { return ""; }
		p = Math.round(100 * (n - base) / base);
		return p === 0 ? "igual" : (p > 0 ? "▲ " : "▼ ") + nf.format(Math.abs(p)) + "% " + (p > 0 ? "acima" : "abaixo");
	}
	function tempo(s) { return s === null ? "sem dado" : s < 60 ? s + " s" : Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2) + " min"; }
	function andamento(x) { return (x.aberto ? "em andamento, " + um(x.dias, "dia fechado", "dias fechados") : "") + (x.parcial ? (x.aberto ? "; " : "") + "contagem desde " + curta(F.inicio) : ""); }

	function cartao(id, x, m) {
		var c = $(id), v, s = m === "semanas" ? "semana anterior" : "mês anterior";
		c.textContent = "";
		c.appendChild(el("h3", m === "semanas" ? "Semana de " + nome(x, m) : "Mês de " + nome(x, m)));
		if (andamento(x)) { c.appendChild(el("p", andamento(x).replace(/^./, function (l) { return l.toUpperCase(); }))); }
		c.appendChild(el("b", nf.format(x.vistas)));
		c.appendChild(el("p", x.vistas === 1 ? "visualização" : "visualizações"));
		if (x.vistas_dia !== null) { c.appendChild(el("p", "Média por dia: " + um(x.vistas_dia, "visualização", "visualizações") + " e " + um(x.visitantes_dia, "visitante", "visitantes"))); }
		if (x.dias > 1) { c.appendChild(el("p", "Melhor dia: " + longa(x.melhor.dia) + ", " + nf.format(x.melhor.vistas))); }
		v = varia(x.vistas_dia, x.antes_dia);
		if (v) { c.appendChild(el("p", v + (v === "igual" ? " à " : " da ") + "média diária " + (x.aberto ? "dos mesmos dias " : "") + (m === "semanas" ? "da " : "do ") + s)); }
	}
	function sobreBarra(i) {
		var b = $("bd"), x = F && F[modo][i], g, r, w;
		if (sobre >= 0 && b.children[sobre]) { b.children[sobre].classList.remove("on"); }
		sobre = x ? i : -1;
		if (!x) { $("dd").hidden = true; return; }
		b.children[i].classList.add("on");
		$("dd").textContent = nome(x, modo) + ": " + um(x.vistas, "visualização", "visualizações") + (modo === "dias" ? ", " + um(x.visitantes, "visitante", "visitantes") : "") + (andamento(x) ? " (" + andamento(x) + ")" : "");
		$("dd").hidden = false;
		g = $("gd").getBoundingClientRect(); r = b.children[i].getBoundingClientRect(); w = $("dd").offsetWidth / 2;
		$("dd").style.left = Math.max(w, Math.min(g.width - w, r.left - g.left + r.width / 2)) + "px";
		$("dd").style.top = b.offsetTop - 6 + "px";
	}
	function linha(tag, celulas) {
		var tr = el("tr");
		celulas.forEach(function (c, i) { var x = el(tag === "th" || !i ? "th" : "td", c); if (tag === "th" || !i) { x.scope = tag === "th" ? "col" : "row"; } tr.appendChild(x); });
		return tr;
	}
	function grafico() {
		var s = F[modo], b = $("bd"), x = $("xd"), lugares = Math.max(s.length, modo === "dias" ? 14 : 6),
			maior = Math.max.apply(null, s.map(function (d) { return d.vistas; }).concat(1)), largo = b.clientWidth / lugares,
			passo = Math.max(1, Math.ceil(46 / largo)), rotulos = largo >= 50, i, d, h, r, a;
		sobreBarra(-1);
		$("gd").classList.toggle("aperta", largo < 50);
		b.textContent = ""; x.textContent = ""; $("th").textContent = ""; $("tb").textContent = "";
		$("gt").textContent = { dias: "Visualizações por dia", semanas: "Visualizações por semana", meses: "Visualizações por mês" }[modo];
		$("th").appendChild(linha("th", ["Período", "Visualizações", modo === "dias" ? "Visitantes" : "Visitantes por dia", "Observação"]));
		for (i = 0; i < lugares; i++) {
			d = el("div"); r = el("span");
			if (s[i]) {
				if (rotulos || s[i].vistas === maior) { d.appendChild(el("em", nf.format(s[i].vistas))); }
				h = el("i"); h.style.height = s[i].vistas ? Math.max(1, 86 * s[i].vistas / maior) + "%" : "0"; d.appendChild(h);
				if (s[i].aberto || s[i].parcial) { d.className = "meio"; }
				a = data(s[i].de);
				if ((s.length - 1 - i) % passo === 0) { r.textContent = modo === "dias" ? curta(s[i].de) : modo === "semanas" ? (largo < 90 ? curta(s[i].de) : nome(s[i], modo)) : MES[a.m - 1].slice(0, 3) + "/" + a.a.slice(2); }
				a = modo === "dias" ? s[i].visitantes : s[i].visitantes_dia;
				$("tb").insertBefore(linha("td", [nome(s[i], modo), nf.format(s[i].vistas), a === null ? "sem dado" : nf.format(a), andamento(s[i])]), $("tb").firstChild);
			}
			b.appendChild(d); x.appendChild(r);
		}
		$("gl").textContent = (s.some(function (d) { return d.aberto || d.parcial; }) ? "Barra listrada: período medido só em parte. " : "") + (F.dias.length < 14 && modo === "dias" ? "O gráfico ganha uma barra a cada dia que fecha." : "");
		b.setAttribute("aria-label", $("gt").textContent + ". Use as setas para ler cada barra; os valores também estão na tabela abaixo.");
	}
	function pintar() {
		var d = F.dia, a = [], v;
		if (!F.fim) { $("fq").textContent = "O primeiro dia ainda não fechou. Os números aparecem aqui de madrugada."; $("fc").hidden = true; return; }
		$("fc").hidden = false;
		$("ft").textContent = F.eh_ontem ? "Ontem, dia fechado" : "Último dia fechado";
		$("fq").textContent = longa(F.fim) + " de " + data(F.fim).a;
		$("fn").hidden = F.fim !== F.inicio;
		$("fn").textContent = "Foi o primeiro dia de contagem, medido só em parte.";
		$("fv").textContent = nf.format(d.vistas); $("fp").textContent = nf.format(d.visitantes); $("fs").textContent = nf.format(d.sessoes); $("fm").textContent = tempo(d.tempo_s);
		v = varia(d.vistas, d.vespera); if (v) { a.push(v + (v === "igual" ? " à véspera" : " da véspera")); }
		v = varia(d.vistas, d.semana); if (v) { a.push(v + (v === "igual" ? " ao" : " do") + " mesmo dia da semana passada"); }
		$("fd").textContent = a.join("; ");
		cartao("rs", F.semanas[F.semanas.length - 1], "semanas");
		cartao("rm", F.meses[F.meses.length - 1], "meses");
		lista("fpag", d.paginas, function (x) { return x.titulo || FIXAS[x.caminho] || x.caminho || "Outra página"; }, true, "Nenhuma página com 5 visitantes ou mais.");
		lista("fcan", d.canais, function (x) { return CANAL[x.canal] || "Outra"; }, false, "Sem visitas.");
		grafico();
	}
	function fechados() {
		lidos = Date.now();
		fetch("?dados=dias", { credentials: "same-origin", cache: "no-store" }).then(function (r) {
			if (!r.ok) { throw new Error(r.status); }
			return r.json();
		}).then(function (d) {
			var igual = JSON.stringify(d) === JSON.stringify(F);
			F = d; if (!igual) { pintar(); }
		})["catch"](function () {
			lidos = Date.now() - 540000;
			if (!F) { $("fq").textContent = "Não consegui ler os dias fechados. Tento de novo em um minuto."; }
		});
	}
	document.querySelectorAll("[data-m]").forEach(function (b, i, todos) {
		b.addEventListener("click", function () {
			modo = b.getAttribute("data-m");
			todos.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
			grafico();
		});
	});
	$("bd").addEventListener("pointermove", function (e) {
		var r = this.getBoundingClientRect();
		sobreBarra(Math.floor((e.clientX - r.left) / r.width * this.children.length));
	});
	$("bd").addEventListener("pointerleave", function () { sobreBarra(-1); });
	$("bd").addEventListener("blur", function () { sobreBarra(-1); });
	$("bd").addEventListener("keydown", function (e) {
		var p = { ArrowLeft: -1, ArrowRight: 1 }[e.key], u = F ? F[modo].length - 1 : 0;
		if (p) { e.preventDefault(); sobreBarra(Math.max(0, Math.min(u, sobre < 0 ? u : sobre + p))); }
	});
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
	window.addEventListener("resize", function () { dica(-1); if (F && F.fim) { grafico(); } });
	document.addEventListener("visibilitychange", function () { if (!document.hidden) { buscar(); } });
	buscar();
})();
</script>
<?php endif; ?>
</body>
</html>
