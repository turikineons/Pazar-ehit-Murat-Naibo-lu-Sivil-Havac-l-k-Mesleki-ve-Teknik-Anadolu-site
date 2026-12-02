@echo off
setlocal
chcp 65001 >nul
title Pazar SMTAL - E: surucusune yukle
cd /d "%~dp0"

if not exist "E:\" (
  echo [HATA] E: surucusu bulunamadi. USB bellek takili mi?
  pause
  exit /b 1
)

echo [1/3] Site derleniyor...
python build.py
if errorlevel 1 (
  echo [HATA] Derleme basarisiz. Kopyalama yapilmadi.
  pause
  exit /b 1
)

echo [2/3] Dosyalar E:\Pazar-SMTAL-Site klasorune kopyalaniyor...
if not exist "E:\Pazar-SMTAL-Site" mkdir "E:\Pazar-SMTAL-Site"
robocopy "%~dp0public" "E:\Pazar-SMTAL-Site" /MIR /XF SITEYI-AC.bat /NFL /NDL /NJH /NJS >nul
if errorlevel 8 (
  echo [HATA] Kopyalama basarisiz. E: surucusu yazma korumali olabilir.
  echo USB bellegin yanindaki kilit anahtarini kontrol edin.
  pause
  exit /b 1
)

echo [3/3] Baslatici dosya kopyalaniyor...
copy /y "%~dp0SITEYI-AC.bat" "E:\Pazar-SMTAL-Site\SITEYI-AC.bat" >nul
if errorlevel 1 (
  echo [HATA] SITEYI-AC.bat kopyalanamadi. E: surucusu yazma korumali.
  pause
  exit /b 1
)

echo.
echo TAMAM! E:\Pazar-SMTAL-Site hazir.
echo Acmak icin: E:\Pazar-SMTAL-Site\SITEYI-AC.bat
echo.
pause
