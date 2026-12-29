"""Estado de cada artigo em disco e o maestro que dispara as etapas assim que as dependências terminam."""
import json, os, re, shutil, threading, time, traceback, unicodedata, uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import claude, config

# id, nome, dependências
ETAPAS = [
    ("grifos", "Artigo grifado", []),
    ("figuras", "Imagens do artigo", []),
    ("historia", "História do artigo", ["grifos"]),
    ("mapa", "Mapa mental", ["grifos"]),
    ("podcast", "Roteiro de podcast", ["grifos"]),
    ("storyboard", "Storyboard", ["grifos", "figuras"]),
    ("video", "Roteiro de vídeo", ["storyboard"]),
    ("animacoes", "Animações", ["storyboard"]),
    ("slides", "Apresentação", ["grifos", "figuras"]),
]
DEPS = {e: d for e, _, d in ETAPAS}
_abertos, _trava_geral = {}, threading.Lock()


def grava_json(caminho, dados):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    tmp = caminho.with_name(f"{caminho.name}.{uuid.uuid4().hex[:6]}.tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), "utf-8")
    os.replace(tmp, caminho)


def le_json(caminho):
    return json.loads(Path(caminho).read_text("utf-8"))


class Agente:
    """Um agente em ação dentro de uma etapa; aparece ao vivo na interface."""
    def __init__(self, ctx, nome, tarefa):
        self.ctx, self.nome = ctx, nome
        self.reg = {"nome": nome, "tarefa": tarefa, "estado": "rodando", "inicio": time.time(), "letras": 0}

    def __enter__(self):
        with self.ctx.p.trava:
            self.ctx.reg["agentes"].append(self.reg)
        self.ctx.p.salva()
        return self

    def __exit__(self, tipo, erro, _):
        self.reg["estado"] = "feito" if tipo is None else "erro"
        self.reg["fim"] = time.time()
        if erro and not isinstance(erro, claude.Cancelado):
            self.reg["tarefa"] = str(erro)[:300]
        self.ctx.p.salva()

    def diz(self, tarefa):
        self.reg["tarefa"] = tarefa
        self.ctx.p.salva()

    def pede(self, blocos, esquema=None, esforco="medium"):
        from .prompts import SISTEMA
        if isinstance(blocos, str):
            blocos = [{"type": "text", "text": blocos}]
        def letras(n): self.reg["letras"] = n
        return claude.pedir(SISTEMA, blocos, esquema, esforco, self.ctx.cancelado, letras, self.ctx.p.soma_custo)


class Contexto:
    def __init__(self, projeto, etapa, cancelado, instrucao):
        self.p, self.etapa, self.cancelado, self.instrucao = projeto, etapa, cancelado, instrucao
        self.reg = projeto.estado["etapas"][etapa]
        self.pasta = projeto.pasta / etapa
        self.pasta.mkdir(exist_ok=True)

    def agente(self, nome, tarefa): return Agente(self, nome, tarefa)

    def avisa(self, texto):
        with self.p.trava:
            self.reg["avisos"].append(texto)
        self.p.salva()

    def publica(self, nome, rotulo):
        """Libera um arquivo da etapa para ver e exportar, mesmo com a etapa ainda rodando."""
        with self.p.trava:
            self.reg["arquivos"] = [a for a in self.reg["arquivos"] if a["nome"] != nome] + [{"nome": nome, "rotulo": rotulo}]
            self.reg["versao"] += 1
        self.p.salva()

    def paralelo(self, fn, itens):
        """Roda fn em cada item ao mesmo tempo; devolve [(resultado, erro)] na ordem. Cancelamento interrompe tudo."""
        def um(x):
            try:
                return fn(x), None
            except claude.Cancelado:
                raise
            except Exception as e:
                traceback.print_exc()
                return None, e
        itens = list(itens)
        if not itens:
            return []
        with ThreadPoolExecutor(min(len(itens), 12)) as ex:
            return list(ex.map(um, itens))

    def pedido_extra(self):
        return f"\n\nPedido do editor para esta nova versão (atenda sem contrariar o artigo): {self.instrucao}" if self.instrucao else ""


class Projeto:
    def __init__(self, pasta):
        self.pasta = Path(pasta)
        self.trava = threading.RLock()
        self.estado = le_json(self.pasta / "projeto.json")
        self.cancelas = {}
        for r in self.estado["etapas"].values():      # o aplicativo foi fechado no meio
            if r["estado"] == "rodando":
                r["estado"] = "pausada"
                for a in r["agentes"]:
                    a["estado"] = "erro" if a["estado"] == "rodando" else a["estado"]

    @property
    def id(self): return self.pasta.name

    def salva(self):
        with self.trava:
            self.estado["revisao"] = self.estado.get("revisao", 0) + 1
            grava_json(self.pasta / "projeto.json", self.estado)

    def soma_custo(self, usd):
        with self.trava:
            self.estado["custo"] = round(self.estado.get("custo", 0) + usd, 4)

    def feita(self, e): return self.estado["etapas"][e]["estado"] == "feita"

    def agenda(self):
        with self.trava:
            for e, _, deps in ETAPAS:
                if self.estado["etapas"][e]["estado"] == "espera" and all(self.feita(d) for d in deps):
                    self._dispara(e)
        self.salva()

    def _dispara(self, e, instrucao=""):
        cancela = threading.Event()
        self.cancelas[e] = cancela
        r = self.estado["etapas"][e]
        r.update(estado="rodando", inicio=time.time(), fim=None, erro="", agentes=[], avisos=[], desatualizada=False)
        threading.Thread(target=self._roda, args=(e, cancela, instrucao), daemon=True, name=f"{self.id}-{e}").start()

    def _roda(self, e, cancela, instrucao):
        from . import etapas
        r = self.estado["etapas"][e]
        try:
            getattr(etapas, e)(Contexto(self, e, cancela, instrucao))
            estado, erro = "feita", ""
        except claude.Cancelado:
            estado, erro = "pausada", ""
        except Exception as x:
            traceback.print_exc()
            estado, erro = ("pausada", "") if cancela.is_set() else ("erro", str(x)[:600] or type(x).__name__)
        with self.trava:
            r.update(estado=estado, erro=erro, fim=time.time())
            r["versao"] += 1
        self.salva()
        if estado == "feita":
            self.agenda()

    def refaz(self, e, instrucao=""):
        with self.trava:
            r = self.estado["etapas"][e]
            if r["estado"] == "rodando":
                raise ValueError("Esta etapa ainda está rodando.")
            if not all(self.feita(d) for d in DEPS[e]):
                raise ValueError("Falta terminar uma etapa anterior.")
            if r["estado"] == "feita":
                pend = [e]
                while pend:
                    x = pend.pop()
                    for d, deps in DEPS.items():
                        if x in deps:
                            pend.append(d)
                            if self.feita(d):
                                self.estado["etapas"][d]["desatualizada"] = True
            r["retoma"] = not instrucao and (r["estado"] != "feita" or bool(r["avisos"]))      # só o que faltou
            self._dispara(e, instrucao)
        self.salva()

    def pausa(self):
        for c in self.cancelas.values():
            c.set()

    def continua(self):
        with self.trava:
            for r in self.estado["etapas"].values():
                if r["estado"] in ("pausada", "erro"):
                    r.update(estado="espera", erro="", retoma=True)
        self.agenda()

    def resumo(self):
        with self.trava:
            es = self.estado["etapas"]
            return {k: self.estado.get(k) for k in ("nome", "titulo", "criado", "paginas")} | {
                "id": self.id, "feitas": sum(r["estado"] == "feita" for r in es.values()), "total": len(es),
                "rodando": any(r["estado"] == "rodando" for r in es.values())}


def criar(nome_arquivo, conteudo):
    from . import pdf
    try:
        import pymupdf
        doc = pymupdf.open(stream=conteudo, filetype="pdf")
        if doc.needs_pass:
            raise ValueError("Este PDF tem senha. Salve uma cópia sem senha e envie de novo.")
        paginas = pdf.texto_paginas(doc)
    except ValueError:
        raise
    except Exception as e:
        raise ValueError("Não consegui abrir o arquivo como PDF.") from e
    if sum(len(p) for p in paginas) < 200 * max(1, len(paginas)) ** .5:
        raise ValueError("Este PDF é uma digitalização, sem texto selecionável, e não dá para grifar. Passe por um OCR e envie de novo.")
    base = Path(nome_arquivo).stem[:60] or "artigo"
    slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode().lower()).strip("-")[:40] or "artigo"
    pasta = config.PROJETOS / f"{time.strftime('%Y%m%d-%H%M%S')}-{slug}-{uuid.uuid4().hex[:4]}"
    (pasta / "paginas").mkdir(parents=True)
    (pasta / "artigo.pdf").write_bytes(conteudo)
    grava_json(pasta / "paginas.json", paginas)
    tamanhos = []
    for i, pag in enumerate(doc, 1):
        im = pdf.imagem_pagina(pag, 200)
        im.save(pasta / "paginas" / f"{i}.jpg", quality=88)
        tamanhos.append(im.size)
    grava_json(pasta / "projeto.json", {
        "nome": base, "titulo": "", "criado": time.time(), "paginas": len(paginas), "tamanhos": tamanhos, "custo": 0, "revisao": 0,
        "etapas": {e: {"estado": "espera", "agentes": [], "avisos": [], "arquivos": [], "versao": 0, "erro": "", "inicio": None, "fim": None, "desatualizada": False} for e, _, _ in ETAPAS}})
    p = abrir(pasta.name)
    p.agenda()
    return p


def abrir(pid):
    if not re.fullmatch(r"[a-z0-9-]+", pid):
        raise KeyError(pid)
    with _trava_geral:
        if pid not in _abertos:
            if not (config.PROJETOS / pid / "projeto.json").exists():
                raise KeyError(pid)
            _abertos[pid] = Projeto(config.PROJETOS / pid)
        return _abertos[pid]


def todos():
    if not config.PROJETOS.exists():
        return []
    r = []
    for d in sorted(config.PROJETOS.iterdir(), reverse=True):
        try:
            r.append(abrir(d.name).resumo())
        except (KeyError, ValueError, OSError):
            continue
    return r


def apagar(pid):
    p = abrir(pid)
    if any(r["estado"] == "rodando" for r in p.estado["etapas"].values()):
        raise ValueError("Pause o trabalho antes de apagar.")
    with _trava_geral:
        _abertos.pop(pid, None)
    shutil.rmtree(p.pasta)
