@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"

set RESTART_NEEDED=0

:: ============================================================
:: 1. CHECK PYTHON
:: ============================================================
echo === [1/5] Checking Python ===
python --version >nul 2>&1
if errorlevel 1 (
    echo Python not found. Downloading installer...
    curl -L -o "%TEMP%\python_installer.exe" "https://www.python.org/ftp/python/3.12.4/python-3.12.4-amd64.exe"
    if errorlevel 1 (
        echo ERROR: Could not download Python installer. Check your internet connection.
        pause & exit /b 1
    )
    echo Installing Python ^(this may take a minute^)...
    "%TEMP%\python_installer.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_pip=1
    if errorlevel 1 (
        echo ERROR: Python installation failed.
        pause & exit /b 1
    )
    echo Python installed. A restart may be needed for PATH to update.
    set RESTART_NEEDED=1
) else (
    echo Python found: & python --version
)

:: ============================================================
:: 2. CHECK pip
:: ============================================================
echo.
echo === [2/5] Checking pip ===
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo pip not found. Bootstrapping...
    python -m ensurepip --upgrade
    if errorlevel 1 (
        echo ERROR: Could not bootstrap pip.
        pause & exit /b 1
    )
) else (
    echo pip found: & python -m pip --version
)

:: Upgrade pip silently to avoid stale-pip warnings
python -m pip install --upgrade pip --quiet

:: ============================================================
:: 3. CHECK / INSTALL Pillow
:: ============================================================
echo.
echo === [3/5] Checking Pillow ===
python -c "import PIL" >nul 2>&1
if errorlevel 1 (
    echo Pillow not found. Installing...
    python -m pip install Pillow>=10.0.0
    if errorlevel 1 ( echo ERROR: Pillow install failed. & pause & exit /b 1 )
) else ( echo Pillow already installed. )

:: ============================================================
:: 4. CHECK / INSTALL pillow-heif
:: ============================================================
echo.
echo === [4/5] Checking pillow-heif ===
python -c "import pillow_heif" >nul 2>&1
if errorlevel 1 (
    echo pillow-heif not found. Installing...
    python -m pip install pillow-heif>=0.16.0
    if errorlevel 1 ( echo ERROR: pillow-heif install failed. & pause & exit /b 1 )
) else ( echo pillow-heif already installed. )

:: ============================================================
:: 5. CHECK / INSTALL PyInstaller  — always call via python -m
:: ============================================================
echo.
echo === [5/5] Checking PyInstaller ===
python -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    python -m pip install pyinstaller>=6.0.0
    if errorlevel 1 ( echo ERROR: PyInstaller install failed. & pause & exit /b 1 )
) else ( echo PyInstaller already installed: & python -m PyInstaller --version )

:: ============================================================
:: RESTART PROMPT  (only if Python was freshly installed)
:: ============================================================
if "%RESTART_NEEDED%"=="1" (
    echo.
    echo *** Python was just installed and PATH was updated. ***
    echo *** Please RESTART your PC, then run build.bat again. ***
    echo.
    pause
    exit /b 0
)

:: ============================================================
:: BUILD
:: ============================================================
echo.
echo === Locating pillow_heif package dir ===
python -c "import pillow_heif, os; open('_heif_path.tmp','w').write(os.path.dirname(pillow_heif.__file__))"
set /p HEIF_DIR=<_heif_path.tmp
del _heif_path.tmp
if "%HEIF_DIR%"=="" (
    echo ERROR: Could not locate pillow_heif package directory.
    pause & exit /b 1
)
echo Found: %HEIF_DIR%

echo.
echo === Building heic2jpg.exe ===
set PROJECT_DIR=%~dp0
set PROJECT_DIR=%PROJECT_DIR:~0,-1%
python -m PyInstaller --onefile --noconsole --name heic2jpg --distpath "%PROJECT_DIR%" --workpath "%PROJECT_DIR%\build_tmp" --specpath "%PROJECT_DIR%\build_tmp" --add-data "%HEIF_DIR%:pillow_heif" --hidden-import tkinter --hidden-import tkinter.ttk --collect-all tkinter "%PROJECT_DIR%\src\main.py"
if errorlevel 1 (
    echo.
    echo ERROR: PyInstaller build failed. See output above.
    pause & exit /b 1
)

echo.
echo ============================================================
echo  Done!  heic2jpg.exe is ready in this folder.
echo ============================================================
endlocal
