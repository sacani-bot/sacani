#!/bin/bash
# Prepara tudo na primeira vez (alguns minutos) e abre o aplicativo no navegador. Não precisa instalar nada antes.
cd "$(dirname "$0")" || exit 1
para() { echo; read -r -p "$1 Enter para fechar"; exit 1; }
if ! .venv/bin/python -c '' 2>/dev/null; then
  rm -rf .venv
  PY=""
  for p in python3.13 python3.12 python3.11 python3.10 python3; do
    c=$(command -v $p) || continue
    # no Mac sem as ferramentas da Apple, /usr/bin/python3 só abre uma janela pedindo para instalar coisas
    [ "$c" = /usr/bin/python3 ] && [ "$(uname)" = Darwin ] && ! xcode-select -p >/dev/null 2>&1 && continue
    if "$c" -c 'import sys, ensurepip; sys.exit(sys.version_info < (3,10))' 2>/dev/null; then PY=$c; break; fi
  done
  if [ -n "$PY" ]; then "$PY" -m venv .venv || para "Não consegui criar o ambiente do Python."
  else
    echo "Baixando o Python só para este aplicativo..."
    export UV_UNMANAGED_INSTALL="$PWD/.uv" UV_PYTHON_INSTALL_DIR="$PWD/.uv/python"
    [ -x .uv/uv ] || curl -LsSf https://astral.sh/uv/install.sh | sh
    .uv/uv venv -q --seed --python 3.12 .venv || para "Não consegui baixar o Python. Confira a internet."
  fi
fi
if ! cmp -s requirements.txt .venv/instalado.txt; then
  echo "Instalando os componentes (só na primeira vez, alguns minutos)..."
  .venv/bin/python -m pip install -q --upgrade pip
  .venv/bin/python -m pip install -q -r requirements.txt || para "A instalação falhou. Confira a internet."
  .venv/bin/python -c 'from leitor import navegador; navegador.rodar({"tipo":"teste"},60)' 2>/dev/null || .venv/bin/python -m playwright install chromium
  cp requirements.txt .venv/instalado.txt
fi
exec .venv/bin/python servidor.py "$@"
