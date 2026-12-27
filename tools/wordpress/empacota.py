#!/usr/bin/env python3
"""empacota — gera o zip instalável do plugin WordPress "Space Today Newsletter".

Uso:
  python3 tools/wordpress/empacota.py --saida <arquivo.zip>

O que faz:
  junta tools/wordpress/space-today-newsletter/ num zip com a pasta space-today-newsletter/ na raiz,
  pronto para Plugins > Adicionar novo > Enviar plugin. O zip é determinístico: os mesmos arquivos
  geram sempre os mesmos bytes (entradas em ordem alfabética, data fixa, permissões fixas 644/755,
  compressão deflate nível 9), e o programa imprime o sha256 dele.
  Antes de empacotar, confere que a versão do cabeçalho do plugin (Version) é a mesma da constante
  VERSAO e do "Stable tag" do readme.txt.

O que NÃO faz:
  não leva arquivos ocultos (nome começado por ponto), caches (__pycache__, *.pyc) nem cópias de
  editor (*~, *.swp, *.bak); não instala nada em site nenhum.

Opções:
  --saida ARQUIVO   caminho do zip a gravar (a pasta precisa existir; um zip antigo é substituído)

Códigos de saída: 0 deu certo; 2 erro de uso ou de conferência (versões divergentes, pasta ausente).
"""
import argparse
import hashlib
import os
import re
import sys
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
NOME = "space-today-newsletter"
ORIGEM = os.path.join(AQUI, NOME)
DATA_FIXA = (2026, 1, 1, 0, 0, 0)
IGNORAR = re.compile(r"(^\.|~$|\.swp$|\.bak$|\.pyc$|^__pycache__$)")


def arquivos_do_plugin():
    """Lista (caminho no zip, caminho no disco) de cada arquivo, em ordem."""
    lista = []
    for raiz, pastas, nomes in os.walk(ORIGEM):
        pastas[:] = sorted(p for p in pastas if not IGNORAR.search(p))
        for nome in sorted(nomes):
            if IGNORAR.search(nome):
                continue
            disco = os.path.join(raiz, nome)
            rel = os.path.relpath(disco, ORIGEM).replace(os.sep, "/")
            lista.append((NOME + "/" + rel, disco))
    return sorted(lista)


def conferir_versoes():
    """Devolve a versão, se cabeçalho, constante e readme concordam; senão, termina com código 2."""
    with open(os.path.join(ORIGEM, NOME + ".php"), encoding="utf-8") as f:
        php = f.read()
    with open(os.path.join(ORIGEM, "readme.txt"), encoding="utf-8") as f:
        readme = f.read()
    cabecalho = re.search(r"^\s*\*\s*Version:\s*(\S+)", php, re.M)
    constante = re.search(r"const VERSAO\s*=\s*'([^']+)'", php)
    estavel = re.search(r"^Stable tag:\s*(\S+)", readme, re.M)
    versoes = {
        "cabeçalho Version": cabecalho.group(1) if cabecalho else None,
        "constante VERSAO": constante.group(1) if constante else None,
        "Stable tag do readme.txt": estavel.group(1) if estavel else None,
    }
    if None in versoes.values() or len(set(versoes.values())) != 1:
        print("empacota: versões divergentes ou ausentes: " + "; ".join(f"{k} = {v}" for k, v in versoes.items()), file=sys.stderr)
        sys.exit(2)
    return versoes["cabeçalho Version"]


def entrada(nome, pasta=False):
    """ZipInfo com data, sistema e permissões fixos."""
    info = zipfile.ZipInfo(nome, date_time=DATA_FIXA)
    info.create_system = 3  # Unix: as permissões abaixo valem ao descompactar
    if pasta:
        info.external_attr = (0o40755 << 16) | 0x10
        info.compress_type = zipfile.ZIP_STORED
    else:
        info.external_attr = 0o100644 << 16
        info.compress_type = zipfile.ZIP_DEFLATED
    return info


def main():
    ap = argparse.ArgumentParser(description="Gera o zip instalável do plugin Space Today Newsletter.")
    ap.add_argument("--saida", required=True, help="caminho do zip a gravar")
    args = ap.parse_args()

    if not os.path.isdir(ORIGEM):
        print(f"empacota: pasta do plugin não encontrada: {ORIGEM}", file=sys.stderr)
        sys.exit(2)
    saida = os.path.abspath(args.saida)
    if not os.path.isdir(os.path.dirname(saida)):
        print(f"empacota: a pasta de saída não existe: {os.path.dirname(saida)}", file=sys.stderr)
        sys.exit(2)
    versao = conferir_versoes()
    arquivos = arquivos_do_plugin()

    pastas = {NOME + "/"}
    for nome, _ in arquivos:
        partes = nome.split("/")[:-1]
        for i in range(1, len(partes) + 1):
            pastas.add("/".join(partes[:i]) + "/")

    tmp = saida + ".tmp"
    with zipfile.ZipFile(tmp, "w") as z:
        itens = [(p, None) for p in pastas] + arquivos
        for nome, disco in sorted(itens):
            if disco is None:
                z.writestr(entrada(nome, pasta=True), b"")
            else:
                with open(disco, "rb") as f:
                    z.writestr(entrada(nome), f.read(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    os.replace(tmp, saida)

    with open(saida, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    print(f"{saida}: plugin {NOME} {versao}, {len(arquivos)} arquivo(s), {os.path.getsize(saida)} bytes, sha256 {sha}")


if __name__ == "__main__":
    main()
