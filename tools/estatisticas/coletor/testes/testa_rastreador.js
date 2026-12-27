/* Teste do r.js num navegador de verdade (Playwright), contra servidor.php.
 * Uso: STC_BD_SOCKET=/caminho/mysqld.sock node testa_rastreador.js */
"use strict";
const { chromium } = require("playwright");
const { spawn, execFileSync } = require("child_process");
const path = require("path");

const UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36";
const espera = ms => new Promise(r => setTimeout(r, ms));
let falhas = 0, feitos = 0;
function confere(nome, obtido, esperado) {
	feitos++;
	if (JSON.stringify(obtido) !== JSON.stringify(esperado)) {
		falhas++;
		console.log(`FALHA  ${nome}\n       obtido:   ${JSON.stringify(obtido)}\n       esperado: ${JSON.stringify(esperado)}`);
	}
}
function php(codigo, manter = true) {
	const env = { ...process.env };
	if (manter) { env.STC_MANTER = "1"; } else { delete env.STC_MANTER; }
	return execFileSync("php", ["-r", `require '${path.join(__dirname, "wp-falso.php")}'; ${codigo}`], { env }).toString();
}
const linhas = sql => JSON.parse(php(`echo json_encode($wpdb->get_results("${sql}"));`));
const vistas = () => linhas("SELECT LOWER(HEX(v.pvid)) id,d.valor pag,v.entrada,v.canal,v.engaj,v.rol FROM wp_stc_vistas v JOIN wp_stc_dic d ON d.id=v.pag ORDER BY v.id");
const eventos = () => linhas("SELECT e.tipo,e.conv,COALESCE(d.valor,'') alvo FROM wp_stc_eventos e LEFT JOIN wp_stc_dic d ON d.id=e.alvo AND e.alvo>0 ORDER BY e.tipo,e.conv,e.id");

async function servir(porta, extra = {}) {
	const casa = `http://127.0.0.1:${porta}`;
	const p = spawn("php", ["-S", `127.0.0.1:${porta}`, path.join(__dirname, "servidor.php")], {
		env: { ...process.env, STC_MANTER: "1", STC_AMBIENTE: "local", STC_CASA: casa, PHP_CLI_SERVER_WORKERS: "4", ...extra }, stdio: "ignore", detached: true
	});
	await espera(1500);
	return { casa, parar: () => { try { process.kill(-p.pid); } catch (e) { /* já saiu */ } } };
}
const zerar = () => php("STC_Banco::instalar();", false);

(async () => {
	// Pela linha de comando, e não pelo contexto: o beacon enviado ao sair usaria o agente original, "Headless".
	const nav = await chromium.launch({ args: ["--user-agent=" + UA], ...(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {}) });
	const abrir = async (init) => {
		const c = await nav.newContext();
		await c.addInitScript(() => Object.defineProperty(Navigator.prototype, "webdriver", { get: () => false }));
		if (init) { await c.addInitScript(init); }
		return { c, p: await c.newPage() };
	};
	zerar();
	let s = await servir(8099);
	try {
		/* Leitura, rolagem, cliques e navegação interna */
		let { c, p } = await abrir();
		const erros = [];
		p.on("pageerror", e => erros.push(e.message));
		await p.goto(s.casa + "/materia/?utm_source=youtube&utm_medium=descricao&utm_campaign=live");
		await espera(2500);
		await p.mouse.wheel(0, 9000);
		await espera(600);
		await p.evaluate(() => document.querySelector("#saida").addEventListener("click", e => e.preventDefault()));
		await p.evaluate(() => { document.querySelector("#saida span").click(); document.querySelector("#saida span").click(); document.querySelector("#assinar").click(); });
		await p.evaluate(() => document.querySelector("#interno").click());
		await p.waitForURL("**/outra/");
		await espera(800);
		let v = vistas();
		confere("duas visualizações, uma sessão", v.map(x => [x.pag, x.entrada, x.canal]), [["/materia/", "1", "3"], ["/outra/", "0", "3"]]);
		confere("tempo e rolagem ao sair", [v[0].engaj >= 2 && v[0].engaj <= 6, v[0].rol, v[1].engaj], [true, "100", null]);
		confere("eventos sem repetição", eventos(), [
			{ tipo: "1", conv: "2", alvo: "" }, { tipo: "1", conv: "4", alvo: "" }, { tipo: "2", conv: "0", alvo: "localhost/loja/item" }]);
		confere("sem cookie nem gravação local", [await c.cookies(), await p.evaluate(() => localStorage.length + sessionStorage.length)], [[], 0]);

		/* Busca e 404 */
		await p.goto(s.casa + "/?s=cometa+halley"); await espera(400);
		await p.goto(s.casa + "/perdida/"); await espera(400);
		confere("busca e 404", eventos().filter(e => e.tipo > 2), [{ tipo: "3", conv: "0", alvo: "cometa halley" }, { tipo: "4", conv: "0", alvo: "/perdida/" }]);

		/* Oposição pelo link */
		let n = vistas().length;
		await p.goto(s.casa + "/materia/"); await espera(400);
		await p.click("[data-stc-fora]");
		confere("link muda o texto", await p.textContent("[data-stc-fora]"), "Suas visitas não são contadas. Voltar a contar");
		await p.goto(s.casa + "/outra/"); await espera(400);
		confere("depois do link não conta", vistas().length, n + 1);
		confere("nem pulso", vistas()[n].engaj, null);
		await p.click("[data-stc-fora]");
		await p.goto(s.casa + "/outra/"); await espera(400);
		confere("pode voltar a contar", vistas().length, n + 2);
		confere("nenhum erro na página", erros, []);
		await c.close();

		/* Sinais de privacidade e automação */
		n = vistas().length;
		for (const [nome, init] of [
			["GPC", () => Object.defineProperty(Navigator.prototype, "globalPrivacyControl", { get: () => true })],
			["DNT", () => Object.defineProperty(Navigator.prototype, "doNotTrack", { get: () => "1" })],
			["webdriver", () => Object.defineProperty(Navigator.prototype, "webdriver", { get: () => true })]]) {
			({ c, p } = await abrir(init));
			await p.goto(s.casa + "/materia/"); await espera(400);
			await c.close();
			confere(nome + " não conta", vistas().length, n);
		}

		/* Página de cache aberta por editor */
		({ c, p } = await abrir());
		await p.goto(s.casa + "/materia/"); await espera(400);
		const html = await p.content();
		n = vistas().length;
		await c.addCookies([{ name: "editor_falso", value: "1", url: s.casa }]);
		await p.route("**/cache/", r => r.fulfill({ contentType: "text/html", body: html }));
		await p.goto(s.casa + "/cache/"); await espera(500);
		confere("editor em página de cache", vistas().length, n);
		await c.close();
	} finally { s.parar(); }

	/* REST fechada: reserva por admin-ajax, sem duplicar */
	zerar();
	s = await servir(8098, { STC_REST_FECHADA: "1" });
	try {
		const { c, p } = await abrir();
		await p.goto(s.casa + "/materia/"); await espera(1200);
		await p.goto(s.casa + "/outra/"); await espera(800);
		const v = vistas();
		confere("reserva", [v.length, v[0].engaj !== null], [2, true]);
		await c.close();
	} finally { s.parar(); }

	await nav.close();
	console.log(falhas ? `${falhas} de ${feitos} conferências falharam.` : `Tudo certo: ${feitos} conferências no navegador.`);
	process.exit(falhas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
