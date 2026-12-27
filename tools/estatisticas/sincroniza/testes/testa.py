#!/usr/bin/env python3
"""Critérios de aceite C (SPEC, seção 13), contra um servidor falso local.  Uso: python3 testa.py"""

import contextlib
import copy
import http.server
import io
import json
import os
import pathlib
import sys
import tempfile
import threading
import unittest

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import sincroniza as s  # noqa: E402

CHAVE = "c0ffee" * 10 + "abcd"
RESUMO = json.loads((AQUI / "7d.json").read_text("utf-8"))
ESTADO = json.loads((AQUI / "estado.json").read_text("utf-8"))
for _k in ("ok", "sincronizado_em", "tentativa_em", "intervalo_min", "erro"):
    del ESTADO[_k]


class Falso(http.server.BaseHTTPRequestHandler):
    respostas = {}
    pedidos = []

    def do_GET(self):
        nome = self.path.split("periodo=")[-1] if "periodo=" in self.path else "estado"
        Falso.pedidos.append((self.path, dict(self.headers)))
        r = Falso.respostas.get(nome) or Falso.respostas.get("*")
        if isinstance(r, list):
            r = r.pop(0) if len(r) > 1 else r[0]
        if r is None:
            dado = copy.deepcopy(ESTADO if nome == "estado" else RESUMO)
            if nome == "estado":
                dado["site"]["url"] = f"http://127.0.0.1:{self.server.server_port}"
            else:
                dado["periodo"] = nome
            mexe = Falso.respostas.get("mexe")
            if mexe:
                mexe(nome, dado)
            r = (200, {"X-Spacetoday-Coletor": "1", "Content-Type": "application/json"}, json.dumps(dado))
        status, cab, corpo = r
        corpo = corpo.encode("utf-8")
        self.send_response(status)
        for k, v in cab.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        with contextlib.suppress(OSError):
            self.wfile.write(corpo)

    def log_message(self, *_):
        pass


class Testes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        s.ESPERA = 0
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Falso)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.site = f"http://127.0.0.1:{cls.srv.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def setUp(self):
        Falso.respostas, Falso.pedidos = {}, []
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.pasta = pathlib.Path(t.name)
        os.environ["SPACETODAY_TOKEN_TESTE"] = CHAVE
        self.addCleanup(os.environ.pop, "SPACETODAY_TOKEN_TESTE", None)

    def roda(self, *mais, site=None, **respostas):
        Falso.respostas = {"*" if k == "_" else k: v for k, v in respostas.items()}
        fora, erro = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(fora), contextlib.redirect_stderr(erro):
            try:
                codigo = s.main(["--site", site or self.site, "--saida", str(self.pasta), *mais])
            except SystemExit as e:
                codigo = e.code
        tudo = fora.getvalue() + erro.getvalue() + "".join(a.read_text("utf-8") for a in self.pasta.glob("*"))
        self.assertNotIn(CHAVE, tudo)
        self.assertFalse(list(self.pasta.glob("*.tmp")))
        return codigo, fora.getvalue().strip()

    def doc(self, nome):
        return json.loads((self.pasta / f"painel__{nome}.json").read_text("utf-8"))

    def manifesto(self):
        return json.loads((self.pasta / "manifesto.json").read_text("utf-8"))

    def test_sucesso(self):
        codigo, linha = self.roda()
        self.assertEqual(codigo, 0)
        self.assertRegex(linha, r"^ok 6 documentos \d+ KB$")
        self.assertEqual(self.doc("7d"), RESUMO)
        m = self.manifesto()
        self.assertEqual([d["caminho"] for d in m["documentos"]], ["painel/" + n for n in s.DOCUMENTOS])
        self.assertTrue(m["ok"] and all(d["op"] == "set" and d["ifVersion"] is None for d in m["documentos"]))
        e = self.doc("estado")
        self.assertTrue(e["ok"])
        self.assertEqual(list(e), ["esquema", "ok", "sincronizado_em", "tentativa_em", "intervalo_min", "erro", "site", "coletor", "regras"])
        self.assertTrue(all(CHAVE not in p and c["X-Spacetoday-Token"] == CHAVE for p, c in Falso.pedidos))
        self.assertEqual(len(Falso.pedidos), 6)

    def test_codigos_de_falha(self):
        plugin = {"X-Spacetoday-Coletor": "1", "Content-Type": "application/json"}
        js = {"Content-Type": "application/json"}
        html = {"Content-Type": "text/html"}
        casos = [
            (3, "chave_recusada", (401, plugin, '{"code":"stc_chave"}')),
            (4, "barrado", (401, js, "{}")),
            (4, "barrado", (403, html, "<html>")),
            (4, "barrado", (406, {}, "")),
            (4, "barrado", (429, {}, "")),
            (4, "barrado", (503, {}, "")),
            (4, "barrado", (200, html, "<!doctype html><title>Um momento</title>")),
            (4, "barrado", (200, {"cf-mitigated": "challenge"}, "{}")),
            (5, "plugin_ausente", (404, js, '{"code":"rest_no_route"}')),
            (6, "rede", (500, plugin, '{"code":"stc_erro"}')),
            (6, "rede", (502, {}, "")),
            (7, "resposta_invalida", (200, plugin, "{")),
            (7, "resposta_invalida", (200, plugin, '{"esquema":NaN}')),
            (7, "resposta_invalida", (200, plugin, "[" * 100000)),
            (7, "resposta_invalida", (403, plugin, '{"code":"stc_https"}')),
            (8, "redirecionado", (301, {"Location": "https://www.outro.test/x?segredo=1"}, "")),
            (9, "grande_demais", (200, plugin, " " * 300000)),
            (10, "host_nao_liberado", (403, {}, "request blocked: no rule allows host")),
        ]
        for saida, codigo, resposta in casos:
            with self.subTest(codigo=codigo, status=resposta[0]):
                obtido, linha = self.roda(_=resposta)
                self.assertEqual(obtido, saida)
                self.assertTrue(linha.startswith(f"falha {codigo}: "), linha)
                self.assertNotIn("segredo", linha)
                self.assertEqual(sorted(a.name for a in self.pasta.iterdir()), ["manifesto.json", "painel__estado.json"])
                m = self.manifesto()
                self.assertFalse(m["ok"])
                self.assertEqual([(d["caminho"], d["op"]) for d in m["documentos"]], [("painel/estado", "merge")])
                self.assertEqual(sorted(self.doc("estado")), ["erro", "esquema", "intervalo_min", "ok", "tentativa_em"])

    def test_rede_fechada_e_tunel_recusado(self):
        self.assertEqual(self.roda(site="http://127.0.0.1:1")[0], 6)

        class Recusa(http.server.BaseHTTPRequestHandler):
            def do_CONNECT(self):
                self.send_error(403)

            def log_message(self, *_):
                pass

        proxy = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Recusa)
        threading.Thread(target=proxy.serve_forever, daemon=True).start()
        antes = {k: os.environ.pop(k, None) for k in ("HTTPS_PROXY", "https_proxy", "no_proxy", "NO_PROXY")}
        os.environ["https_proxy"] = f"http://127.0.0.1:{proxy.server_port}"
        try:
            self.assertEqual(self.roda(site="https://exemplo.invalid")[0], 10)
        finally:
            del os.environ["https_proxy"]
            os.environ.update({k: v for k, v in antes.items() if v is not None})
            proxy.shutdown()
            proxy.server_close()

    def test_nova_tentativa_unica(self):
        bom = json.dumps({**ESTADO, "site": {**ESTADO["site"], "url": self.site}})
        self.assertEqual(self.roda(estado=[(503, {}, ""), (200, {}, bom)])[0], 0)
        Falso.pedidos = []
        self.roda(_=(503, {}, ""))
        self.assertEqual(len(Falso.pedidos), 2)
        Falso.pedidos = []
        self.roda(_=(403, {}, ""))
        self.assertEqual(len(Falso.pedidos), 1)

    def test_tudo_ou_nada(self):
        self.assertEqual(self.roda()[0], 0)
        self.assertEqual(self.roda(**{"12m": (500, {}, "")})[0], 6)
        self.assertFalse((self.pasta / "painel__7d.json").exists())

    def test_limpeza(self):
        def mexe(nome, d):
            if nome == "7d":
                d["extra"] = d["paginas"][0]["extra"] = "x"
                d["paginas"][0]["titulo"] = "fale com ana@ex.com.br"
                d["paginas"][1]["titulo"] = "a\u0000b\u202e" + "c" * 300
                d["saidas"] = [{"destino": "youtube.com/@canal.br", "n": 9}] * 900
        self.assertEqual(self.roda(mexe=mexe)[0], 0)
        d = self.doc("7d")
        self.assertNotIn("extra", d)
        self.assertNotIn("extra", d["paginas"][0])
        self.assertEqual(d["paginas"][0]["titulo"], "(oculto)")
        self.assertEqual(len(d["paginas"][1]["titulo"]), 120)
        self.assertTrue(d["paginas"][1]["titulo"].startswith("a b"))
        self.assertEqual((len(d["saidas"]), d["saidas"][0]["destino"]), (20, "youtube.com/@canal.br"))

    def test_recusas(self):
        def por(caminho, valor):
            def mexe(nome, d):
                if nome == "7d":
                    for k in caminho[:-1]:
                        d = d[k]
                    if valor is KeyError:
                        del d[caminho[-1]]
                    else:
                        d[caminho[-1]] = valor
            return mexe
        for caminho, valor in [
            (("esquema",), 2), (("periodo",), "28d"), (("totais", "vistas"), -1), (("totais", "vistas"), "9"),
            (("totais", "vistas"), True), (("totais", "vistas"), 1.5), (("totais", "rejeicao"), 1.2),
            (("totais",), KeyError), (("serie", "vistas"), [1]), (("calor",), [[0] * 24] * 6),
            (("calor", 0), [0] * 23), (("fim",), "2026-13-01"), (("canais", 0, "canal"), "outro"),
        ]:
            with self.subTest(caminho=caminho, valor=str(valor)):
                self.assertEqual(self.roda(mexe=por(caminho, valor))[0], 7)

        def outro(nome, d):
            if nome == "estado":
                d["site"]["url"] = "https://mau.test"
        self.assertEqual(self.roda(mexe=outro)[0], 7)

    def test_formas_do_hoje_e_do_vazio(self):
        def mexe(nome, d):
            if nome == "hoje":
                n = [None] * 24
                d["serie"] = {"unidade": "hora", "rotulos": [f"{h:02d}" for h in range(24)], "vistas": n, "visitantes": n, "sessoes": n, "conversoes": None, "vistas_ant": n}
                d["calor"], d["anterior"]["ate"] = None, "07:02"
            elif nome != "estado":
                d.update(dias_com_dado=0, totais=None, totais_ant=None, anterior=None, calor=None, paginas=[])
                d["serie"] = {"unidade": "dia", "rotulos": [], "vistas": [], "visitantes": [], "sessoes": [], "conversoes": [], "vistas_ant": None}
        self.assertEqual(self.roda(mexe=mexe)[0], 0)

    def test_tamanho(self):
        grande = {"paginas": 40, "origens": 30, "utm": 20, "saidas": 20, "categorias": 20, "autores": 10, "canais": 9,
                  "paises": 20, "buscas": 20, "nao_encontradas": 20, "regras": 24, "navegadores": 8}

        # Listas cheias, com os limites de texto do coletor e nomes de até 60 letras. Os cortes vêm aos
        # poucos, começando pelos períodos longos; mesmo com 3 bytes por letra o painel ainda recebe números.
        limite = {"origens": 100, "utm": 60, "buscas": 80, "regras": 80, "categorias": 60, "autores": 60, "navegadores": 22}

        def encher(letra):
            def mexe(nome, d):
                if nome == "estado":
                    return
                for campo, n in grande.items():
                    item = d[campo][0]
                    for k, v in item.items():
                        if isinstance(v, str) and k not in ("canal", "publicado", "tipo", "modo", "codigo"):
                            item[k] = letra * limite.get(campo, 200)
                    d[campo] = [item] * n
            return mexe
        self.assertEqual(self.roda(mexe=encher("a"))[0], 0)
        self.assertLessEqual(self.manifesto()["total_bytes"], s.MAX_TOTAL)
        self.assertGreaterEqual(len(self.doc("7d")["paginas"]), len(self.doc("12m")["paginas"]))
        self.assertGreaterEqual(len(self.doc("12m")["paginas"]), 15)
        self.assertEqual(self.roda(mexe=encher("\u4e2d"))[0], 0)
        self.assertLessEqual(self.manifesto()["total_bytes"], s.MAX_TOTAL)
        self.assertGreaterEqual(len(self.doc("12m")["paginas"]), 10)

    def test_versoes(self):
        linhas = self.pasta.parent / (self.pasta.name + "-v")
        self.addCleanup(linhas.unlink)
        itens = [{"id": n, "data": {"regras": [{"id": 101}], "x": "}{"}, "version": i + 7} for i, n in enumerate(s.DOCUMENTOS)]
        for conteudo in (
            json.dumps({"count": 6, "documents": itens}, indent=1),
            '{"count":6,"nextCursor":null}\n<untrusted-document-ab {x>\n' + "\n".join(map(json.dumps, itens)) + "\n</untrusted>\nlembrete {",
        ):
            linhas.write_text(conteudo, "utf-8")
            self.assertEqual(self.roda("--versoes", str(linhas))[0], 0)
            self.assertEqual([d["ifVersion"] for d in self.manifesto()["documentos"]], [7, 8, 9, 10, 11, 12])
        self.roda("--versoes", str(linhas), _=(403, {}, ""))
        self.assertEqual(self.manifesto()["documentos"][0]["ifVersion"], 7)

    def test_uso_incorreto(self):
        for site in ("http://exemplo.test", "exemplo.test", "https://a:b@exemplo.test", "https://exemplo.test/?a=1", "ftp://x"):
            self.assertEqual(self.roda(site=site)[0], 2)
        self.assertEqual(self.roda("--intervalo", "0")[0], 2)
        self.assertEqual(self.roda("--versoes", "/nao/existe")[0], 2)
        self.assertFalse((self.pasta / "manifesto.json").exists())


if __name__ == "__main__":
    unittest.main()
