# Kicad-Cheetos

Kicad-Cheetos is a desktop utility for organizing KiCad library assets into a consistent project-local `CompLib` structure. It is designed to speed up daily library import tasks with a modern GUI workflow.

## Download (End Users)

You do not need Python or build scripts.

1. Open the repository **Releases** page.
2. Download `Kicad-Cheetos-portable.zip`.
3. Extract and run `Kicad-Cheetos.exe`.

## What It Does

- Creates required folders under selected project root:
  - `CompLib/symbols`
  - `CompLib/footprints`
  - `CompLib/3d_models`
- Maintains a single symbol library file:
  - `CompLib/symbols/project-name_complist.kicad_sym`
  - Incoming `.kicad_sym` content is merged into this base file
- Routes files by extension:
  - `.kicad_sym` -> merged into base symbol file
  - `.kicad_mod` -> `footprints`
  - `.step`, `.stp`, `.wrl` -> `3d_models`
- Supports drag-and-drop and clipboard paste (`Ctrl+V`)
- Supports `.zip` input and routes supported files from inside archives
- Includes a settings popup for theme (Dark/Light) and language (TR/EN)

## Developer Setup

### Requirements

- Windows 10/11
- Python 3.10+

### Run Locally

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Build EXE

```powershell
.\build_exe.bat
```

Output:

`dist\Kicad-Cheetos\Kicad-Cheetos.exe`

### Build Portable ZIP

```powershell
.\build_portable.bat
```

Output:

`releases\Kicad-Cheetos-portable.zip`

## Release / GitHub Notes

- Build outputs and caches are ignored by `.gitignore`.
- Commit source files only.
- Upload `releases\Kicad-Cheetos-portable.zip` as a GitHub Release asset.
