@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONNOUSERSITE=1
set PY=%~dp0narzedzia\python\tools\python.exe
if exist narzedzia\gotowe2.txt goto render
echo Pobieram darmowe narzedzia (ok. 500 MB, tylko za pierwszym razem)...
if not exist narzedzia\python mkdir narzedzia\python
if not exist "%PY%" (
  curl -L --fail -o narzedzia\python.zip https://api.nuget.org/v3-flatcontainer/python/3.11.9/python.3.11.9.nupkg || goto blad
  tar -xf narzedzia\python.zip -C narzedzia\python || goto blad
)
"%PY%" -m pip install --no-warn-script-location numpy==1.26.4 scipy==1.13.1 pillow==11.3.0 scikit-image==0.24.0 soundfile==0.12.1 imageio-ffmpeg==0.6.0 bpy==4.5.18 || goto blad
echo ok> narzedzia\gotowe2.txt
:render
"%PY%" render_windows.py %*
echo.
echo Mozna zamknac okno. Ponowne uruchomienie wznawia prace od miejsca przerwania.
pause
exit /b
:blad
echo.
echo Nie udalo sie pobrac narzedzi. Sprawdz internet i uruchom plik jeszcze raz.
pause
