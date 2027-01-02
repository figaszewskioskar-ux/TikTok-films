@echo off
rem Oops Town, odcinek 3: dzwiek + render 1080x1920, 30 kl./s (Blender 4.5 EEVEE) + montaz. Mozna przerwac i uruchomic ponownie.
setlocal
chcp 65001 >nul
set EP=ep03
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
echo [1/2] Dzwiek: lektor, efekty, Chek ...
"%PY%" sound.py ep03 || goto blad
echo [2/2] Obraz i montaz ...
if defined N goto kilka
"%PY%" render_en.py film || goto blad
goto gotowe
:kilka
rem set N=2 : dwa procesy naraz na jednej karcie
"%PY%" rownolegle.py %N% || goto blad
:gotowe
echo.
echo GOTOWE: %W%\EPISODE_03.mp4
if not defined OOPS_NOPAUSE start "" "%W%"
if not defined OOPS_NOPAUSE pause
exit /b 0
:blad
echo.
echo Cos sie nie udalo, komunikat jest powyzej. Uruchom plik jeszcze raz - praca ruszy od miejsca przerwania.
if not defined OOPS_NOPAUSE pause
exit /b 1
