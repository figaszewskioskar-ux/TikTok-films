@echo off
rem Oops Town: caly odcinek w budzecie 60 minut, od startu do MP4.
rem   ODCINEK_60MIN.bat ep04               pomiar, prognoza, render (PC albo PC + Kaggle), montaz
rem   ODCINEK_60MIN.bat ep04 pomiar        sam pomiar predkosci tej karty, ok. 5 minut
rem   (od ep04: 16 probek na klatke; ep03 zostaje na 20)
rem   ODCINEK_60MIN.bat ep04 test-kaggle   10 klatek na Kaggle i porownanie z PC
setlocal
chcp 65001 >nul
set EP=%1
if "%EP%"=="" set EP=ep04
set TRYB=%2
set BEZ_PYTANIA=1
set PYTHONUTF8=1
set PYTHONNOUSERSITE=1
set W=C:\film_en
set OOPS_OUT=%W%
cd /d "%~dp0" || goto blad
if not exist "%W%\tools" mkdir "%W%\tools"
set PY=%W%\tools\python\tools\python.exe
if exist "%PY%" goto biblioteki
echo Pobieram Pythona ...
curl -L --fail --retry 5 -o "%W%\tools\python.zip" https://api.nuget.org/v3-flatcontainer/python/3.11.9/python.3.11.9.nupkg || goto blad
if not exist "%W%\tools\python" mkdir "%W%\tools\python"
tar -xf "%W%\tools\python.zip" -C "%W%\tools\python" || goto blad
:biblioteki
"%PY%" check_imports.py && goto start
echo Pobieram biblioteki, ok. 500 MB, tylko za pierwszym razem ...
"%PY%" -m pip install --no-warn-script-location --retries 10 --timeout 60 numpy==1.26.4 scipy==1.13.1 pillow==11.3.0 scikit-image==0.24.0 soundfile==0.12.1 imageio-ffmpeg==0.6.0 bpy==4.5.18 || goto blad
"%PY%" check_imports.py || goto blad
:start
if "%TRYB%"=="pomiar" goto pomiar
"%PY%" budzet.py %TRYB%
if errorlevel 2 goto brak
if errorlevel 1 goto blad
if "%TRYB%"=="test-kaggle" goto koniec
start "" "%W%"
goto koniec
:pomiar
"%PY%" pomiar.py || goto blad
start "" "%W%\POMIAR.txt"
:koniec
if not defined OOPS_NOPAUSE pause
exit /b 0
:brak
echo.
echo Zatrzymane PRZED renderem - powyzej jest napisane, czego brakuje.
if not defined OOPS_NOPAUSE pause
exit /b 2
:blad
echo.
echo Cos sie nie udalo, komunikat jest powyzej. Uruchom plik jeszcze raz - praca ruszy od miejsca przerwania.
if not defined OOPS_NOPAUSE pause
exit /b 1
