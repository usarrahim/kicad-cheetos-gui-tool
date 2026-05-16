# Kicad-Cheetos

Kicad-Cheetos is a desktop utility for organizing KiCad library assets into a consistent project-local `CompLib` structure. It is designed to speed up daily library import tasks with a modern GUI workflow.

## Download (End Users)

You do not need Python or build scripts.

1. Open the repository **Releases** page.
2. Download `Kicad-Cheetos-Setup.exe`.
3. Run setup and complete the installer wizard.
4. Launch **Kicad-Cheetos** from Start Menu or Desktop shortcut.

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
  - `.kicad_mod` -> `footprints/<project-name>_custom.pretty`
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

### Build Windows Installer (Setup EXE)

Prerequisite: [Inno Setup 6](https://jrsoftware.org/isdl.php)

```powershell
.\build_setup.bat
```

Output:

`releases\Kicad-Cheetos-Setup.exe`

## Release / GitHub Notes

- Build outputs and caches are ignored by `.gitignore`.
- Commit source files only.
- Upload `releases\Kicad-Cheetos-Setup.exe` as primary GitHub Release asset.
- Optional: also upload `releases\Kicad-Cheetos-portable.zip`.
