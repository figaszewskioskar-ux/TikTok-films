@echo off
rem Oops Town, odcinek 4: pobiera kod, liczy caly film na karcie tego komputera i sklada MP4 z lektorem. Mozna przerwac i uruchomic ponownie.
setlocal
chcp 65001 >nul
set W=C:\film_en
set K=%W%\kod_ep04
set GALAZ=claude/oops-szybko
if not exist "%W%\tools" mkdir "%W%\tools"
set GIT=git
where git >nul 2>nul && goto kod
set GIT=%W%\tools\git\cmd\git.exe
if exist "%GIT%" goto kod
echo Pobieram program Git, ok. 45 MB ...
curl -L --fail --retry 5 -o "%W%\tools\git.zip" https://github.com/git-for-windows/git/releases/download/v2.47.1.windows.1/MinGit-2.47.1-64-bit.zip || goto blad
if not exist "%W%\tools\git" mkdir "%W%\tools\git"
tar -xf "%W%\tools\git.zip" -C "%W%\tools\git" || goto blad
:kod
echo Pobieram odcinek 4, ok. 85 MB ...
if not exist "%K%\.git" "%GIT%" init -q "%K%" || goto blad
"%GIT%" -C "%K%" config remote.origin.url https://github.com/figaszewskioskar-ux/TikTok-films
"%GIT%" -C "%K%" config remote.origin.fetch +refs/heads/*:refs/remotes/origin/*
"%GIT%" -C "%K%" config core.autocrlf false
"%GIT%" -C "%K%" config core.longpaths true
"%GIT%" -C "%K%" sparse-checkout set film/oops || goto blad
"%GIT%" -C "%K%" fetch -q --depth 1 --filter=blob:none origin %GALAZ% || goto blad
"%GIT%" -C "%K%" checkout -q -f FETCH_HEAD || goto blad
rem sam PC, bez zatrzymania przy 45 minutach
set LIMIT=900
set BEZ_KAGGLE=1
call "%K%\film\oops\ODCINEK_60MIN.bat" ep04
exit /b %errorlevel%
:blad
echo.
echo Nie udalo sie pobrac plikow, komunikat jest powyzej. Uruchom plik jeszcze raz.
pause
exit /b 1
