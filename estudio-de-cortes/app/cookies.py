"""Cookies do YouTube guardados pelo próprio aplicativo.

Quando o YouTube exige login, o caminho que funciona é mandar os cookies de uma
sessão já autenticada. Ler isso do navegador automaticamente falha com
frequência — o Chrome mantém o banco travado enquanto está aberto, e ele está
aberto justamente para usar este aplicativo. Então o usuário cola o conteúdo
aqui e o aplicativo guarda no lugar certo, sem pedir que ele ache pasta nenhuma.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

from .config import config

NOME = "cookies.txt"
DOMINIOS = ("youtube.com", "google.com", "youtu.be")
# Netscape: domínio, flag, caminho, seguro, validade, nome, valor
_RE_LINHA = re.compile(r"^[^\s#][^\t]*\t\S+\t\S+\t\S+\t\S+\t\S+\t")


class CookiesInvalidos(ValueError):
    pass


def caminho() -> Path:
    return config.dir_dados.parent / NOME


def _conferir(texto: str) -> tuple[int, list[str]]:
    """Valida o formato antes de gravar: erro aqui é muito mais fácil de ler
    do que uma recusa do YouTube três minutos depois."""
    linhas = [l for l in (texto or "").replace("\r\n", "\n").split("\n")
              if l.strip() and not l.lstrip().startswith("#")]
    if not linhas:
        raise CookiesInvalidos(
            "O texto está vazio. Cole o conteúdo inteiro do arquivo cookies.txt, "
            "começando pela linha '# Netscape HTTP Cookie File'.")

    validas = [l for l in linhas if _RE_LINHA.match(l)]
    if not validas:
        raise CookiesInvalidos(
            "Isso não parece um cookies.txt. O arquivo certo tem uma linha por "
            "cookie, com as colunas separadas por tabulação. Use uma extensão "
            "que exporte no formato Netscape.")

    dominios = sorted({l.split("\t", 1)[0].lstrip(".").lower() for l in validas})
    if not any(d.endswith(DOMINIOS) for d in dominios):
        raise CookiesInvalidos(
            "Não há cookies do YouTube aqui. Exporte com a aba do YouTube "
            f"aberta e logada. Encontrei: {', '.join(dominios[:6])}.")
    return len(validas), dominios


def gravar(texto: str) -> dict:
    total, dominios = _conferir(texto)
    destino = caminho()
    destino.parent.mkdir(parents=True, exist_ok=True)
    if not texto.lstrip().startswith("#"):
        texto = "# Netscape HTTP Cookie File\n" + texto
    destino.write_text(texto.replace("\r\n", "\n").rstrip() + "\n", encoding="utf-8")
    try:
        destino.chmod(0o600)        # é credencial: não fica legível para todos
    except OSError:
        pass
    return estado()


def remover() -> dict:
    try:
        caminho().unlink()
    except OSError:
        pass
    return estado()


def estado() -> dict:
    arquivo = caminho()
    if not arquivo.is_file() or arquivo.stat().st_size == 0:
        return {"configurado": False, "total": 0, "quando": "", "caminho": str(arquivo)}
    try:
        total, _ = _conferir(arquivo.read_text(encoding="utf-8", errors="replace"))
    except (CookiesInvalidos, OSError):
        total = 0
    quando = datetime.fromtimestamp(arquivo.stat().st_mtime, timezone.utc)
    return {"configurado": total > 0, "total": total,
            "quando": quando.astimezone().strftime("%d/%m/%Y às %H:%M"),
            "caminho": str(arquivo)}


def usavel() -> Path | None:
    arquivo = caminho()
    return arquivo if arquivo.is_file() and arquivo.stat().st_size > 0 else None
