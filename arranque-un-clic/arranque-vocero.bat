@echo off
REM ============================================================
REM  ARRANQUE DE VOCERO - MakeUpStore (un clic)
REM  SCRIPT HISTORICO (11 dic 2026): revisa Docker Desktop,
REM  Ollama, los contenedores de Vocero y cloudflared.
REM  Pendiente de actualizar al proveedor vigente (Groq) y
REM  al tunel rapido/override. No prueba que el Asistente de MakeUpStore conteste:
REM  Nea todavia no publica respuestas reales.
REM
REM  Se puede ejecutar las veces que se quiera: es seguro
REM  correrlo dos veces, no duplica nada ni borra nada.
REM  NO contiene contrasenas, tokens ni claves.
REM ============================================================
chcp 65001 >nul
title Arranque de Vocero - MakeUpStore
color 0A

set VOCERO_DIR=C:\Windows\System32\vocero
set LOG=%TEMP%\arranque-vocero.log
set FALLOS=0

echo ============================================================ > "%LOG%"
echo  ARRANQUE DE VOCERO - MakeUpStore >> "%LOG%"
echo  %date% %time% >> "%LOG%"
echo ============================================================ >> "%LOG%"
echo.
echo ============================================================
echo   ARRANQUE DE VOCERO - MakeUpStore
echo   %date% %time%
echo ============================================================
echo.

if not exist "%VOCERO_DIR%\docker-compose.yml" (
  echo   [X] No se encontro la carpeta de Vocero en %VOCERO_DIR%.
  echo   [X] Este acceso directo solo funciona en la PC de la sucursal.
  echo   [X] Avisa a Victor.
  set /a FALLOS+=1
  goto FIN
)

REM ---------- 1. Docker Desktop ----------
echo [1/4] Revisando Docker Desktop...
docker info >nul 2>&1
if %errorlevel% equ 0 goto DOCKER_OK
echo   Docker no esta corriendo. Abriendo Docker Desktop...
echo   (Esto tarda 2-3 minutos, es normal.)
start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
set INTENTOS=0
:ESPERAR_DOCKER
timeout /t 10 /nobreak >nul
docker info >nul 2>&1
if %errorlevel% equ 0 goto DOCKER_OK
set /a INTENTOS+=1
if %INTENTOS% geq 18 goto DOCKER_FALLO
goto ESPERAR_DOCKER
:DOCKER_FALLO
echo   [X] Docker no arranco despues de 3 minutos.
echo   [X] Apaga y vuelve a prender la PC. Si sigue igual, avisa a Victor.
echo   [X] Docker no arranco. >> "%LOG%"
set /a FALLOS+=1
goto FIN
:DOCKER_OK
echo   [OK] Docker esta corriendo.
echo   [OK] Docker. >> "%LOG%"
echo.

REM ---------- 2. Ollama (el modelo Gemma) ----------
echo [2/4] Revisando Ollama (el modelo Gemma)...
curl.exe -s -m 5 http://127.0.0.1:11434/api/tags >nul 2>&1
if %errorlevel% equ 0 goto OLLAMA_OK
echo   Ollama no responde. Iniciandolo...
start /min "" ollama serve
timeout /t 15 /nobreak >nul
curl.exe -s -m 5 http://127.0.0.1:11434/api/tags >nul 2>&1
if %errorlevel% equ 0 goto OLLAMA_OK
echo   [X] Ollama no arranco.
echo   [X] Abre Ollama desde el menu Inicio y vuelve a correr este acceso directo.
echo   [X] Ollama no arranco. >> "%LOG%"
set /a FALLOS+=1
goto FIN
:OLLAMA_OK
echo   [OK] Ollama responde.
echo   [OK] Ollama. >> "%LOG%"
echo.

REM ---------- 3. Contenedores de Vocero ----------
echo [3/4] Levantando Vocero (app, base de datos, Nea)...
cd /d "%VOCERO_DIR%"
docker compose up -d
if %errorlevel% neq 0 (
  echo   [X] No se pudieron levantar los contenedores.
  echo   [X] Revisa que Docker este corriendo y vuelve a intentarlo.
  echo   [X] docker compose up -d fallo. >> "%LOG%"
  set /a FALLOS+=1
  goto FIN
)
echo.
echo   Contenedores:
docker ps --filter "name=vocero-" --format "   {{.Names}} - {{.Status}}"
echo.
curl.exe -k -s -m 10 https://localhost/api/health >nul 2>&1
if %errorlevel% equ 0 (
  echo   [OK] Vocero responde en https://localhost
  echo   [OK] Vocero responde. >> "%LOG%"
) else (
  echo   [!] Vocero aun no responde. Espera 1 minuto y abre https://localhost
  echo   [!] Si sigue sin cargar, corre este acceso directo otra vez.
  echo   [!] Vocero no responde todavia. >> "%LOG%"
)
echo.

REM ---------- 4. Tunel con nombre ----------
echo [4/4] Revisando el tunel con nombre...
sc query cloudflared | find /i "RUNNING" >nul 2>&1
if %errorlevel% equ 0 goto TUNEL_OK
sc query cloudflared | find /i "1060" >nul 2>&1
if %errorlevel% equ 0 (
  echo   [!] El servicio del tunel aun no esta instalado.
  echo   [!] Eso se hace una sola vez con la guia del tunel con nombre.
  echo   [!] Mientras tanto, el agente solo funciona dentro de la sucursal.
) else (
  echo   [!] El servicio del tunel no esta corriendo.
  echo   [!] Reinicia la PC: el servicio arranca solo con Windows.
)
echo   [!] Tunel no corriendo. >> "%LOG%"
goto FIN
:TUNEL_OK
echo   [OK] El tunel con nombre esta corriendo.
echo   [OK] Tunel. >> "%LOG%"
echo.

:FIN
echo ============================================================
if %FALLOS% equ 0 (
  echo   TODO VERDE: el agente ya esta listo para trabajar.
  echo   Abre el panel en: https://localhost
  echo   (El panel se abre en ESTA PC. El tunel es solo para WhatsApp.)
) else (
  echo   HAY ALGO QUE REVISAR: lee los [X] de arriba.
  echo   Si con reiniciar la PC no se arregla, avisa a Victor.
)
echo   Registro guardado en: %LOG%
echo ============================================================
echo.
pause
