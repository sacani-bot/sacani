@echo off
rem Duplo clique no Windows. Prepara tudo na primeira vez e abre o aplicativo no navegador. Nao precisa instalar nada antes.
chcp 65001 >nul
cd /d "%~dp0"
.venv\Scripts\python.exe -c "" >nul 2>nul && goto componentes
if exist .venv rmdir /s /q .venv
set "PY="
py -3 -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>nul && set "PY=py -3"
if not defined PY python -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>nul && set "PY=python"
if not defined PY goto baixa
%PY% -m venv .venv
goto componentes
:baixa
echo Baixando o Python so para este aplicativo...
set "UV_UNMANAGED_INSTALL=%CD%\.uv"
set "UV_PYTHON_INSTALL_DIR=%CD%\.uv\python"
if not exist .uv\uv.exe powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
.uv\uv.exe venv -q --seed --python 3.12 .venv
if errorlevel 1 echo Nao consegui baixar o Python. Confira a internet.& pause & exit /b 1
:componentes
fc /b requirements.txt .venv\instalado.txt >nul 2>nul && goto roda
echo Instalando os componentes, so na primeira vez, alguns minutos...
.venv\Scripts\python.exe -m pip install -q --upgrade pip
.venv\Scripts\python.exe -m pip install -q -r requirements.txt
if errorlevel 1 echo A instalacao falhou. Confira a internet.& pause & exit /b 1
.venv\Scripts\python.exe -c "from leitor import navegador; navegador.rodar({'tipo':'teste'},60)" >nul 2>nul
if errorlevel 1 .venv\Scripts\python.exe -m playwright install chromium
copy /y requirements.txt .venv\instalado.txt >nul
:roda
.venv\Scripts\python.exe servidor.py
pause
