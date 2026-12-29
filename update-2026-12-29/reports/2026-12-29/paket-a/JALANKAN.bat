@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Verifikasi READ-ONLY P661N - Paket A

where py >nul 2>nul
if %errorlevel%==0 (
  set "PY=py"
) else (
  where python >nul 2>nul
  if %errorlevel%==0 (
    set "PY=python"
  ) else (
    echo Python belum terpasang. Pasang dari python.org,
    echo centang "Add python.exe to PATH", lalu klik file ini lagi.
    pause
    exit /b 1
  )
)

%PY% -c "import serial" >nul 2>nul
if not %errorlevel%==0 (
  echo Memasang pyserial sekali saja, butuh internet...
  %PY% -m pip install --user pyserial
  if not %errorlevel%==0 (
    echo Gagal memasang pyserial. Cek internet, lalu coba lagi.
    pause
    exit /b 1
  )
)

echo Skrip READ-ONLY: tidak menulis register/partisi, tidak auth.
echo Mode pantau: skrip jalan dulu, BARU colok HP.
echo Untuk baca HRID: jalankan manual dari terminal:
echo   %PY% verifikasi_readonly_p661n.py --hrid --da MT6833_2.bin
echo.
%PY% verifikasi_readonly_p661n.py %*
echo.
echo Selesai. Log ada di folder logs\.
pause
