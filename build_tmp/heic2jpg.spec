# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['c:/Users/Lenovo_L340_G/Documents/heictojpeg/src/main.py'],
    pathex=[],
    binaries=[],
    datas=[('C:/Users/Lenovo_L340_G/AppData/Local/Python/pythoncore-3.14-64/Lib/site-packages/pillow_heif', 'pillow_heif')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='heic2jpg',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
