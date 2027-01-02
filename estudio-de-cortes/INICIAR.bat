@echo off
REM ===================================================================
REM  Estudio de Cortes - iniciar no Windows
REM  Este e o unico arquivo que precisa ser aberto.
REM ===================================================================
chcp 65001 >nul 2>&1
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"
title Estudio de Cortes
cd /d "%~dp0"

echo.
echo   ========================================
echo     ESTUDIO DE CORTES
echo   ========================================
echo.
echo   Procurando o Python...

REM Cada candidato e executado de verdade antes de ser aceito: o python.exe da
REM Microsoft Store e so um atalho que abre a loja. Caminhos vao entre aspas,
REM senao "C:\Program Files\..." quebra no espaco.
set "PYTHON="
for %%C in ("py -3" "python" "python3") do (
    if not defined PYTHON (
        %%~C -c "import sys,venv; sys.exit(0 if sys.version_info>=(3,9) else 1)" >nul 2>&1
        if not errorlevel 1 set "PYTHON=%%~C"
    )
)
if not defined PYTHON (
    for %%P in (
        "%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
        "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
        "C:\Python313\python.exe" "C:\Python312\python.exe" "C:\Python311\python.exe"
        "%ProgramFiles%\Python313\python.exe" "%ProgramFiles%\Python312\python.exe"
    ) do (
        if not defined PYTHON (
            if exist "%%~P" (
                "%%~P" -c "import sys,venv; sys.exit(0 if sys.version_info>=(3,9) else 1)" >nul 2>&1
                if not errorlevel 1 set PYTHON="%%~P"
            )
        )
    )
)

if defined PYTHON goto :encontrado

echo.
echo   O Python nao esta instalado neste computador.
echo.
where winget >nul 2>&1
if errorlevel 1 goto :baixar_manual
echo   Vou instalar automaticamente. Aceite a janela que aparecer.
echo.
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
echo.
echo   ================================================
echo     FECHE esta janela e abra o INICIAR de novo.
echo   ================================================
echo.
pause
exit /b 0

:baixar_manual
echo   Abrindo a pagina oficial de download no navegador.
echo.
echo   IMPORTANTE: na primeira tela do instalador, marque a
echo   caixinha "Add python.exe to PATH" antes de continuar.
echo.
start "" "https://www.python.org/downloads/windows/"
pause
exit /b 1

:encontrado
echo   Python encontrado: %PYTHON%
echo.
echo   Abrindo no navegador. A primeira vez leva alguns minutos
echo   preparando tudo - o progresso aparece na propria pagina.
echo.
echo   DEIXE ESTA JANELA ABERTA enquanto estiver usando.
echo.
%PYTHON% "%~dp0app\lancador.py"
set "SAIDA=%ERRORLEVEL%"
if "%SAIDA%"=="0" exit /b 0
echo.
echo   O aplicativo encerrou com erro. Codigo: %SAIDA%
echo.
pause
exit /b %SAIDA%
