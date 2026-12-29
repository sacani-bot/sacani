"""As etapas da leitura. Cada função recebe um Contexto e usa vários agentes, em paralelo quando dá."""
import json, re, shutil
from pathlib import Path

from PIL import Image, ImageDraw

from . import config, exporta, imagens_ia, navegador, pdf, prompts as P, slides as montador
from .claude import Cancelado, ErroClaude
from .projeto import grava_json, le_json

J = lambda x: json.dumps(x, ensure_ascii=False)


def _artigo(ctx):
    t = pdf.artigo_marcado(le_json(ctx.p.pasta / "paginas.json"))
    return {"type": "text", "text": f"<artigo>\n{t}\n</artigo>", "cache_control": {"type": "ephemeral"}}


def _txt(s): return {"type": "text", "text": s}
def _le(ctx, etapa, nome): return le_json(ctx.p.pasta / etapa / nome)


def _grifos_txt(gs):
    return "<grifos>\n" + "\n".join(f"{g['id']} (p. {g['pag']}, {g['cat']}, {g['importancia']}): {g['trecho']} | {g['nota']}" for g in gs) + "\n</grifos>"


def _figs_txt(fs):
    return "<figuras>\n" + "\n".join(f"{f['id']}: {f['rotulo']} (p. {f['pag']}, {f['tipo']}, {f['largura']}x{f['altura']} px). {f['titulo_pt']}. {f['legenda_pt']} {f['explicacao']}" for f in fs) + "\n</figuras>"


def _base(ctx):
    """Artigo, dossiê e grifos: o que todo redator precisa."""
    return [_artigo(ctx), _txt("<dossie>\n" + J(_le(ctx, "grifos", "dossie.json")) + "\n</dossie>\n\n" + _grifos_txt(_le(ctx, "grifos", "grifos.json")))]


def _fonte(d):
    return ", ".join(x for x in (d["autores"], d["revista"], d["ano"]) if x) or d["titulo"]


def _seguro(ctx, o_que, fn):
    """Exportação que não derruba a etapa se falhar (por exemplo, sem navegador para o PDF)."""
    try:
        fn()
        return True
    except navegador.ErroNavegador as e:
        if ctx.cancelado.is_set():
            raise Cancelado()
        ctx.avisa(f"{o_que}: {e}.")
        return False


# --- 1. leitura e grifos ---------------------------------------------------
def grifos(ctx):
    pags = le_json(ctx.p.pasta / "paginas.json")
    doc, n = pdf.abrir(ctx.p.pasta / "artigo.pdf"), len(pags)
    passo = max(3, -(-n // 8))
    faixas = [(i, min(n, i + passo - 1)) for i in range(1, n + 1, passo)]
    artigo = _artigo(ctx)

    def le(faixa):
        if faixa == "chefe":
            with ctx.agente("Editor-chefe", "lendo o artigo inteiro para escrever o dossiê") as ag:
                d = ag.pede([artigo, _txt(P.PEDIDO_DOSSIE)], P.DOSSIE, "high")
                grava_json(ctx.pasta / "dossie.json", d)
                with ctx.p.trava:
                    ctx.p.estado["titulo"] = d["titulo_pt"] or d["titulo"]
                ctx.publica("dossie.json", "")
                return d
        a, b = faixa
        with ctx.agente(f"Leitor das páginas {a} a {b}" if a < b else f"Leitor da página {a}", "lendo e escolhendo os trechos") as ag:
            r = ag.pede([artigo, _txt(P.leitor(a, b, n) + ctx.pedido_extra())], P.GRIFOS)["grifos"]
            ok, falta = pdf.localizar(doc_local := pdf.abrir(ctx.p.pasta / "artigo.pdf"), r)
            if falta:
                ag.diz(f"{len(ok)} trechos achados; corrigindo {len(falta)}")
                pedido = P.CONSERTO + "\n".join(f"i={i} pag={g['pag']}: {g['trecho']}" for i, g in enumerate(falta))
                for c in ag.pede([artigo, _txt(pedido)], P.CONSERTOS, "low")["itens"]:
                    if c["trecho"] and 0 <= c["i"] < len(falta):
                        mais, _ = pdf.localizar(doc_local, [{**falta[c["i"]], "pag": c["pag"], "trecho": c["trecho"]}])
                        ok += mais
            ag.diz(f"{len(ok)} trechos grifados")
            return ok

    res = ctx.paralelo(le, ["chefe"] + faixas)
    if res[0][1]:
        raise res[0][1]
    erros = [e for _, e in res[1:] if e]
    todos, vistos = [], set()
    for r, _ in res[1:]:
        for g in r or []:
            k = pdf.norm(g["trecho"])[:60]
            if k not in vistos:
                vistos.add(k)
                todos.append(g)
    if not todos:
        raise erros[0] if erros else ErroClaude("Nenhum trecho grifado foi encontrado no PDF.")
    for (a, b), (_, e) in zip(faixas, res[1:]):
        if e:
            ctx.avisa(f"As páginas {a} a {b} ficaram sem grifo: {e}")
    todos.sort(key=lambda g: g["pag"])      # estável: mantém a ordem de leitura de cada leitor
    for i, g in enumerate(todos, 1):
        g["id"] = f"g{i:03d}"
    grava_json(ctx.pasta / "grifos.json", todos)
    with ctx.agente("Marca-texto", f"grifando {len(todos)} trechos no PDF"):
        pdf.grifar(doc, todos, ctx.pasta / "artigo-grifado.pdf")
        exporta.grifos_md(todos, res[0][0], ctx.pasta / "grifos.md")
    ctx.publica("grifos.json", "")
    ctx.publica("artigo-grifado.pdf", "PDF grifado")
    ctx.publica("grifos.md", "Lista de grifos (MD)")


def _confere_caixas(ag, im, cx, pedido, voltas=2):
    """Desenha as caixas na imagem e pede que o agente olhe e corrija; muda cx no lugar."""
    for _ in range(voltas):
        marcada = im.convert("RGB")
        dz = ImageDraw.Draw(marcada)
        for k, c in enumerate(cx):
            dz.rectangle(c, outline=(255, 0, 0), width=3)
            dz.text((c[0] + 5, c[1] + 3), str(k), fill=(255, 0, 0), font_size=22)
        v = ag.pede([pdf.bloco_imagem(marcada)[0], _txt(pedido)], P.CONFERE, "low")["itens"]
        ruins = [x for x in v if not x["ok"] and 0 <= x["i"] < len(cx) and x["x1"] - x["x0"] > 20 and x["y1"] - x["y0"] > 12]
        for x in ruins:
            cx[x["i"]] = [x["x0"], x["y0"], x["x1"], x["y1"]]
        if not ruins:
            break


# --- 2. figuras ------------------------------------------------------------
def figuras(ctx):
    arq = ctx.p.pasta / "artigo.pdf"
    doc = pdf.abrir(arq)
    pags = pdf.paginas_com_figura(doc)
    achadas = []

    def caca(n):
        d = pdf.abrir(arq)
        pag = d[n - 1]
        with ctx.agente(f"Caçador de imagens, p. {n}", "localizando figuras e tabelas") as ag:
            im = pdf.imagem_pagina(pag, pdf.DPI_VISAO)
            bloco, (L, A) = pdf.bloco_imagem(im)
            e = L / pag.rect.width
            cand = pdf.candidatas(pag)
            dicas = [f"{c['rotulo']}: {[round(v * e) for v in c['caixa']]}" for c in cand]
            texto = _txt(f"Texto da página:\n{pag.get_text()}\n\n" + P.cacador(n, L, A, dicas) + ctx.pedido_extra())
            itens = [i for i in ag.pede([bloco, texto], P.FIGURAS)["itens"] if i["x1"] - i["x0"] > 20 and i["y1"] - i["y0"] > 12]
            if not itens:
                ag.diz("nenhuma figura nesta página")
                return []
            ag.diz(f"conferindo o recorte de {len(itens)}")
            cx = [[i["x0"], i["y0"], i["x1"], i["y1"]] for i in itens]
            _confere_caixas(ag, im.resize((L, A)), cx, P.conferente(L, A, "; ".join(f"{k} = {i['rotulo']}" for k, i in enumerate(itens))))
            out = []
            import pymupdf
            for k, (i, c) in enumerate(zip(itens, cx)):
                r = pdf.ajustar_caixa(pag, pymupdf.Rect(*[v / e for v in c]))
                nome = f"p{n:03d}-{k}.png"
                w, h = pdf.recortar(pag, r, ctx.pasta / nome)
                out.append({**{q: i[q] for q in ("tipo", "rotulo", "titulo_pt", "legenda_pt", "explicacao")}, "pag": n, "arquivo": nome, "largura": w, "altura": h, "y": r.y0})
            ag.diz(f"{len(out)} extraída" + "s" * (len(out) > 1))
            return out

    for n, (r, e) in zip(pags, ctx.paralelo(caca, pags)):
        if e:
            ctx.avisa(f"Página {n}: {e}. Usei o recorte automático.")
            pag = doc[n - 1]
            r = []
            for k, c in enumerate(pdf.candidatas(pag)):
                nome = f"p{n:03d}-{k}.png"
                w, h = pdf.recortar(pag, c["caixa"], ctx.pasta / nome)
                r.append({"tipo": "figura", "rotulo": c["rotulo"].replace("Figure", "Figura"), "titulo_pt": c["rotulo"], "legenda_pt": c["legenda"][:300], "explicacao": "", "pag": n, "arquivo": nome, "largura": w, "altura": h, "y": c["caixa"].y0})
        achadas += r
    achadas.sort(key=lambda f: (f["pag"], f.pop("y")))
    for i, f in enumerate(achadas, 1):
        f["id"] = f"f{i:02d}"
        slug = re.sub(r"[^a-z0-9]+", "-", pdf.sem_acento(f["rotulo"])).strip("-") or "imagem"
        novo = f"{i:02d}-{slug}.png"
        shutil.move(ctx.pasta / f["arquivo"], ctx.pasta / novo)
        f["arquivo"] = novo
    grava_json(ctx.pasta / "figuras.json", achadas)
    if not achadas:
        ctx.avisa("Não encontrei figuras nem tabelas neste artigo.")
    else:
        exporta.zipar(ctx.pasta / "imagens-do-artigo.zip", [ctx.pasta / f["arquivo"] for f in achadas])
        ctx.publica("imagens-do-artigo.zip", "Todas as imagens (ZIP)")
    ctx.publica("figuras.json", "")


# --- 3. história -----------------------------------------------------------
def historia(ctx):
    base, gs = _base(ctx), _le(ctx, "grifos", "grifos.json")
    ids = {g["id"] for g in gs}
    with ctx.agente("Narrador", "costurando os grifos numa história") as ag:
        h = ag.pede(base + [_txt(P.PEDIDO_HISTORIA + ctx.pedido_extra())], P.HISTORIA, "high")
    with ctx.agente("Revisor de fatos", "conferindo cada parágrafo contra o artigo") as ag:
        usados = {x for p in h["paragrafos"] for x in p["grifos"]}
        soltos = [g["id"] for g in gs if g["id"] not in usados and g["importancia"] != "detalhe"]
        falta = f"\nEstes grifos ficaram de fora; inclua a ideia deles onde couber: {', '.join(soltos)}\n" if soltos else ""
        h = ag.pede(base + [_txt(P.REVISA_HISTORIA + falta + ctx.pedido_extra() + "\n<texto>\n" + J(h) + "\n</texto>")], P.HISTORIA)
    for p in h["paragrafos"]:
        p["grifos"] = [x for x in p["grifos"] if x in ids]
    grava_json(ctx.pasta / "historia.json", h)
    d = _le(ctx, "grifos", "dossie.json")
    md = f"# {h['titulo']}\n\n*{h['linha_fina']}*\n\n" + "\n\n".join(p["texto"] for p in h["paragrafos"]) + f"\n\nFonte: {d['titulo']}. {_fonte(d)}." + (f" DOI: {d['doi']}." if d["doi"] else "") + "\n"
    ctx.publica("historia.json", "")
    _texto(ctx, "historia", md, h["titulo"], h["linha_fina"])


def _texto(ctx, nome, md, titulo, sub):
    (ctx.pasta / f"{nome}.md").write_text(md, "utf-8")
    ctx.publica(f"{nome}.md", "Texto (MD)")
    exporta.docx(md, ctx.pasta / f"{nome}.docx", titulo, sub)
    ctx.publica(f"{nome}.docx", "Word (DOCX)")
    if _seguro(ctx, "PDF", lambda: navegador.rodar({"tipo": "pdf", "html": exporta.html(md, titulo, sub), "saida": str(ctx.pasta / f"{nome}.pdf")}, 90, ctx.cancelado)):
        ctx.publica(f"{nome}.pdf", "PDF")


# --- 4. mapa mental --------------------------------------------------------
def _limpa_mapa(m):
    """Tira nós órfãos, repetidos e em ciclo; mantém a ordem."""
    nos = {n["id"]: n for n in reversed(m["nos"]) if n["id"] and n["id"] != "centro"}
    def ligado(n):
        vistos = set()
        while n["pai"] != "centro":
            if n["id"] in vistos or n["pai"] not in nos:
                return False
            vistos.add(n["id"])
            n = nos[n["pai"]]
        return True
    vistos, limpos = set(), []
    for n in m["nos"]:
        if n["id"] in nos and n["id"] not in vistos and ligado(nos[n["id"]]):
            vistos.add(n["id"])
            limpos.append(nos[n["id"]])
    m["nos"] = limpos
    if len(limpos) < 10:
        raise ErroClaude("O mapa mental saiu incompleto. Tente refazer.")
    return m


def mapa(ctx):
    base = _base(ctx)
    with ctx.agente("Cartógrafo", "desenhando os ramos") as ag:
        m = ag.pede(base + [_txt(P.PEDIDO_MAPA + ctx.pedido_extra())], P.MAPA, "high")
    with ctx.agente("Revisor do mapa", f"procurando o que falta em {len(m['nos'])} nós") as ag:
        m = _limpa_mapa(ag.pede(base + [_txt(P.PEDIDO_MAPA + "\n\n" + P.REVISA_MAPA + ctx.pedido_extra() + "\n<mapa>\n" + J(m) + "\n</mapa>")], P.MAPA))
    grava_json(ctx.pasta / "mapa.json", m)
    ctx.publica("mapa.json", "")
    exporta.mapa_md(m, ctx.pasta / "mapa.md")
    exporta.mapa_opml(m, ctx.pasta / "mapa.opml")
    ctx.publica("mapa.opml", "Editável em XMind e MindNode (OPML)")
    ctx.publica("mapa.md", "Texto (MD)")
    if _seguro(ctx, "Imagem do mapa", lambda: navegador.rodar({"tipo": "mapa", "mapa": m, "base": str(ctx.pasta / "mapa")}, 120, ctx.cancelado)):
        for e, r in (("png", "Imagem (PNG)"), ("pdf", "PDF"), ("svg", "Vetor (SVG)")):
            ctx.publica(f"mapa.{e}", r)


# --- 5 e 6. roteiros -------------------------------------------------------
def confere_roteiro(md, alvo, codigos=()):
    """Problemas de estrutura do roteiro, em palavras que o próprio agente entende."""
    linhas = [x.strip() for x in md.splitlines() if x.strip()]
    prob = []
    partes = [x[3:].strip() for x in linhas if x.startswith("## ")]
    if partes != P.PARTES:
        prob.append(f"os títulos têm de ser exatamente {P.PARTES}, e vieram {partes}")
    fala = [x for x in linhas if not x.startswith(("#", "["))]
    n = exporta.conta_palavras(md)
    if not alvo * .9 <= n <= alvo * 1.12:
        prob.append(f"a narração tem {n} palavras e deveria ter cerca de {alvo}")
    if not fala or not fala[0].startswith("No programa de hoje, vamos"):
        prob.append('a primeira fala tem de começar com "No programa de hoje, vamos"')
    if "—" in md or " – " in md:
        prob.append("há travessões; reescreva as frases sem eles")
    falta = [c for c in codigos if not re.search(rf"\[VISUAL:[^\]]*\b{c}\b", md)]
    if falta:
        prob.append(f"faltam marcações [VISUAL: ...] para {', '.join(falta)}")
    return prob


def _limpa_md(t):
    t = re.sub(r"^```\w*\n|\n```\s*$", "", t.strip())
    i = t.find("## ")
    return t[i:].strip() if i > 0 else t


def _roteiro(ctx, tipo, cenas=()):
    base, alvo, d = _base(ctx), config.ler()["palavras_roteiro"], _le(ctx, "grifos", "dossie.json")
    lista_c = "\n".join(f"{c['codigo']} ({c['tipo']}, parte {c['parte']}): {c['titulo']}. {c['fala']}" for c in cenas)
    codigos = [c["codigo"] for c in cenas]
    pedido = P.roteiro(tipo, alvo, lista_c) + ctx.pedido_extra()
    with ctx.agente("Roteirista de " + ("vídeo" if tipo == "video" else "podcast"), "escrevendo a narração") as ag:
        md = _limpa_md(ag.pede(base + [_txt(pedido)], None, "high"))
    with ctx.agente("Revisor do roteiro", "conferindo fatos e ritmo de fala") as ag:
        for volta in range(3):
            prob = confere_roteiro(md, alvo, codigos)
            if volta and not prob:
                break
            if volta:
                ag.diz("acertando: " + "; ".join(prob)[:200])
            extra = "\nProblemas de forma a corrigir obrigatoriamente: " + "; ".join(prob) + "\n" if prob else ""
            md = _limpa_md(ag.pede(base + [_txt("Regras do roteiro:\n" + pedido + "\n\n" + P.REVISA_ROTEIRO + extra + "\n<roteiro>\n" + md + "\n</roteiro>")]))
        for x in confere_roteiro(md, alvo, codigos):
            ctx.avisa("Confira o roteiro: " + x + ".")
    titulo = ("Roteiro de vídeo: " if tipo == "video" else "Roteiro de podcast: ") + (d["titulo_pt"] or d["titulo"])
    _texto(ctx, f"roteiro-{tipo}", md, titulo, _fonte(d) + (f", DOI {d['doi']}" if d["doi"] else ""))


def podcast(ctx): _roteiro(ctx, "podcast")
def video(ctx): _roteiro(ctx, "video", _le(ctx, "storyboard", "cenas.json"))


# --- 7. storyboard e animações ---------------------------------------------
def storyboard(ctx):
    gs, fs = _le(ctx, "grifos", "grifos.json"), _le(ctx, "figuras", "figuras.json")
    ids_g, ids_f = {g["id"] for g in gs}, {f["id"]: f for f in fs}
    alvo = [f["id"] for f in fs if f["tipo"] == "figura"][:12]
    if not alvo:
        alvo = list(ids_f)[:4]
    with ctx.agente("Diretor de animação", "escolhendo as cenas do vídeo") as ag:
        blocos = _base(ctx)
        for i in alvo:
            blocos += [_txt(f"Figura {i}:"), pdf.bloco_imagem(ctx.p.pasta / "figuras" / ids_f[i]["arquivo"], 1000)[0]]
        r = ag.pede(blocos + [_txt(_figs_txt(fs) + "\n\n" + P.storyboard(", ".join(alvo) or "nenhuma") + ctx.pedido_extra())], P.CENAS, "high")["cenas"]
    ok, usadas = [], set()
    for c in r:
        if c["tipo"] == "grifo" and c["referencia"] not in ids_g or c["tipo"] == "figura" and c["referencia"] not in ids_f:
            continue
        chave = (c["tipo"], c["referencia"] or c["titulo"])
        if chave not in usadas:
            usadas.add(chave)
            ok.append(c)
    for i in alvo:
        if ("figura", i) not in usadas:
            f = ids_f[i]
            ok.append({"tipo": "figura", "referencia": i, "titulo": f["titulo_pt"], "parte": "Resultados", "fala": f["explicacao"], "roteiro_visual": f["legenda_pt"]})
    ok.sort(key=lambda c: P.PARTES.index(c["parte"]))
    for i, c in enumerate(ok, 1):
        c["codigo"] = f"A{i:02d}"
    grava_json(ctx.pasta / "cenas.json", ok)
    ctx.publica("cenas.json", "")


def _codigo_js(t):
    m = re.search(r"```(?:js|javascript)?\s*\n(.*?)```", t, re.S)
    c = (m.group(1) if m else t).strip()
    return c if "DURACAO" in c and "desenha" in c else None


def animacoes(ctx):
    cenas = _le(ctx, "storyboard", "cenas.json")
    gs = {g["id"]: g for g in _le(ctx, "grifos", "grifos.json")}
    fs = {f["id"]: f for f in _le(ctx, "figuras", "figuras.json")}
    d = _le(ctx, "grifos", "dossie.json")
    artigo, fonte = _artigo(ctx), _fonte(d)
    base_js = (config.WEB / "anim_base.js").read_text("utf-8")
    prontos = []
    if ctx.reg.get("retoma") and (ctx.pasta / "animacoes.json").exists():     # aproveita o que já ficou pronto
        prontos = [a for a in le_json(ctx.pasta / "animacoes.json") if {k: v for k, v in a.items() if k != "arquivo"} in cenas and (ctx.pasta / a["arquivo"]).exists()]

    def anima(c):
        nome = f"{c['codigo']}-{c['tipo']}.mp4"
        saida = ctx.pasta / nome
        rotulo = {"grifo": "Animador de grifo", "figura": "Animador de figura", "conceito": "Animador de conceito"}[c["tipo"]]
        with ctx.agente(f"{rotulo} {c['codigo']}", c["titulo"]) as ag:
            if c["tipo"] == "grifo":
                g = gs[c["referencia"]]
                cena = {"modelo": "grifo", "titulo": c["titulo"], "caixas": g["caixas"], "traducao": g["traducao"], "nota": g["nota"], "cat": g["cat"],
                        "categoria": pdf.CATEGORIAS[g["cat"]][0], "fonte": f"{fonte}, p. {g['pag']}", "imagens": {"alvo": str(ctx.p.pasta / "paginas" / f"{g['pag']}.jpg")}}
            elif c["tipo"] == "figura":
                f = fs[c["referencia"]]
                arq = ctx.p.pasta / "figuras" / f["arquivo"]
                bloco, (L, A) = pdf.bloco_imagem(arq, 1500)
                passos = ag.pede([artigo, bloco, _txt(P.passos_figura(L, A, J(c), J({k: f[k] for k in ('rotulo', 'legenda_pt', 'explicacao')})) + ctx.pedido_extra())], P.PASSOS)["passos"]
                passos = [p for p in passos if p["x1"] - p["x0"] > 8 and p["y1"] - p["y0"] > 8][:4]
                cx = [[p[k] for k in ("x0", "y0", "x1", "y1")] for p in passos]
                if cx:
                    with Image.open(arq) as im:
                        _confere_caixas(ag, im.convert("RGB").resize((L, A)), cx, P.confere_passos(L, A, "; ".join(f"{k} = {p['rotulo']}: {p['texto']}" for k, p in enumerate(passos))), 1)
                lim = lambda v: min(1, max(0, v))
                passos = [{"caixa": [lim(q[0] / L - .008), lim(q[1] / A - .008), lim(q[2] / L + .008), lim(q[3] / A + .008)], "rotulo": p["rotulo"], "texto": p["texto"]} for p, q in zip(passos, cx)]
                cena = {"modelo": "figura", "titulo": c["titulo"], "passos": passos, "fonte": f"{f['rotulo']} · {fonte}, p. {f['pag']}", "imagens": {"alvo": str(arq)}}
            else:
                cena = _conceito(ctx, ag, c, artigo, fonte, base_js)
            ag.diz(f"renderizando “{c['titulo']}”")
            with _render:
                navegador.rodar({"tipo": "video", "cena": cena, "saida": str(saida), "capa": str(saida.with_suffix(".jpg"))}, 900, ctx.cancelado)
            ag.diz(c["titulo"])
        with ctx.p.trava:
            prontos.append({**c, "arquivo": nome})
            grava_json(ctx.pasta / "animacoes.json", sorted(prontos, key=lambda x: x["codigo"]))
        ctx.publica("animacoes.json", "")
        ctx.publica(nome, f"{c['codigo']} (MP4)")

    with ctx.p.trava:
        ctx.reg["arquivos"] = []
    for a in prontos:
        ctx.publica(a["arquivo"], f"{a['codigo']} (MP4)")
    grava_json(ctx.pasta / "animacoes.json", prontos)
    if prontos:
        ctx.publica("animacoes.json", "")
    feitos = {a["codigo"] for a in prontos}
    cenas = [c for c in cenas if c["codigo"] not in feitos]
    res = ctx.paralelo(anima, cenas)
    if ctx.cancelado.is_set():
        raise Cancelado()
    for c, (_, e) in zip(cenas, res):
        if e:
            ctx.avisa(f"{c['codigo']} ({c['titulo']}) não ficou pronta: {e}")
    if not prontos:
        raise next((e for _, e in res if e), ErroClaude("O storyboard não tem cenas."))


import threading
_render = threading.Semaphore(2)


def _conceito(ctx, ag, c, artigo, fonte, base_js):
    pedido = P.conceito(J({k: c[k] for k in ("titulo", "fala", "roteiro_visual")}), fonte, base_js) + ctx.pedido_extra()
    codigo = _codigo_js(ag.pede([artigo, _txt(pedido)], None, "high"))
    folha = ctx.pasta / f"{c['codigo']}-previa.jpg"
    bom, erro = None, "o código não veio"
    for volta in range(4):
        if codigo:
            try:
                with _render:
                    navegador.rodar({"tipo": "video", "cena": {"codigo": codigo}, "folha": True, "saida": str(folha)}, 60, ctx.cancelado)
                bom, erro = codigo, None
            except navegador.ErroNavegador as e:
                if ctx.cancelado.is_set():
                    raise Cancelado()
                erro = str(e)
        if volta == 3 or (bom and volta == 2):
            break
        ag.diz(f"corrigindo “{c['titulo']}”" if erro else f"criticando “{c['titulo']}”")
        if erro:
            r = ag.pede([_txt(pedido + f"\n\nA versão anterior falhou ({erro}). Devolva o código completo corrigido.\n\n```js\n{codigo or ''}\n```")])
        else:
            r = ag.pede([pdf.bloco_imagem(folha)[0], _txt(pedido + "\n\n" + P.CRITICA_ANIM + f"```js\n{codigo}\n```")])
            if not _codigo_js(r):
                break
        codigo = _codigo_js(r)
    if not bom:
        raise ErroClaude(f"o código da animação falhou ({erro})")
    (ctx.pasta / f"{c['codigo']}.js").write_text(bom, "utf-8")
    return {"codigo": bom}


# --- 8. apresentação -------------------------------------------------------
def confere_slides(ss, ids_f, ids_g):
    prob = []
    if len(ss) != 30:
        prob.append(f"são {len(ss)} slides e têm de ser 30")
    usadas = {f for s in ss for f in s["figuras"] if s["layout"] in ("figura", "galeria")}
    if falta := [i for i in ids_f if i not in usadas]:
        prob.append(f"faltam as imagens do artigo {', '.join(falta)} em slides de figura ou galeria")
    if ruim := sorted(usadas - set(ids_f)):
        prob.append(f"estes códigos de figura não existem: {', '.join(ruim)}")
    for n, s in enumerate(ss, 1):
        if s["layout"] == "citacao" and s["grifo"] not in ids_g:
            prob.append(f"o slide {n} cita um grifo que não existe")
        if s["layout"] in ("capa", "secao", "impacto", "imagem_texto", "encerramento") and not s["imagem"]:
            prob.append(f"o slide {n} ({s['layout']}) está sem a descrição da imagem")
        if s["layout"] in ("comparacao", "processo") and len(s["itens"]) < 2:
            prob.append(f"o slide {n} ({s['layout']}) está sem itens")
    return prob


def forca_regras(ss, figs, ids_g):
    """Última garantia em código: 30 slides e nenhuma imagem do artigo de fora."""
    ids = [f["id"] for f in figs]
    porid = {f["id"]: f for f in figs}
    for s in ss:
        s["figuras"] = [f for f in s["figuras"] if f in porid][:4]
        if s["layout"] in ("figura", "galeria") and not s["figuras"] or s["layout"] == "citacao" and s["grifo"] not in ids_g or s["layout"] in ("comparacao", "processo") and len(s["itens"]) < 2:
            s["layout"] = "imagem_texto"
        if s["layout"] in ("figura", "galeria"):
            s["layout"] = "figura" if len(s["figuras"]) == 1 else "galeria"
    vazio = {"layout": "figura", "titulo": "", "texto": "", "itens": [], "numero": "", "figuras": [], "grifo": "", "imagem": "", "pag": 0, "notas": ""}
    usadas = {f for s in ss for f in s["figuras"] if s["layout"] in ("figura", "galeria")}
    falta = [i for i in ids if i not in usadas]
    fim = ss.pop() if ss and ss[-1]["layout"] == "encerramento" else {**vazio, "layout": "encerramento", "titulo": "Obrigado"}
    descartaveis = lambda: [i for i, s in enumerate(ss) if i and s["layout"] not in ("figura", "galeria")]
    while len(ss) > 29 and descartaveis():
        ss.pop(descartaveis()[-1])
    while falta:
        espaco = 29 - len(ss)
        if espaco <= 0:
            galeria = next((s for s in ss if s["layout"] in ("figura", "galeria") and len(s["figuras"]) < 4), None)
            if galeria:
                galeria["figuras"].append(falta.pop(0))
                galeria["layout"] = "galeria"
                continue
            if not descartaveis():
                break
            ss.pop(descartaveis()[-1])
        n = 1 if len(falta) <= max(1, espaco) else min(4, len(falta))
        g, falta = falta[:n], falta[n:]
        f = porid[g[0]]
        ss.append({**vazio, "layout": "figura" if n == 1 else "galeria", "figuras": g, "titulo": f["titulo_pt"], "texto": f["explicacao"] if n == 1 else "", "pag": f["pag"], "notas": f["legenda_pt"]})
    while len(ss) < 29:
        g = next((x for x in ids_g if x not in {s["grifo"] for s in ss}), None)
        if not g:
            break
        ss.append({**vazio, "layout": "citacao", "grifo": g, "titulo": ids_g[g]["traducao"], "texto": ids_g[g]["nota"], "pag": ids_g[g]["pag"], "notas": ids_g[g]["nota"]})
    return ss[:29] + [fim]


def slides(ctx):
    gs, fs = _le(ctx, "grifos", "grifos.json"), _le(ctx, "figuras", "figuras.json")
    ids_g, ids_f = {g["id"]: g for g in gs}, [f["id"] for f in fs]
    base = _base(ctx)
    imgs = []
    for f in fs[:20]:
        imgs += [_txt(f"Imagem {f['id']}:"), pdf.bloco_imagem(ctx.p.pasta / "figuras" / f["arquivo"], 700)[0]]
    pedido = _figs_txt(fs) + "\n\n" + P.slides(", ".join(ids_f) or "o artigo não tem figuras", config.ler()["imagens_ia"]) + ctx.pedido_extra()
    with ctx.agente("Diretor de arte", "imaginando os 30 slides") as ag:
        ap = ag.pede(base + imgs + [_txt(pedido)], P.SLIDES, "high")
        if prob := confere_slides(ap["slides"], ids_f, ids_g):
            ag.diz("acertando: " + "; ".join(prob)[:200])
            ap = ag.pede(base + imgs + [_txt(pedido + "\n\nA versão abaixo tem problemas: " + "; ".join(prob) + ". Devolva a apresentação completa corrigida.\n" + J(ap))], P.SLIDES)
    with ctx.agente("Revisor da apresentação", "conferindo cada slide contra o artigo") as ag:
        num = [{"n": i, **s} for i, s in enumerate(ap["slides"], 1)]
        corr = ag.pede(base + imgs + [_txt(_figs_txt(fs) + "\n\n" + P.PEDIDO_REVISA_SLIDES + J(num))], P.REVISA_SLIDES)["correcoes"]
        for c in corr:
            if 1 <= c["n"] <= len(ap["slides"]):
                ap["slides"][c["n"] - 1] = c["slide"]
        ag.diz(f"{len(corr)} slides corrigidos" if corr else "nenhuma correção")
    ap["slides"] = forca_regras(ap["slides"], fs, ids_g)
    d = _le(ctx, "grifos", "dossie.json")
    ap["fonte"] = _fonte(d)
    for i, s in enumerate(ap["slides"], 1):
        s["id"] = f"s{i:02d}"
        s["erro_imagem"] = ""
    for v in ctx.pasta.glob("ia-*.jpg"):
        v.unlink()
    grava_json(ctx.pasta / "apresentacao.json", ap)
    montador.montar(ctx.p.pasta)
    ctx.publica("elementos.json", "")

    com_img = [s for s in ap["slides"] if s["imagem"]]
    if imagens_ia.disponivel():
        def pinta(s):
            with ctx.agente(f"Fotógrafo de IA, slide {int(s['id'][1:])}", "gerando a imagem ultrarrealista"):
                if ctx.cancelado.is_set():
                    raise Cancelado()
                try:
                    with _pintores:
                        imagens_ia.gerar(s["imagem"], ctx.pasta / f"ia-{s['id']}.jpg")
                except imagens_ia.ErroImagem as e:
                    s["erro_imagem"] = str(e)
                    raise
            with ctx.p.trava:
                montador.montar(ctx.p.pasta, so=s["id"])
            ctx.publica("elementos.json", "")
        res = ctx.paralelo(pinta, com_img)
        falhas = [e for _, e in res if e]
        if falhas:
            grava_json(ctx.pasta / "apresentacao.json", ap)
            ctx.avisa(f"{len(falhas)} de {len(com_img)} imagens de IA não saíram. Primeira falha: {falhas[0]}")
    else:
        ctx.avisa(_faltam_imagens(len(com_img)))
    with ctx.agente("Montador", "gerando PowerPoint e PDF"):
        exporta_slides(ctx)


_pintores = threading.Semaphore(3)


def _faltam_imagens(n):
    return f"{n} slide{'s esperam' if n > 1 else ' espera'} uma imagem ultrarrealista. Configure um gerador em Ajustes ou envie as suas em cada slide; a descrição pronta está em cada um."


def exporta_slides(ctx):
    montador.montar(ctx.p.pasta)
    montador.pptx(ctx.p.pasta)
    ctx.publica("elementos.json", "")
    ctx.publica("apresentacao.pptx", "PowerPoint (PPTX)")
    if _seguro(ctx, "PDF da apresentação", lambda: montador.pdf(ctx.p.pasta, ctx.cancelado)):
        ctx.publica("apresentacao.pdf", "PDF")


def troca_imagem(projeto, sid, descricao=None, conteudo=None):
    """Gera de novo ou recebe a imagem de um slide e refaz os arquivos."""
    from .projeto import Contexto
    import io
    pasta = projeto.pasta / "slides"
    ap = le_json(pasta / "apresentacao.json")
    s = next((x for x in ap["slides"] if x["id"] == sid), None)
    if not s:
        raise ValueError("Slide não encontrado.")
    destino = pasta / f"ia-{sid}.jpg"
    if conteudo is not None:
        try:
            Image.open(io.BytesIO(conteudo)).convert("RGB").save(destino, quality=93)
        except Exception as e:
            raise ValueError("Este arquivo não é uma imagem que eu consiga abrir.") from e
        origem = "usuario"
    else:
        s["imagem"] = descricao or s["imagem"]
        imagens_ia.gerar(s["imagem"], destino)
        origem = "ia"
    with projeto.trava:
        ap = le_json(pasta / "apresentacao.json")      # outra troca pode ter terminado enquanto esta gerava
        alvo = next(x for x in ap["slides"] if x["id"] == sid)
        alvo.update(imagem=s["imagem"] or "imagem enviada", erro_imagem="", origem=origem)
        grava_json(pasta / "apresentacao.json", ap)
        falta = sum(bool(x["imagem"]) and not (pasta / f"ia-{x['id']}.jpg").exists() for x in ap["slides"])
        projeto.estado["etapas"]["slides"]["avisos"] = [_faltam_imagens(falta)] if falta else []
        exporta_slides(Contexto(projeto, "slides", threading.Event(), ""))
