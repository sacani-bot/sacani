"""API HTTP e servidor da interface web."""

from __future__ import annotations

import io
import mimetypes
import os
import re
import shutil
import zipfile
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Iterator

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import (FileResponse, HTMLResponse, JSONResponse,
                               StreamingResponse)
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

from . import __version__, baixador, cookies, ia, segredos, transcritor
from .config import config
from .jobs import gerenciador
from .midia import nome_seguro

DIR_WEB = Path(__file__).resolve().parent.parent / "web"


@asynccontextmanager
async def ciclo_de_vida(_: FastAPI):
    yield
    gerenciador.encerrar()


app = FastAPI(lifespan=ciclo_de_vida, title="Estúdio de Cortes", version=__version__)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"],
                   allow_headers=["*"])


# ----------------------------------------------------------- requisições ---


class PedidoJob(BaseModel):
    url: str
    modo: str = Field(default="transcricao", description="transcricao|audio|video|ambos")
    transcrever: bool = True
    gerar_cortes: bool = True
    usar_ia: bool = False
    idioma: str = "auto"
    modelo_whisper: str = ""
    altura_max: int | None = None
    qtd_cortes: int = Field(default=8, ge=1, le=40)
    dur_min: float = Field(default=30.0, ge=5.0, le=600.0)
    dur_max: float = Field(default=60.0, ge=5.0, le=900.0)

    @field_validator("url")
    @classmethod
    def _validar_url(cls, valor: str) -> str:
        valor = (valor or "").strip()
        if not baixador.url_valida(valor):
            raise ValueError("Informe um link válido do YouTube.")
        return valor

    @field_validator("modo")
    @classmethod
    def _validar_modo(cls, valor: str) -> str:
        if valor not in baixador.MODOS:
            raise ValueError(f"Modo deve ser um de: {', '.join(baixador.MODOS)}")
        return valor

    @field_validator("modelo_whisper")
    @classmethod
    def _validar_modelo(cls, valor: str) -> str:
        valor = (valor or "").strip()
        if valor and valor not in transcritor.TAMANHOS:
            raise ValueError(f"Modelo deve ser um de: {', '.join(transcritor.TAMANHOS)}")
        return valor


class PedidoSalvar(BaseModel):
    pasta: str
    incluir: list[str] = Field(
        default_factory=lambda: ["principal", "transcricao", "cortes", "pacote"])


class PedidoPasta(BaseModel):
    pasta: str


class PedidoChave(BaseModel):
    chave: str = ""


class PedidoCookies(BaseModel):
    conteudo: str = ""


# -------------------------------------------------------------- arquivos ---


def _job_ou_404(id_job: str):
    job = gerenciador.obter(id_job)
    if job is None:
        raise HTTPException(status_code=404, detail="Job não encontrado.")
    return job


def _resolver_arquivo(id_job: str, relativo: str) -> Path:
    """Resolve um caminho dentro da pasta do job — e só dentro dela."""
    job = _job_ou_404(id_job)
    relativo = (relativo or "").strip().replace("\\", "/").lstrip("/")
    if not relativo:
        raise HTTPException(status_code=400, detail="Arquivo não informado.")

    raiz = job.diretorio.resolve()
    try:
        alvo = (raiz / relativo).resolve()
    except OSError:
        raise HTTPException(status_code=400, detail="Caminho inválido.")
    # `is_relative_to` também barra symlink apontando para fora da pasta
    if not alvo.is_relative_to(raiz):
        raise HTTPException(status_code=403, detail="Caminho fora da pasta do job.")
    if not alvo.is_file():
        raise HTTPException(status_code=404, detail="Arquivo não encontrado.")
    return alvo


def _listar_arquivos(job) -> dict:
    raiz = job.diretorio
    vazio = {"principal": None, "transcricao": [], "cortes": [], "pacote": []}
    if not raiz.exists():
        return vazio

    def descrever(c: Path) -> dict:
        return {"nome": c.name,
                "caminho": str(c.relative_to(raiz)).replace("\\", "/"),
                "tamanho": c.stat().st_size,
                "tipo": mimetypes.guess_type(c.name)[0] or "application/octet-stream"}

    principal = None
    if job.arquivo_principal and (raiz / job.arquivo_principal).is_file():
        principal = descrever(raiz / job.arquivo_principal)

    return {
        "principal": principal,
        "transcricao": [descrever(p) for p in sorted((raiz / "transcricao").glob("*"))
                        if p.is_file()],
        "cortes": [descrever(p) for p in sorted((raiz / "cortes").glob("*"))
                   if p.is_file() and p.suffix != ".json"],
        "pacote": [descrever(p) for p in sorted((raiz / "pacote").glob("*"))
                   if p.is_file() and p.suffix != ".json"],
    }


_RE_RANGE = re.compile(r"bytes=(\d*)-(\d*)")


def _resposta_com_range(caminho: Path, request: Request):
    """Responde a `Range` para o player permitir arrastar a linha do tempo."""
    tamanho = caminho.stat().st_size
    tipo = mimetypes.guess_type(caminho.name)[0] or "application/octet-stream"
    cabecalho = request.headers.get("range") if request else None

    if not cabecalho:
        return FileResponse(caminho, media_type=tipo,
                            headers={"Accept-Ranges": "bytes"})

    casado = _RE_RANGE.match(cabecalho.strip())
    if not casado:
        raise HTTPException(status_code=416, detail="Range inválido.")
    bruto_inicio, bruto_fim = casado.groups()
    if bruto_inicio:
        inicio = int(bruto_inicio)
        fim = int(bruto_fim) if bruto_fim else tamanho - 1
    else:  # sufixo: "bytes=-500" = últimos 500 bytes
        inicio, fim = max(0, tamanho - int(bruto_fim or 0)), tamanho - 1

    fim = min(fim, tamanho - 1)
    if inicio > fim or inicio >= tamanho:
        return JSONResponse(status_code=416, content={"detail": "Range fora do arquivo."},
                            headers={"Content-Range": f"bytes */{tamanho}"})

    def ler() -> Iterator[bytes]:
        restante = fim - inicio + 1
        with caminho.open("rb") as f:
            f.seek(inicio)
            while restante > 0:
                bloco = f.read(min(1024 * 256, restante))
                if not bloco:
                    break
                restante -= len(bloco)
                yield bloco

    return StreamingResponse(ler(), status_code=206, media_type=tipo, headers={
        "Content-Range": f"bytes {inicio}-{fim}/{tamanho}",
        "Accept-Ranges": "bytes", "Content-Length": str(fim - inicio + 1)})


# ----------------------------------------------------------------- rotas ---


@app.get("/api/config")
def rota_config() -> dict:
    return {"versao": __version__, "tem_ffmpeg": config.tem_ffmpeg,
            "tem_cookies": cookies.estado()["configurado"],
            "tem_whisper": config.tem_whisper, "tem_ia": config.tem_ia,
            "modelo_whisper": config.modelo_whisper,
            "modelos_whisper": list(transcritor.TAMANHOS),
            "modelo_ia": config.modelo_anthropic if config.tem_ia else "",
            "dir_dados": str(config.dir_dados), "dur_min": config.duracao_min_corte,
            "dur_max": config.duracao_max_corte, "qtd_cortes": config.qtd_cortes_padrao,
            "modos": list(baixador.MODOS)}


@app.get("/api/chave")
def rota_chave() -> dict:
    return segredos.resumo()


@app.post("/api/chave")
def rota_gravar_chave(pedido: PedidoChave) -> dict:
    chave = (pedido.chave or "").strip()
    if chave and not chave.startswith("sk-"):
        raise HTTPException(status_code=400,
                            detail="Isso não parece uma chave da Anthropic — "
                                   "ela começa com 'sk-'.")
    segredos.gravar_chave(chave)
    return segredos.resumo()


@app.get("/api/cookies")
def rota_cookies() -> dict:
    return cookies.estado()


@app.post("/api/cookies")
def rota_gravar_cookies(pedido: PedidoCookies) -> dict:
    conteudo = pedido.conteudo or ""
    if not conteudo.strip():
        return cookies.remover()
    try:
        return cookies.gravar(conteudo)
    except cookies.CookiesInvalidos as erro:
        raise HTTPException(status_code=400, detail=str(erro))


@app.delete("/api/cookies")
def rota_apagar_cookies() -> dict:
    return cookies.remover()


@app.get("/api/info")
def rota_info(url: str = Query(...)) -> dict:
    try:
        return baixador.obter_info(url)
    except baixador.PrecisaLogin as exc:
        raise HTTPException(status_code=401, detail=str(exc))
    except baixador.ErroDownload as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/jobs", status_code=201)
def rota_criar_job(pedido: PedidoJob) -> dict:
    if pedido.dur_min > pedido.dur_max:
        raise HTTPException(status_code=400,
                            detail="A duração mínima não pode ser maior que a máxima.")
    if pedido.usar_ia and not ia.disponivel():
        raise HTTPException(status_code=400,
                            detail="Cadastre a chave da Anthropic para usar a IA.")
    return gerenciador.criar(**pedido.model_dump()).para_dict(resumido=True)


@app.get("/api/jobs")
def rota_listar_jobs() -> list[dict]:
    return [j.para_dict(resumido=True) for j in gerenciador.listar()]


@app.get("/api/jobs/{id_job}")
def rota_job(id_job: str) -> dict:
    job = _job_ou_404(id_job)
    dados = job.para_dict()
    dados["arquivos"] = _listar_arquivos(job)
    return dados


@app.post("/api/jobs/{id_job}/cancelar")
def rota_cancelar(id_job: str) -> dict:
    _job_ou_404(id_job)
    if not gerenciador.cancelar(id_job):
        raise HTTPException(status_code=409, detail="Este job já terminou.")
    return {"ok": True}


@app.delete("/api/jobs/{id_job}")
def rota_remover(id_job: str) -> dict:
    _job_ou_404(id_job)
    gerenciador.remover(id_job)
    return {"ok": True}


@app.post("/api/jobs/{id_job}/pacote", status_code=202)
def rota_gerar_pacote(id_job: str) -> dict:
    job = _job_ou_404(id_job)
    if not (job.transcricao or {}).get("segmentos"):
        raise HTTPException(status_code=400,
                            detail="Este vídeo ainda não tem transcrição.")
    if not segredos.obter_chave():
        raise HTTPException(status_code=400,
                            detail="Cadastre a chave da Anthropic antes de gerar.")
    if not gerenciador.gerar_pacote(id_job):
        raise HTTPException(status_code=409, detail="O pacote já está sendo gerado.")
    return {"ok": True}


@app.post("/api/jobs/{id_job}/pacote/cancelar")
def rota_cancelar_pacote(id_job: str) -> dict:
    _job_ou_404(id_job)
    if not gerenciador.cancelar_pacote(id_job):
        raise HTTPException(status_code=409, detail="Não há pacote em geração.")
    return {"ok": True}


@app.get("/api/jobs/{id_job}/baixar")
def rota_baixar_arquivo(id_job: str, arquivo: str = Query(...)) -> FileResponse:
    """Envia como anexo — o navegador pergunta onde salvar."""
    caminho = _resolver_arquivo(id_job, arquivo)
    return FileResponse(caminho, filename=caminho.name,
                        media_type="application/octet-stream",
                        headers={"Content-Disposition":
                                 f'attachment; filename="{caminho.name}"'})


@app.get("/api/jobs/{id_job}/preview")
def rota_preview(id_job: str, arquivo: str = Query(...), request: Request = None):
    return _resposta_com_range(_resolver_arquivo(id_job, arquivo), request)


@app.get("/api/jobs/{id_job}/zip")
def rota_zip(id_job: str, apenas: str = Query("tudo")) -> StreamingResponse:
    job = _job_ou_404(id_job)
    raiz = job.diretorio
    if not raiz.exists():
        raise HTTPException(status_code=404, detail="Pasta do job não existe mais.")

    arquivos = _listar_arquivos(job)
    selecionados: list[tuple[Path, str]] = []
    for grupo in ("cortes", "transcricao", "pacote"):
        if apenas in ("tudo", grupo):
            selecionados += [(raiz / a["caminho"], f"{grupo}/{a['nome']}")
                             for a in arquivos[grupo]]
    if apenas == "tudo" and arquivos["principal"]:
        selecionados.append((raiz / arquivos["principal"]["caminho"],
                             arquivos["principal"]["nome"]))
    if not selecionados:
        raise HTTPException(status_code=404, detail="Nada para compactar ainda.")

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as zf:
        for caminho, interno in selecionados:
            if caminho.is_file():
                zf.write(caminho, interno)
    buffer.seek(0)

    nome = nome_seguro(job.titulo or job.id, limite=50) or job.id
    sufixo = "" if apenas == "tudo" else f"-{apenas}"
    return StreamingResponse(buffer, media_type="application/zip", headers={
        "Content-Disposition": f'attachment; filename="{nome}{sufixo}.zip"'})


@app.post("/api/pasta/verificar")
def rota_verificar_pasta(pedido: PedidoPasta) -> dict:
    bruto = (pedido.pasta or "").strip()
    if not bruto:
        raise HTTPException(status_code=400, detail="Informe uma pasta.")
    caminho = Path(bruto).expanduser()
    existe = caminho.is_dir()
    return {"caminho": str(caminho.resolve() if existe else caminho), "existe": existe,
            "gravavel": existe and os.access(caminho, os.W_OK),
            "sugestao_downloads": str(Path.home() / "Downloads")}


@app.post("/api/jobs/{id_job}/salvar-em")
def rota_salvar_em(id_job: str, pedido: PedidoSalvar) -> dict:
    """Copia os resultados para uma pasta escolhida na própria máquina."""
    job = _job_ou_404(id_job)
    destino_base = Path((pedido.pasta or "").strip()).expanduser()
    if not destino_base.is_dir():
        raise HTTPException(status_code=400, detail=f"Pasta inexistente: {destino_base}")
    if not os.access(destino_base, os.W_OK):
        raise HTTPException(status_code=403, detail=f"Sem permissão em {destino_base}")

    pasta = destino_base / (nome_seguro(job.titulo or job.id, limite=60) or job.id)
    pasta.mkdir(parents=True, exist_ok=True)
    arquivos, raiz, copiados = _listar_arquivos(job), job.diretorio, []

    def copiar(origem: Path, subpasta: str = "") -> None:
        alvo_dir = pasta / subpasta if subpasta else pasta
        alvo_dir.mkdir(parents=True, exist_ok=True)
        alvo = alvo_dir / origem.name
        shutil.copy2(origem, alvo)
        copiados.append(str(alvo))

    if "principal" in pedido.incluir and arquivos["principal"]:
        copiar(raiz / arquivos["principal"]["caminho"])
    for grupo in ("transcricao", "cortes", "pacote"):
        if grupo in pedido.incluir:
            for item in arquivos[grupo]:
                copiar(raiz / item["caminho"], grupo)

    if not copiados:
        raise HTTPException(status_code=404, detail="Não havia arquivos para copiar.")
    return {"ok": True, "pasta": str(pasta), "arquivos": copiados, "total": len(copiados)}


# ------------------------------------------------------------- interface ---

if DIR_WEB.is_dir():
    app.mount("/estatico", StaticFiles(directory=DIR_WEB), name="estatico")


@app.get("/", response_class=HTMLResponse)
def rota_raiz() -> HTMLResponse:
    """Serve a interface sempre atual.

    Sem isto, atualizar o aplicativo não atualizava a tela: o navegador seguia
    executando o JavaScript que tinha em cache, e as novidades não apareciam.
    """
    indice = DIR_WEB / "index.html"
    if not indice.is_file():
        return HTMLResponse("<h1>Interface não encontrada</h1>", status_code=500)

    pagina = indice.read_text(encoding="utf-8")
    for arquivo in ("app.js", "estilo.css"):
        pagina = pagina.replace(f"/estatico/{arquivo}",
                                f"/estatico/{arquivo}?v={__version__}")
    # a versão no título denuncia de imediato uma janela velha esquecida aberta
    pagina = pagina.replace("<title>", f"<title>[{__version__}] ", 1)
    return HTMLResponse(pagina, headers={"Cache-Control": "no-store, must-revalidate",
                                         "Pragma": "no-cache"})
