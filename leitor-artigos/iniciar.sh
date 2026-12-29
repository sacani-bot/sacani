#!/bin/bash
# Prepara tudo na primeira vez (alguns minutos) e abre o aplicativo no navegador.
cd "$(dirname "$0")" || exit 1
PY=""
for p in python3.13 python3.12 python3.11 python3.10 python3; do
  if command -v $p >/dev/null 2>&1 && $p -c 'import sys; sys.exit(sys.version_info < (3,10))' 2>/dev/null; then PY=$p; break; fi
done
if [ -z "$PY" ]; then echo "Instale o Python 3.10 ou mais novo em https://www.python.org/downloads/ e abra de novo."; read -r -p "Enter para fechar"; exit 1; fi
[ -x .venv/bin/python ] || "$PY" -m venv .venv || { read -r -p "Não consegui criar o ambiente do Python. Enter para fechar"; exit 1; }
if ! cmp -s requirements.txt .venv/instalado.txt; then
  echo "Instalando os componentes (só na primeira vez)..."
  .venv/bin/python -m pip install -q --upgrade pip
  .venv/bin/python -m pip install -q -r requirements.txt || { read -r -p "A instalação falhou. Confira a internet. Enter para fechar"; exit 1; }
  .venv/bin/python -c 'from leitor import navegador; navegador.rodar({"tipo":"teste"},60)' 2>/dev/null || .venv/bin/python -m playwright install chromium
  cp requirements.txt .venv/instalado.txt
fi
exec .venv/bin/python servidor.py "$@"
