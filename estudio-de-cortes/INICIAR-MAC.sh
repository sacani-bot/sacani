#!/bin/bash
# Executável do pacote .app. Roda no duplo clique no Finder.
PACOTE="$(cd "$(dirname "$0")/../.." && pwd)"
CODIGO="$PACOTE/Contents/Resources"

# O Finder abre aplicativos com um PATH mínimo; o Homebrew some daqui.
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"

avisar() {
  /usr/bin/osascript -e "display dialog \"$1\" with title \"Estúdio de Cortes\" \
    buttons {\"$2\", \"Agora não\"} default button 1 with icon caution" \
    -e 'if button returned of result is not "Agora não" then return "ok"' 2>/dev/null
}

# O instalador do python.org, o Homebrew e as ferramentas da Apple colocam o
# Python em lugares diferentes; o glob cobre qualquer versão do framework.
CANDIDATOS=(
  /opt/homebrew/bin/python3
  /usr/local/bin/python3
  /Library/Frameworks/Python.framework/Versions/Current/bin/python3
  /Library/Frameworks/Python.framework/Versions/3.*/bin/python3
  "$(command -v python3 2>/dev/null)"
  /usr/bin/python3
)

PYTHON=""
for candidato in "${CANDIDATOS[@]}"; do
  [ -x "$candidato" ] || continue
  if "$candidato" -c 'import sys,venv; sys.exit(0 if sys.version_info>=(3,9) else 1)' 2>/dev/null; then
    PYTHON="$candidato"; break
  fi
done

if [ -z "$PYTHON" ]; then
  RESPOSTA=$(avisar "O Estúdio de Cortes precisa do Python, que não está instalado neste Mac.\n\nSe o macOS acabou de oferecer para instalar as Ferramentas de Linha de Comando, aceite — depois é só abrir o aplicativo de novo.\n\nSe não apareceu nada, eu abro a página oficial de download para você." "Abrir a página")
  [ "$RESPOSTA" = "ok" ] && open "https://www.python.org/downloads/macos/"
  exit 1
fi

cd "$CODIGO" || exit 1
exec "$PYTHON" "$CODIGO/app/lancador.py"
