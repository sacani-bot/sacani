"""Preferências do aplicativo, guardadas só nesta máquina (pasta Leitor de Artigos, na pasta da pessoa)."""
import json, os, threading
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
DADOS = Path(os.environ.get("LEITOR_DADOS", Path.home() / "Leitor de Artigos"))
PROJETOS = DADOS / "projetos"
ARQ = DADOS / "config.json"
_trava = threading.Lock()

PADRAO = {
    "motor": "auto",                       # auto | assinatura (Claude Code) | api
    "modelo": "claude-opus-5-6",
    "chave_anthropic": "",
    "imagens": "nenhum",                   # nenhum | gemini | openai
    "chave_gemini": "", "modelo_gemini": "gemini-3-pro-image",
    "chave_openai": "", "modelo_openai": "gpt-image-2.6-sunburst",
    "paralelo": 8,
    "palavras_roteiro": 1300,
    "imagens_ia": 14,
}
SEGREDOS = ("chave_anthropic", "chave_gemini", "chave_openai")


def ler():
    try:
        salvo = json.loads(ARQ.read_text("utf-8"))
    except (OSError, ValueError):
        salvo = {}
    return {**PADRAO, **{k: v for k, v in salvo.items() if k in PADRAO}}


def gravar(novos):
    with _trava:
        atual = ler()
        for k, v in novos.items():
            if k not in PADRAO or v is None:
                continue
            if k in SEGREDOS and v == "":      # campo vazio mantém a chave guardada
                continue
            if isinstance(PADRAO[k], int):
                v = int(v)
            atual[k] = "" if v == "APAGAR" and k in SEGREDOS else v
        atual["paralelo"] = max(1, min(12, atual["paralelo"]))
        atual["palavras_roteiro"] = max(400, min(6000, atual["palavras_roteiro"]))
        atual["imagens_ia"] = max(4, min(24, atual["imagens_ia"]))
        DADOS.mkdir(parents=True, exist_ok=True)
        tmp = ARQ.with_suffix(".tmp")
        with open(os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as f:
            json.dump(atual, f, ensure_ascii=False, indent=1)
        os.replace(tmp, ARQ)
        return atual


def publica():
    """Configuração sem as chaves: a interface só fica sabendo se cada uma existe."""
    c = ler()
    return {k: v for k, v in c.items() if k not in SEGREDOS} | {"tem_" + k: bool(c[k]) for k in SEGREDOS}
