"""Uma versão só: a nova fecha a antiga, traz os artigos dela e apaga o programa velho.

Suba VERSAO a cada entrega. Só sai quem tem número menor; de arquivos, só os que vieram com o aplicativo.
"""
import json, re, shutil, socket, urllib.request
from pathlib import Path

import psutil

from . import config

VERSAO = 4
SINAL = "Leitor de Artigos: servidor local"


def e_leitor(pasta):
    try:
        return (pasta / "leitor/projeto.py").is_file() and SINAL in (pasta / "servidor.py").read_text("utf-8")[:300]
    except (OSError, ValueError):
        return False


def versao_da(pasta):
    try:
        return int(re.search(r"^VERSAO = (\d+)", (pasta / "leitor/unica.py").read_text("utf-8"), re.M)[1])
    except (OSError, ValueError, TypeError):
        return 0


def _pergunta(porta):
    """None: porta livre. Número: versão do Leitor que está nela. -1: outro programa ou versão antiga."""
    with socket.socket() as s:
        s.settimeout(1)
        if s.connect_ex(("127.0.0.1", porta)):
            return None
    try:
        abre = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
        with abre(f"http://127.0.0.1:{porta}/api/marca", timeout=3) as r:
            return int(json.load(r)["versao"])
    except (OSError, ValueError, KeyError, TypeError):
        return -1


def ja_aberta(porta):
    """Porta em que esta versão, ou uma mais nova, já está aberta."""
    return next((p for p in range(porta, porta + 20) if (_pergunta(p) or -1) >= VERSAO), None)


def porta_livre(porta):
    for p in range(porta, porta + 20):
        if _pergunta(p) is None:
            return p
    raise SystemExit("Não achei um endereço livre. Reinicie o computador e abra de novo.")


def fecha_antigas():
    """Encerra os servidores do Leitor desta pessoa, menos este, e devolve as pastas deles."""
    eu = psutil.Process()
    poupa, alvos, pastas = {eu.pid, *(p.pid for p in eu.parents())}, [], set()
    for p in psutil.process_iter():
        try:
            if p.pid in poupa or not any(Path(a).name == "servidor.py" for a in p.cmdline()[1:]):
                continue
            pasta = Path(p.cwd())
            if e_leitor(pasta):
                pastas.add(pasta.resolve())
                alvos += [p, *p.children(recursive=True)]
        except (psutil.Error, OSError):
            continue
    for p in alvos:
        try:
            p.kill()
        except psutil.Error:
            pass
    psutil.wait_procs(alvos, timeout=8)
    return pastas


def vizinhas(raiz):
    """Cópias descompactadas ao lado desta (o Windows costuma criar uma pasta dentro de outra)."""
    achadas = list(raiz.parent.glob("leitor-artigos*"))
    if raiz.parent.name.startswith("leitor-artigos"):
        achadas += [*raiz.parent.parent.glob("leitor-artigos*"), *raiz.parent.parent.glob("leitor-artigos*/leitor-artigos*")]
    return {p.resolve() for p in achadas if p.is_dir() and not p.is_symlink() and e_leitor(p)}


def traz_dados(origem, destino):
    """Move os artigos e os ajustes. Devolve quantos artigos vieram; nada que já exista no destino é trocado."""
    n = 0
    if not origem.is_dir() or origem.resolve() == destino.resolve():
        return n
    (destino / "projetos").mkdir(parents=True, exist_ok=True)
    for p in sorted((origem / "projetos").glob("*")):
        alvo = destino / "projetos" / p.name
        if p.is_dir() and not alvo.exists():
            shutil.move(str(p), str(alvo))
            n += 1
    if (origem / "config.json").is_file() and not (destino / "config.json").exists():
        shutil.move(str(origem / "config.json"), str(destino / "config.json"))
    return n


def apaga_programa(velha, raiz):
    """Apaga só o que veio com o aplicativo ou foi instalado por ele; arquivo da pessoa fica, e a pasta também."""
    if any((p / ".git").exists() for p in (velha, *velha.parents)):      # cópia de desenvolvimento
        return
    for d in (".venv", ".uv"):
        shutil.rmtree(velha / d, ignore_errors=True)
    for c in [*velha.rglob("__pycache__")]:
        shutil.rmtree(c, ignore_errors=True)
    meus = [f.relative_to(raiz) for f in raiz.rglob("*") if f.is_file() and f.relative_to(raiz).parts[0] not in (".venv", ".uv", "dados")]
    for f in meus:
        try:
            (velha / f).unlink(missing_ok=True)
        except OSError:
            pass
    (velha / "dados/config.tmp").unlink(missing_ok=True)
    for d in sorted([p for p in velha.rglob("*") if p.is_dir()], reverse=True) + [velha]:
        try:
            d.rmdir()                      # só sai se estiver vazia
        except OSError:
            pass


def assume(raiz=config.RAIZ, destino=config.DADOS):
    pastas = fecha_antigas() | vizinhas(raiz)
    raiz, vieram, sairam = raiz.resolve(), traz_dados(raiz / "dados", destino), 0
    for velha in pastas - {raiz}:
        if raiz.is_relative_to(velha) or versao_da(velha) >= VERSAO:
            continue
        try:
            vieram += traz_dados(velha / "dados", destino)
        except OSError as e:               # sem trazer tudo, não apaga nada
            print(f"  Não consegui trazer os artigos de {velha}: {e}. Ela foi mantida.")
            continue
        apaga_programa(velha, raiz)
        sairam += 1
    if sairam:
        print(f"\n  Versão antiga fechada e apagada. Artigos trazidos: {vieram}.")
