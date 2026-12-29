#!/usr/bin/env python3
"""Leitor de Artigos: servidor local. Uso: python servidor.py [--porta 8765] [--sem-abrir]"""
import argparse, hashlib, json, os, re, socket, threading, urllib.request, webbrowser

import uvicorn
from fastapi import Body, FastAPI, File, Form, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from leitor import claude, conexao, config, etapas, exporta, imagens_ia, navegador, projeto
from leitor.projeto import DEPS, ETAPAS

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
LOCAL = re.compile(r"(127\.0\.0\.1|localhost)(:\d+)?")


def _marca():
    """Identifica esta cópia do aplicativo: a pasta e o conteúdo do código."""
    h = hashlib.sha256(str(config.DADOS.resolve()).encode())
    for f in sorted([*config.RAIZ.glob("*.py"), *config.RAIZ.glob("leitor/*.py"), *config.WEB.glob("*.*")]):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


MARCA = _marca()


@app.get("/api/marca")
def marca(): return {"marca": MARCA}


def escolhe_porta(porta):
    """Devolve (porta, já_aberto). Se outra versão ou outro programa ocupa a porta, usa a seguinte."""
    sem_proxy = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    for p in range(porta, porta + 20):
        with socket.socket() as s:
            s.settimeout(1)
            if s.connect_ex(("127.0.0.1", p)):
                return p, False
        try:
            with sem_proxy.open(f"http://127.0.0.1:{p}/api/marca", timeout=3) as r:
                if json.load(r).get("marca") == MARCA:
                    return p, True
        except (OSError, ValueError, AttributeError):
            pass
    raise SystemExit("Não achei um endereço livre. Reinicie o computador e abra de novo.")


@app.middleware("http")
async def so_local(req: Request, prossiga):
    """Só atende a própria máquina: barra outros sites que tentem usar o servidor pelo navegador."""
    if not LOCAL.fullmatch(req.headers.get("host", "")):
        return JSONResponse({"erro": "acesso só por esta máquina"}, 403)
    origem = req.headers.get("origin")
    if req.method not in ("GET", "HEAD") and (not origem or origem.split("://")[-1] != req.headers["host"]):
        return JSONResponse({"erro": "origem não permitida"}, 403)
    r = await prossiga(req)
    r.headers["Cache-Control"] = "no-cache"
    r.headers["X-Content-Type-Options"] = "nosniff"
    return r


@app.exception_handler(ValueError)
@app.exception_handler(imagens_ia.ErroImagem)
@app.exception_handler(claude.ErroClaude)
def _erro(_, e): return JSONResponse({"erro": str(e)}, 400)


@app.exception_handler(KeyError)
def _nada(_, e): return JSONResponse({"erro": "Artigo não encontrado."}, 404)


@app.get("/api/config")
def le_config():
    return config.publica() | {"motor_em_uso": claude.motor(), "conectado": conexao.conectado(), "imagens_prontas": imagens_ia.disponivel()}


@app.post("/api/config")
def grava_config(novos: dict = Body(...)):
    config.gravar(novos)
    return le_config()


@app.get("/api/conectar")
def le_conexao(): return conexao.ESTADO


@app.post("/api/conectar")
def conecta():
    conexao.comeca()
    return conexao.ESTADO


@app.delete("/api/conectar")
def desiste():
    conexao.cancela()
    return {}


@app.post("/api/conectar/codigo")
def codigo(corpo: dict = Body(...)):
    conexao.codigo(str(corpo.get("codigo", ""))[:2000])
    return {}


@app.post("/api/testar")
def testar():
    """Confere Claude e navegador de verdade, com um pedido mínimo."""
    r = {}
    try:
        claude.pedir("Responda só com a palavra pedida.", [{"type": "text", "text": "Escreva: pronto"}], esforco="low")
        r["claude"] = {"ok": True, "texto": "Claude respondeu " + ("pela chave de API." if claude.motor() == "api" else "pela sua conta do Claude Code.")}
    except Exception as e:
        r["claude"] = {"ok": False, "texto": str(e)}
    try:
        n = navegador.rodar({"tipo": "teste"}, 60)
        r["navegador"] = {"ok": n["ffmpeg"], "texto": f"Navegador {n['navegador']} pronto para vídeos e PDF." if n["ffmpeg"] else "Falta o ffmpeg."}
    except Exception as e:
        r["navegador"] = {"ok": False, "texto": str(e)}
    r["imagens"] = {"ok": imagens_ia.disponivel(), "texto": "Gerador de imagens configurado (a chave é usada na primeira imagem)." if imagens_ia.disponivel() else "Sem gerador de imagens: os slides saem com fundo de cor e a descrição pronta para você gerar ou enviar a foto."}
    return r


@app.get("/api/projetos")
def lista(): return projeto.todos()


@app.post("/api/projetos")
def novo(arquivo: UploadFile = File(...)):
    dados = arquivo.file.read(150 * 2 ** 20 + 1)
    if len(dados) > 150 * 2 ** 20:
        raise ValueError("O PDF passa de 150 MB.")
    return {"id": projeto.criar(arquivo.filename or "artigo.pdf", dados).id}


@app.get("/api/projetos/{pid}")
def estado(pid: str):
    p = projeto.abrir(pid)
    with p.trava:
        return JSONResponse({**p.estado, "id": pid, "ordem": [[e, n, d] for e, n, d in ETAPAS]})


@app.delete("/api/projetos/{pid}")
def apaga(pid: str):
    projeto.apagar(pid)
    return {}


@app.post("/api/projetos/{pid}/pausar")
def pausa(pid: str):
    projeto.abrir(pid).pausa()
    return {}


@app.post("/api/projetos/{pid}/continuar")
def continua(pid: str):
    projeto.abrir(pid).continua()
    return {}


@app.post("/api/projetos/{pid}/etapas/{etapa}/refazer")
def refaz(pid: str, etapa: str, corpo: dict = Body(default={})):
    if etapa not in DEPS:
        raise KeyError(etapa)
    projeto.abrir(pid).refaz(etapa, str(corpo.get("instrucao", ""))[:2000])
    return {}


@app.post("/api/projetos/{pid}/slides/{sid}/imagem")
def imagem_slide(pid: str, sid: str, descricao: str = Form(""), arquivo: UploadFile | None = File(None)):
    p = projeto.abrir(pid)
    if p.estado["etapas"]["slides"]["estado"] == "rodando":
        raise ValueError("Espere a apresentação terminar para trocar imagens.")
    etapas.troca_imagem(p, sid, descricao.strip()[:3000], arquivo.file.read(40 * 2 ** 20) if arquivo else None)
    return {}


@app.get("/api/projetos/{pid}/pacote")
def pacote(pid: str):
    p = projeto.abrir(pid)
    saida = p.pasta / "tudo.zip"
    exporta.pacote(p, saida)
    return FileResponse(saida, filename=f"{p.estado['nome']}.zip")


@app.get("/arquivos/{pid}/{caminho:path}")
def arquivo(pid: str, caminho: str, baixar: int = 0):
    base = projeto.abrir(pid).pasta.resolve()
    alvo = (base / caminho).resolve()
    if base not in alvo.parents or not alvo.is_file():
        return JSONResponse({"erro": "arquivo não encontrado"}, 404)
    return FileResponse(alvo, filename=alvo.name if baixar else None)


app.mount("/", StaticFiles(directory=config.WEB, html=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, default=int(os.environ.get("LEITOR_PORTA", 8765)))
    ap.add_argument("--sem-abrir", action="store_true")
    a = ap.parse_args()
    config.PROJETOS.mkdir(parents=True, exist_ok=True)
    a.porta, aberto = escolhe_porta(a.porta)
    url = f"http://localhost:{a.porta}"
    if aberto:
        print(f"\n  O aplicativo já estava aberto em {url}\n")
        if not a.sem_abrir:
            webbrowser.open(url)
        return
    print(f"\n  Leitor de Artigos aberto em {url}\n  Deixe esta janela aberta enquanto usa. Para encerrar, feche-a ou aperte Ctrl+C.\n")
    if not a.sem_abrir:
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()
    uvicorn.run(app, host="127.0.0.1", port=a.porta, log_level="warning")


if __name__ == "__main__":
    main()
