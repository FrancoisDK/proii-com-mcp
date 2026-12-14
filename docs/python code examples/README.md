# PROII Export

## Current Capabilities (2026-04-05)

- Export PRO/II data to Excel as:
  - Data Only: .xlsx
  - Full Monty: .xlsm (Ribbon + VBA modules)
- Batch export supports both .xlsx and .xlsm modes.
- Custom Excel ribbon tabs are injected into .xlsm outputs:
  - PRO/II HMB Builder
  - PRO/II Custom Builders
- Stream lookup tools include:
  - Lookup Stream button
  - Property dropdowns for General, Total, Vapor, and Liquid categories
  - Components group with linked dropdowns for Case, Phase, Component, and Basis
- HMB builder tools include:
  - Case and StreamMap selectors with Set Case and Go To HMBL actions
  - Set Composition group with Basis and Component dropdowns plus Set Components action
  - Auto-write of selected HMB basis into HMBL cell B3 on dropdown change
- HMB composition support includes pseudo-components C5+, C6+, and C7+.
- StreamMap UDFs support shifted and legacy StreamMap layouts for backward compatibility.
- Ribbon lookup prompts support two input styles per field:
  - Type value directly
  - Link to worksheet cell reference

## Full Monty Workflow
wd
When exporting as .xlsm, the app performs:

1. Workbook write via openpyxl
2. Ribbon XML/image injection into the workbook package
3. VBA module import via Excel COM automation

The importer is resilient to transient Excel COM disconnections and retries once before reporting failure.
It now also removes legacy duplicate generic VBA modules (for example Module1/Module2 containing UOM conversions) to prevent ambiguous function-name compile errors.

## Ribbon and VBA Notes

- Ribbon assets live under assets/.
- Ribbon XML: assets/ribbon_customUI.xml
- Ribbon callbacks: assets/ProII_Ribbon.bas
- Lookup UDFs: assets/ProII_LookUps.bas
- Custom image: assets/arrow_x2.png

If a workbook already contains the injected ribbon parts, injection is skipped to avoid unnecessary repackaging.

## Portable Build (Nuitka)

This project uses Nuitka to create a portable Windows app.

For full packaging architecture, script-by-script behavior, troubleshooting, and release checklist, see:

- [NUITKA_IMPLEMENTATION_GUIDE.md](NUITKA_IMPLEMENTATION_GUIDE.md)

### Prerequisites

- Windows with PRO/II and Excel COM dependencies available.
- A project virtual environment at .venv.
- Build dependencies installed:
  - nuitka
  - ordered-set
  - zstandard

If needed, install/update dependencies from the project root:

```powershell
.venv\Scripts\python.exe -m pip install -e .
```

### Bootstrap or Repair Build Environment

Create or repair the project virtual environment and install dependencies:

```powershell
powershell -ExecutionPolicy Bypass -File .\bootstrap_nuitka_env.ps1
```

Force a clean venv rebuild:

```powershell
powershell -ExecutionPolicy Bypass -File .\bootstrap_nuitka_env.ps1 -RecreateVenv
```

Dry-run environment checks without installing packages:

```powershell
powershell -ExecutionPolicy Bypass -File .\bootstrap_nuitka_env.ps1 -CheckOnly
```

Bootstrap and then run the build verifier:

```powershell
powershell -ExecutionPolicy Bypass -File .\bootstrap_nuitka_env.ps1 -Verify
```

### Build Portable App

Run from the project root:

```powershell
powershell -ExecutionPolicy Bypass -File .\build_nuitka_portable.ps1 -Clean
```

Build output:

- dist_nuitka/PROII_Export.dist/

The folder above is the portable distribution. Keep the full folder structure together when moving it.

### Optional Zip Archive

```powershell
powershell -ExecutionPolicy Bypass -File .\build_nuitka_portable.ps1 -Clean -Zip
```

Zip output:

- dist_nuitka/PROII_Export-portable.zip

### One-Command Release Pipeline

Run bootstrap, verify, build, zip, and checksum in one command:

```powershell
powershell -ExecutionPolicy Bypass -File .\release_portable.ps1 -Clean
```

Useful variants:

```powershell
# Recreate venv first
powershell -ExecutionPolicy Bypass -File .\release_portable.ps1 -Clean -RecreateVenv

# Build without zip (checksum will target the exe)
powershell -ExecutionPolicy Bypass -File .\release_portable.ps1 -Clean -NoZip

# Skip bootstrap/verify when environment is already known good
powershell -ExecutionPolicy Bypass -File .\release_portable.ps1 -Clean -SkipBootstrap -SkipVerify
```

Release pipeline exit codes:

- 0: success
- 10: bootstrap phase failed
- 20: verify phase failed
- 30: build phase failed
- 40: checksum phase failed

### Generate SHA256 Checksum

Create a .sha256 file for any artifact:

```powershell
powershell -ExecutionPolicy Bypass -File .\write_sha256.ps1 -TargetPath .\dist_nuitka\PROII_Export-portable.zip
```

Write checksum to a custom output path:

```powershell
powershell -ExecutionPolicy Bypass -File .\write_sha256.ps1 -TargetPath .\dist_nuitka\PROII_Export-portable.zip -OutputPath .\dist_nuitka\PROII_Export-portable.sha256
```

### Verify SHA256 Checksum

Verify artifact integrity against an existing checksum file:

```powershell
powershell -ExecutionPolicy Bypass -File .\verify_sha256.ps1 -TargetPath .\dist_nuitka\PROII_Export-portable.zip
```

Verify using an explicit checksum file path:

```powershell
powershell -ExecutionPolicy Bypass -File .\verify_sha256.ps1 -TargetPath .\dist_nuitka\PROII_Export-portable.zip -ChecksumPath .\dist_nuitka\PROII_Export-portable.zip.sha256
```

### Verify Build Environment and Output

Run a fast verification (no build run):

```powershell
powershell -ExecutionPolicy Bypass -File .\verify_nuitka_build.ps1
```

Run verification and produce a fresh portable build:

```powershell
powershell -ExecutionPolicy Bypass -File .\verify_nuitka_build.ps1 -RunBuild -Clean
```

Run verification, build, and zip:

```powershell
powershell -ExecutionPolicy Bypass -File .\verify_nuitka_build.ps1 -RunBuild -Clean -Zip
```

### Notes

- Entry point is main.py.
- Bundled resources include SimSciLib.json and the full assets/ directory.
- Build uses Nuitka standalone mode with the PySide6 plugin.
- Build script enables Nuitka Zig backend by default so Visual Studio C compiler is not required.

## Quick Validation Checklist

After producing a Full Monty workbook (.xlsm):

1. Open workbook in Excel and confirm both custom tabs appear:
  - PRO/II HMB Builder
  - PRO/II Custom Builders
2. Test Lookup Stream button inserts a formula.
3. Test one dropdown item from each property category.
4. Test both input modes (typed value and cell-link reference).
5. Confirm formulas evaluate against Case-Strm worksheet data.

## Developer Smoke and CI Checks

Run exporter smoke test in dry-run mode (no PRO/II COM required):

```powershell
.\.venv\Scripts\python.exe .\smoke_test_exporters.py --dry-run
```

Run batch worker smoke test in dry-run mode (no PRO/II/Excel COM required):

```powershell
.\.venv\Scripts\python.exe .\run_batch_worker_smoke.py --dry-run --output-dir .\dist_nuitka\smoke
```

Run focused unit tests for pure path and StreamMap logic:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s .\tests -p "test_*.py"
```

## Components Workflow

The ribbon includes a Components group to help build composition-property criteria for stream lookup.

What it does:
- Reads Case options from available [Case]-Components sheets.
- Reads Component options dynamically from the selected case sheet.
- Builds criteria text in stream-row format, for example: Total Methane (mol%).
- Can insert either:
  - Criteria text only into the active cell.
  - Full lookup formula using linked stream input cells.

Recommended trial steps:
1. Export a Full Monty workbook with both [Case]-Strm and [Case]-Components sheets.
2. Open the Components group on the PRO/II Custom Builders tab.
3. Select Case, Phase, Component, and Basis.
4. Click Insert Criteria or Insert Lookup Formula.
5. For formula mode, ensure the linked stream input cell has the stream name you want.
