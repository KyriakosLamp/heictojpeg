@echo off
setlocal

:: ── Install dependencies ──────────────────────────────────────────────────────
pip install -r requirements.txt

:: ── Build standalone exe ──────────────────────────────────────────────────────
::
::  --onefile        single portable .exe
::  --noconsole      no console window (MessageBoxW still works fine)
::  --name           output exe name
::  --add-binary     bundle the libheif DLL that pillow-heif needs at runtime
::
::  pillow-heif ships its own libheif DLL inside the package directory.
::  We locate it dynamically so the path stays correct across Python envs.

for /f "delims=" %%i in ('python -c "import pillow_heif, os; print(os.path.dirname(pillow_heif.__file__))"') do set HEIF_DIR=%%i

pyinstaller ^
    --onefile ^
    --noconsole ^
    --name heic2jpg ^
    --add-data "%HEIF_DIR%;pillow_heif" ^
    src/main.py

echo.
echo Build complete. Find heic2jpg.exe in the dist\ folder.
endlocal
