# -*- mode: python ; coding: utf-8 -*-

import os
from PyInstaller.utils.hooks import collect_submodules

project_path = r"D:\RAWJET\games\QuestBound"
assets_path = os.path.join(project_path, "assets")

# Add assets recursively
datas = []
for root, dirs, files in os.walk(assets_path):
    for f in files:
        full_path = os.path.join(root, f)
        rel_path = os.path.relpath(root, project_path)
        datas.append((full_path, rel_path))

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[project_path],
    binaries=[],
    datas=datas,
    hiddenimports=collect_submodules('pygame'),
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='QuestBound',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    icon='icon.ico'  # <-- your icon HERE (place icon.ico in same folder)
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    name='QuestBound'
)
