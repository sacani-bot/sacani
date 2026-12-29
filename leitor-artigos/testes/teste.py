#!/usr/bin/env python3
"""Testes sem IA e sem custo: python testes/teste.py (dentro de leitor-artigos, com o .venv)."""
import json, os, sys, tempfile, threading, time, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
os.environ["LEITOR_DADOS"] = tempfile.mkdtemp(prefix="leitor-teste-")

import pymupdf
from PIL import Image

from leitor import claude, conexao, config, etapas, exporta, navegador, pdf, projeto, prompts, slides, unica
from leitor.projeto import grava_json, le_json

FRASE = "We detect a clear signal with a mass of twelve kilo-\ngrams and a period of three days in the archive"


def pdf_teste():
    d = pymupdf.open()
    p = d.new_page()
    p.insert_text((60, 100), FRASE + "\nThe uncertainty remains large because only four events were observed so far.\n" + "\n".join(["Filler sentence about the instrument and data."] * 12), fontsize=11)
    p.draw_rect(pymupdf.Rect(80, 400, 400, 600), fill=(.2, .4, .8))
    p.insert_text((80, 630), "Figure 1. A blue box.", fontsize=9)
    d.new_page().insert_text((60, 100), "Second page text about conclusions and future work on the topic. " * 1, fontsize=11)
    return d.tobytes()


def slide(layout, **k):
    return {"layout": layout, "titulo": "Um título afirmativo sobre o achado", "texto": "Texto de apoio.", "itens": [], "numero": "", "figuras": [], "grifo": "", "imagem": "", "pag": 1, "notas": "Fala.", **k}


class Testes(unittest.TestCase):
    def test_grifos(self):
        doc = pymupdf.open(stream=pdf_teste(), filetype="pdf")
        g = {"id": "g001", "cat": "resultado", "nota": "n", "traducao": "t", "pag": 2, "trecho": "mass of twelve kilograms and a period of three days"}
        ok, falta = pdf.localizar(doc, [g, {**g, "trecho": "this sentence does not exist anywhere in the paper"}])
        self.assertEqual((len(ok), len(falta)), (1, 1))
        self.assertEqual((ok[0]["pag"], len(ok[0]["caixas"])), (1, 2))      # corrige a página e junta a palavra hifenizada
        s = Path(tempfile.mkdtemp()) / "g.pdf"
        pdf.grifar(doc, ok, s)
        self.assertEqual(len(list(pymupdf.open(s)[0].annots())), 1)
        self.assertEqual(pdf.paginas_com_figura(pymupdf.open(stream=pdf_teste(), filetype="pdf")), [1])

    def test_pdf_ruim(self):
        with self.assertRaises(ValueError):
            projeto.criar("x.pdf", b"nada")
        d = pymupdf.open(); d.new_page()
        with self.assertRaisesRegex(ValueError, "digitaliza"):
            projeto.criar("x.pdf", d.tobytes())

    def test_roteiro(self):
        md = "\n\n".join(f"## {p}\n\n" + ("No programa de hoje, vamos " if i == 0 else "") + "palavra " * 125 + f"\n\n[VISUAL: A0{i + 1} cena]" for i, p in enumerate(prompts.PARTES))
        self.assertEqual(etapas.confere_roteiro(md, 1000, ["A01"]), [])
        self.assertEqual(len(etapas.confere_roteiro(md.replace("## Análise", "## Outra") + "—", 3000, ["A09"])), 4)

    def test_mapa(self):
        nos = [{"id": f"n{i}", "pai": "centro" if i < 8 else f"n{i % 8}", "titulo": f"Nó {i}", "detalhe": 'com "aspas" & <sinais>', "pag": 1} for i in range(40)]
        m = etapas._limpa_mapa({"centro": "Tema", "resumo": "R", "nos": nos + [{**nos[0], "id": "a", "pai": "b"}, {**nos[0], "id": "b", "pai": "a"}, {**nos[0], "id": "c", "pai": "sumiu"}, nos[3]]})
        self.assertEqual(len(m["nos"]), 40)
        d = Path(tempfile.mkdtemp())
        exporta.mapa_opml(m, d / "m.opml")
        import xml.etree.ElementTree as E
        self.assertEqual(len(E.parse(d / "m.opml").findall(".//outline")), 41)
        navegador.rodar({"tipo": "mapa", "mapa": m, "base": str(d / "mapa")}, 60)
        self.assertGreater(Image.open(d / "mapa.png").width, 600)

    def test_regras_dos_slides(self):
        figs = [{"id": f"f{i:02d}", "rotulo": f"Figura {i}", "titulo_pt": "T", "legenda_pt": "L", "explicacao": "E", "pag": 1} for i in range(1, 46)]
        gs = {f"g{i:03d}": {"id": f"g{i:03d}", "traducao": "t", "nota": "n", "pag": 1} for i in range(1, 40)}
        for n_slides, n_figs in ((30, 3), (12, 0), (36, 9), (30, 45)):
            ss = [slide("capa", imagem="x")] + [slide("impacto", imagem="x") for _ in range(n_slides - 2)] + [slide("encerramento", imagem="x")]
            r = etapas.forca_regras(ss, figs[:n_figs], gs)
            self.assertEqual(len(r), 30, (n_slides, n_figs))
            self.assertEqual({f for s in r for f in s["figuras"]}, {f["id"] for f in figs[:n_figs]})
            self.assertEqual((r[0]["layout"], r[-1]["layout"]), ("capa", "encerramento"))

    def test_maestro(self):
        """Ordem, erro isolado, repetição e etapa desatualizada, com etapas de mentira."""
        ordem, falha = [], {"mapa"}
        originais = {e: getattr(etapas, e) for e in projeto.DEPS}
        def faz(e):
            def f(ctx):
                if e in falha:
                    raise RuntimeError("falhou de propósito")
                ordem.append(e)
            return f
        try:
            for e in projeto.DEPS:
                setattr(etapas, e, faz(e))
            p = projeto.criar("Artigo Único.pdf", pdf_teste())
            espera = lambda c: [time.sleep(.05) for _ in range(100) if not c()]
            espera(lambda: sum(r["estado"] == "feita" for r in p.estado["etapas"].values()) == 8)
            self.assertEqual(p.estado["etapas"]["mapa"]["estado"], "erro")
            for e in ordem:
                self.assertTrue(all(ordem.index(d) < ordem.index(e) for d in projeto.DEPS[e]))
            falha.clear()
            p.continua()
            espera(lambda: p.feita("mapa"))
            self.assertTrue(p.feita("mapa"))
            p.refaz("figuras")
            espera(lambda: p.feita("figuras"))
            velhas = {e for e, r in p.estado["etapas"].items() if r["desatualizada"]}
            self.assertEqual(velhas, {"storyboard", "slides", "video", "animacoes"})
            projeto.apagar(p.id)
        finally:
            for e, f in originais.items():
                setattr(etapas, e, f)

    def test_apresentacao(self):
        d = Path(tempfile.mkdtemp())
        for x in ("slides", "figuras", "grifos", "paginas"):
            (d / x).mkdir()
        doc = pymupdf.open(stream=pdf_teste(), filetype="pdf")
        pdf.imagem_pagina(doc[0], 100).save(d / "paginas/1.jpg")
        gs, _ = pdf.localizar(doc, [{"id": "g001", "cat": "resultado", "nota": "n", "traducao": "t", "pag": 1, "trecho": "The uncertainty remains large because only four events"}])
        Image.new("RGB", (900, 700), "white").save(d / "figuras/a.png")
        grava_json(d / "grifos/grifos.json", gs)
        grava_json(d / "figuras/figuras.json", [{"id": "f01", "arquivo": "a.png", "largura": 900, "altura": 700, "rotulo": "Figura 1", "pag": 1}])
        it = [{"titulo": "Item curto", "texto": "Explicação do item com algumas palavras."}] * 5
        ss = [slide(x, itens=it, figuras=["f01"] * (3 if x == "galeria" else 1), grifo="g001", numero="1.234,5", imagem="x") for x in prompts.LAYOUTS]
        for i, s in enumerate(ss, 1):
            s["id"] = f"s{i:02d}"
        grava_json(d / "slides/apresentacao.json", {"titulo": "T", "fonte": "Fulano, 2026", "paleta": {"fundo": "#ffffff", "destaque": "#000000", "apoio": "ruim"}, "slides": ss})
        slides.montar(d); slides.pptx(d); slides.pdf(d)
        self.assertEqual(len(pymupdf.open(d / "slides/apresentacao.pdf")), len(ss))
        for s in le_json(d / "slides/elementos.json")["slides"]:
            for e in s["el"]:
                self.assertTrue(e["x"] >= -.01 and e["y"] >= -.01 and e["x"] + e["w"] <= 13.35 and e["y"] + e["h"] <= 7.51, (s["id"], e))

    def test_video_travado(self):
        d = Path(tempfile.mkdtemp())
        navegador.rodar({"tipo": "video", "folha": True, "cena": {"codigo": "const DURACAO=4;function desenha(t){fundo();moldura('Olá',t,'Fonte');}"}, "saida": str(d / "f.jpg")}, 60)
        self.assertEqual(Image.open(d / "f.jpg").width, 1920)
        with self.assertRaises(navegador.ErroNavegador):
            navegador.rodar({"tipo": "video", "cena": {"codigo": "const DURACAO=4;function desenha(t){while(true);}"}, "saida": str(d / "x.mp4")}, 8)
        with self.assertRaisesRegex(navegador.ErroNavegador, "erro no código"):
            navegador.rodar({"tipo": "video", "cena": {"codigo": "const DURACAO=;"}, "saida": str(d / "x.mp4")}, 30)

    def test_gerador_de_imagens(self):
        import base64, io
        from types import SimpleNamespace as N
        from leitor import imagens_ia
        b = io.BytesIO()
        Image.new("RGB", (160, 90), "navy").save(b, "PNG")
        b64, original, d = base64.b64encode(b.getvalue()).decode(), imagens_ia.httpx.post, Path(tempfile.mkdtemp())
        respostas = {"gemini": {"candidates": [{"content": {"parts": [{"text": "ok"}, {"inlineData": {"data": b64}}]}}]}, "openai": {"data": [{"b64_json": b64}]}}
        try:
            for nome, corpo in respostas.items():
                config.gravar({"imagens": nome, "chave_" + nome: "k"})
                imagens_ia.httpx.post = lambda *a, **k: N(status_code=200, json=lambda: corpo, text="")
                imagens_ia.gerar("cena", d / f"{nome}.jpg")
                self.assertTrue((d / f"{nome}.jpg").exists())
                imagens_ia.httpx.post = lambda *a, **k: N(status_code=404, json=lambda: {"error": {"message": "model not found"}}, text="")
                with self.assertRaisesRegex(imagens_ia.ErroImagem, "404: model not found"):
                    imagens_ia.gerar("cena", d / "x.jpg")
        finally:
            imagens_ia.httpx.post = original
            config.gravar({"imagens": "nenhum"})

    @unittest.skipIf(os.name == "nt", "usa um Claude Code de mentira em bash")
    def test_conexao(self):
        """Máquina sem Claude Code: instala, pede login, recusa código errado e conecta com o certo."""
        d = Path(tempfile.mkdtemp())
        falso = d / "claude"
        corpo = f"""#!/bin/bash
if [ "$2" = status ]; then [ -f {d}/ok ] && echo '{{"loggedIn": true}}' || {{ echo '{{"loggedIn": false}}'; exit 1; }}; exit; fi
printf 'visit:\nhttps://claude.ai/oauth/authorize?x=1\nPaste code here if prompted > '
read c; [ "$c" = certo ] && touch {d}/ok || {{ echo "codigo recusado"; exit 1; }}
"""
        (d / "molde").write_text(corpo)
        originais = claude.achar_cli, conexao._instalador
        espera = lambda f: [time.sleep(.05) for _ in range(200) if not (conexao.ESTADO["fase"] == f and (f != "entrando" or conexao.ESTADO["link"]))]
        try:
            claude.achar_cli = lambda: str(falso) if falso.exists() else None
            conexao._instalador = lambda: ["bash", "-c", "echo sem rede; exit 1"]
            config.gravar({"motor": "auto"})
            self.assertFalse(conexao.conectado())
            conexao.comeca(); espera("erro")
            self.assertIn("sem rede", conexao.ESTADO["texto"])
            conexao._instalador = lambda: ["bash", "-c", f"cp {d}/molde {falso}; chmod +x {falso}"]
            conexao.comeca(); espera("entrando")
            self.assertEqual(conexao.ESTADO["link"], "https://claude.ai/oauth/authorize?x=1")
            conexao.codigo("errado"); espera("erro")
            self.assertIn("codigo recusado", conexao.ESTADO["texto"])
            conexao.comeca(); espera("entrando")
            conexao.codigo("certo"); espera("pronto")
            self.assertTrue(conexao.conectado())
        finally:
            claude.achar_cli, conexao._instalador = originais
            conexao.cancela()
            config.gravar({"motor": "auto"})

    def test_troca_de_versao(self):
        d = Path(tempfile.mkdtemp()).resolve()
        def monta(nome, versao):
            r = d / nome
            for f, t in {"servidor.py": f'"""{unica.SINAL}"""', "leitor/projeto.py": "", "leitor/unica.py": f"VERSAO = {versao}", ".venv/x": "", "dados/projetos/" + nome + "/projeto.json": "{}"}.items():
                (r / f).parent.mkdir(parents=True, exist_ok=True)
                (r / f).write_text(t, "utf-8")
            return r
        nova, velha, minha, futura = monta("leitor-artigos-9", unica.VERSAO), monta("leitor-artigos", 0), monta("leitor-artigos-2", 0), monta("leitor-artigos-f", 99)
        (minha / "leitor/meu.txt").write_text("da pessoa")
        (d / "leitor-artigos-fotos").mkdir()
        fecha, unica.fecha_antigas = unica.fecha_antigas, set
        try:
            unica.assume(nova, d / "casa")
        finally:
            unica.fecha_antigas = fecha
        self.assertEqual({p.name for p in (d / "casa/projetos").iterdir()}, {"leitor-artigos-9", "leitor-artigos", "leitor-artigos-2"})
        self.assertFalse(velha.exists())
        self.assertEqual([p.name for p in minha.rglob("*") if p.is_file()], ["meu.txt"])
        self.assertTrue((futura / "servidor.py").exists() and (d / "leitor-artigos-fotos").exists() and (nova / "servidor.py").exists())

    def test_chaves(self):
        config.gravar({"chave_gemini": "segredo", "paralelo": "99"})
        config.gravar({"chave_gemini": ""})
        self.assertEqual((config.ler()["chave_gemini"], config.ler()["paralelo"]), ("segredo", 12))
        self.assertNotIn("segredo", json.dumps(config.publica()))


if __name__ == "__main__":
    unittest.main()
