@echo off
rem Duplo clique no Windows. Prepara tudo na primeira vez e abre o aplicativo no navegador.
chcp 65001 >nul
cd /d "%~dp0"
set "PY="
py -3 -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>nul && set "PY=python"
if not defined PY echo Instale o Python 3.10 ou mais novo em https://www.python.org/downloads/ e marque "Add python.exe to PATH".& pause & exit /b 1
if not exist .venv\Scripts\python.exe %PY% -m venv .venv
fc /b requirements.txt .venv\instalado.txt >nul 2>nul && goto roda
echo Instalando os componentes, so na primeira vez...
.venv\Scripts\python.exe -m pip install -q --upgrade pip
.venv\Scripts\python.exe -m pip install -q -r requirements.txt
if errorlevel 1 echo A instalacao falhou. Confira a internet.& pause & exit /b 1
.venv\Scripts\python.exe -c "from leitor import navegador; navegador.rodar({'tipo':'teste'},60)" >nul 2>nul
if errorlevel 1 .venv\Scripts\python.exe -m playwright install chromium
copy /y requirements.txt .venv\instalado.txt >nul
:roda
.venv\Scripts\python.exe servidor.py
pause
