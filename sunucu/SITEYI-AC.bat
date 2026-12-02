@echo off
setlocal
chcp 65001 >nul
title Pazar SMTAL - Yerel Site Sunucusu
cd /d "%~dp0"

set PY=python
where python >nul 2>&1
if errorlevel 1 (
  where py >nul 2>&1
  if errorlevel 1 (
    echo.
    echo [HATA] Python bulunamadi.
    echo Python'u https://www.python.org/downloads/ adresinden kurun
    echo ve kurulumda "Add python.exe to PATH" secenegini isaretleyin.
    echo.
    pause
    exit /b 1
  )
  set PY=py
)

echo.
echo ==========================================================
echo   Pazar Sehit Murat Naiboglu Sivil Havacilik MTAL
echo   Yerel site sunucusu baslatiliyor...
echo.
echo   Adres : http://127.0.0.1:8080/index.html
echo   Kapat : Bu pencerede Ctrl + C
echo ==========================================================
echo.

start "" /b powershell -NoProfile -WindowStyle Hidden -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8080/index.html'"
%PY% -m http.server 8080 --bind 127.0.0.1 --directory "%~dp0"
pause
