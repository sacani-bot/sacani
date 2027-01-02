#!/usr/bin/env python3
"""Monta os pacotes prontos para uso: Windows e macOS.

    python3 empacotar.py            # os dois
    python3 empacotar.py windows
    python3 empacotar.py mac

O pacote .app do macOS não é um binário compilado: é uma estrutura de pastas
com um Info.plist, e por isso pode ser montada em qualquer sistema, desde que o
bit de execução do lançador sobreviva ao zip.
"""

from __future__ import annotations

import io
import plistlib
import shutil
import struct
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from app import __version__ as VERSAO  # noqa: E402

CODIGO = ["app", "web", "requirements-nucleo.txt", "requirements.txt", "LEIAME.md"]
EXCLUIR = {"__pycache__", ".pytest_cache", "data", ".venv", ".git", "dist"}
FATIAS_ICNS = [(b"ic11", 32), (b"ic12", 64), (b"ic07", 128), (b"ic13", 256),
               (b"ic08", 256), (b"ic14", 512), (b"ic09", 512), (b"ic10", 1024)]


def copiar_codigo(destino: Path) -> None:
    destino.mkdir(parents=True, exist_ok=True)

    def ignorar(_d, nomes):
        return [n for n in nomes if n in EXCLUIR or n.endswith(".pyc")]

    for item in CODIGO:
        origem = RAIZ / item
        if not origem.exists():
            continue
        if origem.is_dir():
            shutil.copytree(origem, destino / item, ignore=ignorar, dirs_exist_ok=True)
        else:
            shutil.copy2(origem, destino / item)


def compactar(itens: list[tuple[Path, str]], alvo: Path) -> Path:
    """Zip com o bit de execução preservado: sem ele o Finder recusa o .app."""
    alvo.parent.mkdir(parents=True, exist_ok=True)
    alvo.unlink(missing_ok=True)
    with zipfile.ZipFile(alvo, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for caminho, interno in itens:
            if not caminho.is_file():
                continue
            info = zipfile.ZipInfo(interno)
            info.date_time = (2027, 1, 1, 12, 0, 0)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = ((0o755 if caminho.stat().st_mode & 0o111 else 0o644) << 16)
            zf.writestr(info, caminho.read_bytes())
    return alvo


def arvore(pasta: Path, prefixo: str) -> list[tuple[Path, str]]:
    return [(p, f"{prefixo}/{p.relative_to(pasta).as_posix()}")
            for p in sorted(pasta.rglob("*")) if p.is_file()]


LEIAME_WINDOWS = """ESTUDIO DE CORTES - como abrir no Windows
=========================================

1. De dois cliques em  INICIAR.bat

   E so isso. Nao precisa instalar mais nada nem digitar comando nenhum.

2. SE APARECER "O Windows protegeu o seu computador":
   Clique em "Mais informacoes" e depois em "Executar assim mesmo".
   Isso acontece com todo arquivo baixado da internet.

3. Uma janela preta abre com texto rolando - e normal. Logo o navegador
   abre sozinho com uma barra de progresso. A primeira vez leva alguns
   minutos; depois abre em cerca de um segundo.

DEIXE A JANELA PRETA ABERTA enquanto estiver usando.

SE PEDIR O PYTHON: o proprio INICIAR tenta instalar. Se nao conseguir,
abre a pagina de download. Marque "Add python.exe to PATH" na primeira
tela do instalador.
"""

LEIAME_MAC = """ESTUDIO DE CORTES - como abrir no Mac
=====================================

1. NA PRIMEIRA VEZ: clique com o BOTAO DIREITO no icone e escolha "Abrir".
   Depois clique em "Abrir" de novo na janela que aparecer.

   Se o Mac ainda recusar: Ajustes do Sistema -> Privacidade e Seguranca,
   role ate o fim e clique em "Abrir Assim Mesmo". So na primeira vez.

2. O navegador abre sozinho com uma barra de progresso. A primeira
   abertura leva alguns minutos; depois abre em um segundo.
"""


def montar_windows(saida: Path) -> Path:
    # a versão no nome evita que uma extração nova conviva em silêncio com a
    # antiga — foi assim que o usuário ficou preso numa versão velha
    pasta = saida / f"EstudioDeCortes-{VERSAO}"
    shutil.rmtree(pasta, ignore_errors=True)
    pasta.mkdir(parents=True)
    copiar_codigo(pasta)
    shutil.copy2(RAIZ / "INICIAR.bat", pasta / "INICIAR.bat")
    (pasta / "LEIA-ME PRIMEIRO.txt").write_text(LEIAME_WINDOWS, encoding="utf-8")
    alvo = compactar(arvore(pasta, f"EstudioDeCortes-{VERSAO}"),
                     saida / f"EstudioDeCortes-windows-v{VERSAO}.zip")
    print(f"Windows: {alvo.name}  ({sum(1 for _ in pasta.rglob('*') if _.is_file())} "
          f"arquivos, {alvo.stat().st_size/1024:.0f} KB)")
    return alvo


def desenhar_icone(lado: int):
    """Tira de filme clara sobre quadrado âmbar de cantos arredondados."""
    from PIL import Image, ImageDraw

    escala = 4                      # desenha grande e reduz: antisserrilhado de graça
    L = lado * escala
    imagem = Image.new("RGBA", (L, L), (0, 0, 0, 0))
    pincel = ImageDraw.Draw(imagem)

    topo, base = (240, 160, 60), (180, 90, 6)
    fundo = Image.new("RGB", (1, L))
    for y in range(L):
        t = y / max(1, L - 1)
        fundo.putpixel((0, y), tuple(round(topo[c] + (base[c] - topo[c]) * t)
                                     for c in range(3)))
    fundo = fundo.resize((L, L))
    mascara = Image.new("L", (L, L), 0)
    ImageDraw.Draw(mascara).rounded_rectangle([0, 0, L - 1, L - 1],
                                              radius=int(L * 0.223), fill=255)
    imagem.paste(fundo, (0, 0), mascara)

    branco = (255, 252, 245, 236)
    margem, altura = L * 0.20, L * 0.50
    largura = L - 2 * margem
    topo_tira = (L - altura) / 2
    trilho = altura * 0.19
    for y0 in (topo_tira, topo_tira + altura - trilho):
        pincel.rounded_rectangle([margem, y0, margem + largura, y0 + trilho],
                                 radius=trilho * 0.28, fill=branco)
    passo, lado_furo = largura / 4, trilho * 0.46
    for i in range(4):
        cx = margem + passo * (i + 0.5)
        for cy in (topo_tira + trilho / 2, topo_tira + altura - trilho / 2):
            pincel.rounded_rectangle([cx - lado_furo / 2, cy - lado_furo / 2,
                                      cx + lado_furo / 2, cy + lado_furo / 2],
                                     radius=lado_furo * 0.3, fill=(150, 74, 4, 255))
    janela_topo = topo_tira + trilho * 1.32
    janela_alt = altura - trilho * 2.64
    vao = largura * 0.055
    janela_larg = (largura - vao) / 2
    for i in range(2):
        x0 = margem + i * (janela_larg + vao)
        pincel.rounded_rectangle([x0, janela_topo, x0 + janela_larg, janela_topo + janela_alt],
                                 radius=L * 0.018, fill=branco)
    return imagem.resize((lado, lado), Image.LANCZOS)


def montar_icns(destino: Path) -> Path:
    """Cabeçalho 'icns' seguido de fatias PNG tipadas, uma por tamanho."""
    partes, cache = [], {}
    for tipo, lado in FATIAS_ICNS:
        if lado not in cache:
            buffer = io.BytesIO()
            desenhar_icone(lado).save(buffer, format="PNG", optimize=True)
            cache[lado] = buffer.getvalue()
        png = cache[lado]
        partes.append(tipo + struct.pack(">I", len(png) + 8) + png)
    corpo = b"".join(partes)
    destino.write_bytes(b"icns" + struct.pack(">I", len(corpo) + 8) + corpo)
    return destino


def montar_mac(saida: Path) -> Path:
    nome = f"Estúdio de Cortes {VERSAO}"
    pacote = saida / f"{nome}.app"
    shutil.rmtree(pacote, ignore_errors=True)
    conteudo = pacote / "Contents"
    (conteudo / "MacOS").mkdir(parents=True)
    recursos = conteudo / "Resources"
    recursos.mkdir(parents=True)

    (conteudo / "Info.plist").write_bytes(plistlib.dumps({
        "CFBundleName": nome, "CFBundleDisplayName": nome,
        "CFBundleIdentifier": "com.estudiodecortes.app",
        "CFBundleVersion": VERSAO, "CFBundleShortVersionString": VERSAO,
        "CFBundleExecutable": "EstudioDeCortes", "CFBundleIconFile": "icone.icns",
        "CFBundlePackageType": "APPL", "CFBundleInfoDictionaryVersion": "6.0",
        "LSMinimumSystemVersion": "10.15", "NSHighResolutionCapable": True}))
    (conteudo / "PkgInfo").write_text("APPL????", encoding="utf-8")

    executavel = conteudo / "MacOS" / "EstudioDeCortes"
    executavel.write_text((RAIZ / "INICIAR-MAC.sh").read_text(encoding="utf-8"),
                          encoding="utf-8")
    executavel.chmod(0o755)

    montar_icns(recursos / "icone.icns")
    copiar_codigo(recursos)

    leiame = saida / "LEIA-ME PRIMEIRO.txt"
    leiame.write_text(LEIAME_MAC, encoding="utf-8")
    alvo = compactar(arvore(pacote, f"{nome}.app") + [(leiame, "LEIA-ME PRIMEIRO.txt")],
                     saida / f"EstudioDeCortes-mac-v{VERSAO}.zip")
    print(f"macOS:   {alvo.name}  ({sum(1 for _ in pacote.rglob('*') if _.is_file())} "
          f"arquivos, {alvo.stat().st_size/1024:.0f} KB)")
    return alvo


def main() -> None:
    alvo = (sys.argv[1] if len(sys.argv) > 1 else "tudo").lower()
    saida = RAIZ / "dist"
    saida.mkdir(exist_ok=True)
    print(f"Estúdio de Cortes v{VERSAO}\n")
    if alvo in ("windows", "win", "tudo"):
        montar_windows(saida)
    if alvo in ("mac", "macos", "tudo"):
        montar_mac(saida)


if __name__ == "__main__":
    main()
