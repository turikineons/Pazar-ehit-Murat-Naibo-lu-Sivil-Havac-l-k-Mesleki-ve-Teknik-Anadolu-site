@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
title Pazar SMTAL - Yerel Site Sunucusu
cd /d "%~dp0"

set "PY=python"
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
  set "PY=py"
)

rem Site klasoru: bu klasorde public varsa public, yoksa klasorun kendisi
set "SITE=%~dp0"
if "!SITE:~-1!"=="\" set "SITE=!SITE:~0,-1!"
if exist "!SITE!\public\index.html" set "SITE=!SITE!\public"

if not exist "!SITE!\index.html" (
  echo.
  echo [HATA] index.html bulunamadi: !SITE!
  echo Bu dosyayi sitenin index.html dosyasiyla ayni klasore koyun.
  echo.
  pause
  exit /b 1
)

rem Bos port bul (8080-8099)
set "PORT=8080"
:portara
netstat -ano | findstr /c:":!PORT! " | findstr /i "LISTENING" >nul
if not errorlevel 1 (
  set /a PORT+=1
  if !PORT! LSS 8100 goto portara
)

echo.
echo ==========================================================
echo   Pazar Sehit Murat Naiboglu Sivil Havacilik MTAL
echo   Yerel site sunucusu baslatiliyor...
echo.
echo   Klasor: !SITE!
echo   Adres : http://127.0.0.1:!PORT!/index.html
echo   Kapat : Bu pencerede Ctrl + C
echo ==========================================================
echo.

start "" /b powershell -NoProfile -WindowStyle Hidden -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:!PORT!/index.html'"
"%PY%" -m http.server !PORT! --bind 127.0.0.1 --directory "!SITE!"
pause
