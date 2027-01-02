"""Guarda a chave da API no computador do usuário.

Um aplicativo aberto por duplo clique não herda variáveis de ambiente, então
pedir `export ANTHROPIC_API_KEY=...` seria pedir justamente o que este projeto
evita. A chave é gravada num arquivo só do dono, ao lado dos downloads.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .config import config


def _caminho() -> Path:
    return config.dir_dados.parent / "configuracao.json"


def carregar() -> dict:
    try:
        return json.loads(_caminho().read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def gravar_chave(chave: str) -> None:
    """Grava a chave com permissão restrita ao dono (0600)."""
    chave = (chave or "").strip()
    alvo = _caminho()
    alvo.parent.mkdir(parents=True, exist_ok=True)

    dados = carregar()
    anterior = str(dados.get("anthropic_api_key") or "")
    if chave:
        dados["anthropic_api_key"] = chave
    else:
        dados.pop("anthropic_api_key", None)
        # limpar o arquivo precisa limpar também o que este processo pôs no
        # ambiente; uma chave exportada pelo usuário é preservada
        if anterior and os.environ.get("ANTHROPIC_API_KEY", "") == anterior:
            os.environ.pop("ANTHROPIC_API_KEY", None)

    alvo.write_text(json.dumps(dados, indent=2), encoding="utf-8")
    try:
        os.chmod(alvo, 0o600)
    except OSError:
        pass  # sistemas de arquivos sem permissão POSIX
    aplicar_ao_ambiente()


def obter_chave() -> str:
    """A chave em uso: a do ambiente tem prioridade sobre a gravada."""
    do_ambiente = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    return do_ambiente or str(carregar().get("anthropic_api_key") or "").strip()


def aplicar_ao_ambiente() -> bool:
    chave = obter_chave()
    if chave:
        os.environ["ANTHROPIC_API_KEY"] = chave
        return True
    return False


def resumo() -> dict:
    """Estado da chave para a interface — nunca devolve a chave inteira."""
    chave = obter_chave()
    if not chave:
        return {"configurada": False, "final": "", "do_ambiente": False}
    return {"configurada": True, "final": chave[-4:],
            "do_ambiente": bool(os.environ.get("ANTHROPIC_API_KEY", "").strip()
                                and not carregar().get("anthropic_api_key"))}
