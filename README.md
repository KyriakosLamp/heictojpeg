# heic2jpg

Offline Windows tool that converts images to resized `.jpg` files via drag-and-drop or CLI.
Supports `.heic`, `.heif`, `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.tif`, and `.webp`.

## Requirements

- Windows 10/11
- Python 3.10+ (only needed to build the `.exe`)

## Build

```bat
build.bat
```

`build.bat` checks and auto-installs all dependencies (Python, pip, Pillow, pillow-heif, PyInstaller)
before building. The standalone `heic2jpg.exe` will appear in the project root folder.

## Usage

**Drop `heic2jpg.exe` into any folder** and double-click it — it scans that folder and all subfolders automatically.

Optionally pass a path via CLI:

```bat
heic2jpg.exe "C:\path\to\photos"
```

- All supported image files are found recursively.
- A progress window shows live status and a progress bar while converting.
- Converted `.jpg` files are placed in a `_converted` subfolder **inside each source folder** that contained images.
- If `_converted` already exists and output files are present, those files are **skipped** — re-running is safe and never re-converts already-done files.
- Originals are never moved, renamed, or deleted.
- A summary popup appears when done showing found / already done / newly converted / failed counts.
- If any files failed, details are written to `conversion_errors.log` in the root target folder.

## Output naming

`IMG_1234.HEIC` → `_converted\IMG_1234_conv.jpg`

## Defaults

| Setting | Value | Where to change |
|---|---|---|
| Max width | 576 px | `src/converter.py` → `MAX_WIDTH` |
| Max height | 768 px | `src/converter.py` → `MAX_HEIGHT` |
| Output subfolder name | `_converted` | `src/scanner.py` → `OUTPUT_SUBFOLDER` |
| JPEG quality | 90 | `src/converter.py` → `img.save(..., quality=90)` |

Images smaller than the max bounds are **not upscaled**.
EXIF orientation is applied before saving so iPhone portrait/landscape is correct.
Transparent images (RGBA/PNG) are composited onto a white background before saving.

## Project structure

```
heictojpeg/
├── src/
│   ├── cli_or_drop.py   # Resolves target folder from argv or exe location
│   ├── scanner.py       # Recursive image discovery, skip-already-converted logic
│   ├── converter.py     # pillow-heif, EXIF transpose, resize, RGB JPEG save
│   ├── progress.py      # tkinter progress window (stdlib, runs on main thread)
│   ├── notify.py        # MessageBoxW summary popup + error log writer
│   └── main.py          # Orchestration entry point
├── build.bat            # Dependency checker + PyInstaller build script
├── requirements.txt
└── README.md
```
