# Kicad-Cheetos

Kicad-Cheetos is a desktop helper tool that speeds up KiCad library management by routing dropped or pasted files into a standard `CompLib` folder structure.

## Key Features

- Project folder picker with automatic `CompLib` setup:
  - `CompLib/symbols`
  - `CompLib/footprints`
  - `CompLib/3d_models`
- Drag-and-drop file ingestion
- Clipboard paste support (`Ctrl+V`) for file paths
- ZIP ingestion: supported files inside archives are extracted and routed automatically
- File type routing:
  - `.kicad_sym` -> `symbols`
  - `.kicad_mod` -> `footprints`
  - `.step`, `.stp`, `.wrl` -> `3d_models`
- Theme support (Dark / Light) from the settings popup
- Language support (Turkish / English) from the settings popup
- Responsive UI with default window size `850x600`

## Requirements

- Windows 10/11
- Python 3.10+ (recommended)

## Local Development

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Build Windows EXE

```powershell
.\build_exe.bat
```

Output:

`dist\Kicad-Cheetos\Kicad-Cheetos.exe`

## Clean Before Fresh Build

Use this before creating a fresh release build:

```powershell
.\clean_artifacts.bat
```

Then rebuild:

```powershell
.\build_exe.bat
.\build_portable.bat
```

## Build Portable Package

Creates a downloadable portable ZIP package from the built app folder.

```powershell
.\build_portable.bat
```

Output:

`releases\Kicad-Cheetos-portable.zip`

## GitHub Upload Notes

- Do **not** commit `build/`, `dist/`, `releases/`, `.venv/`, or `*.spec`
- These are already ignored by `.gitignore`
- Commit source files only, then upload portable ZIP as a GitHub Release asset

## Repository Structure

```text
.
├── main.py
├── requirements.txt
├── build_exe.bat
├── build_portable.bat
├── clean_artifacts.bat
├── favicon.ico
├── logo.png
└── README.md
```

## Release Notes

- EXE icon is provided by `favicon.ico`
- App window icon is provided by `logo.png`
- Portable package is a zipped `onedir` build for user-friendly distribution
