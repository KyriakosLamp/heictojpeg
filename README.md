# heic2jpg

Offline Windows tool that converts `.heic` / `.heif` images to `.jpg` via drag-and-drop or CLI.

## Requirements

- Windows 10/11
- Python 3.10+ (only needed to build the `.exe`)

## Build

```bat
build.bat
```

The standalone `heic2jpg.exe` will appear in `dist\`.

## Usage

**Drop `heic2jpg.exe` into any folder** and double-click it — it scans that folder and all subfolders automatically.

Optionally pass a path via CLI:

```bat
heic2jpg.exe "C:\path\to\photos"
```

- All `.heic` / `.heif` files are found recursively.
- Converted `.jpg` files are placed in a `_converted` subfolder **inside each source folder** that contained HEIC files.
- Originals are never touched.
- A summary popup appears when done. If any files failed, details are written to `conversion_errors.log` in the root folder.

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

## Project structure

```
heictojpeg/
├── src/
│   ├── cli_or_drop.py   # Validates folder argument, shows usage on bad input
│   ├── scanner.py       # Recursive HEIC/HEIF discovery, resolves output paths
│   ├── converter.py     # pillow-heif, EXIF transpose, resize, RGB JPEG save
│   ├── notify.py        # MessageBoxW summary popup + error log writer
│   └── main.py          # Orchestration entry point
├── build.bat            # PyInstaller build script
├── requirements.txt
└── README.md
```
