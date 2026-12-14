import os
import re
from datetime import datetime

import pythoncom
import win32com.client
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from hmbl_sheet import write_hmbl_template


def check_excel_automation():
    excel = None
    try:
        pythoncom.CoInitialize()
        excel = win32com.client.Dispatch("Excel.Application")
        excel.Quit()
        return True
    except Exception:
        return False
    finally:
        if excel:
            try:
                excel.Quit()
            except Exception:
                pass
        pythoncom.CoUninitialize()


def check_vba_access():
    """Check if programmatic access to VBA is enabled in Excel."""
    excel = None
    try:
        pythoncom.CoInitialize()
        excel = win32com.client.Dispatch("Excel.Application")
        try:
            dummy_wb = excel.Workbooks.Add()
            _ = dummy_wb.VBProject.Name
            dummy_wb.Close(SaveChanges=False)
            return True
        except Exception:
            return False
        finally:
            if excel:
                try:
                    excel.Quit()
                except Exception:
                    pass
    except Exception:
        return False
    finally:
        pythoncom.CoUninitialize()


def configure_excel_automation_app(excel_app, log_callback=None):
    """Best-effort Excel COM automation setup (some hosts block Visible property writes)."""
    for prop_name, prop_value in (("Visible", False), ("DisplayAlerts", False)):
        try:
            setattr(excel_app, prop_name, prop_value)
        except Exception as exc:
            if log_callback:
                log_callback(
                    f"Warning: Excel.Application.{prop_name} could not be set to {prop_value}: {exc}"
                )


def parse_vba_module_name_from_file(module_path: str) -> str:
    """Return declared VB_Name from a .bas/.cls file, or filename stem as fallback."""
    fallback_name = os.path.splitext(os.path.basename(module_path))[0]
    try:
        with open(module_path, "r", encoding="utf-8", errors="ignore") as handle:
            for _ in range(40):
                line = handle.readline()
                if not line:
                    break
                match = re.match(
                    r'\s*Attribute\s+VB_Name\s*=\s*"([^"]+)"',
                    line,
                    flags=re.IGNORECASE,
                )
                if match:
                    return match.group(1).strip()
    except Exception:
        pass
    return fallback_name


def remove_vba_component_if_present(workbook_obj, component_name: str) -> bool:
    """Remove a VBA component by name if it exists in the workbook."""
    try:
        existing = workbook_obj.VBProject.VBComponents(component_name)
        if existing is not None:
            workbook_obj.VBProject.VBComponents.Remove(existing)
            return True
    except Exception:
        return False
    return False


def remove_legacy_uom_duplicate_modules(workbook_obj) -> int:
    """Remove generic Module# modules that duplicate UOM conversion functions."""
    removed = 0
    candidates = []
    try:
        for comp in workbook_obj.VBProject.VBComponents:
            try:
                comp_name = str(comp.Name)
                if not re.fullmatch(r"Module\d+", comp_name, flags=re.IGNORECASE):
                    continue
                code_module = comp.CodeModule
                line_count = int(code_module.CountOfLines)
                if line_count <= 0:
                    continue
                code_text = code_module.Lines(1, line_count)
                if "Public Function ConvertPressure(" in code_text:
                    candidates.append(comp)
            except Exception:
                continue
    except Exception:
        return 0

    for comp in candidates:
        try:
            workbook_obj.VBProject.VBComponents.Remove(comp)
            removed += 1
        except Exception:
            pass
    return removed


def create_stream_map_sheet(
    workbook,
    prefix: str,
    log_callback=None,
    preserve_numbering: bool = True,
    create_backup: bool = True,
):
    """Create [Prefix]-StreamMap from [Prefix]-Strm stream names and descriptions."""
    strm_sheet_name = f"{prefix}-Strm"
    map_sheet_name = f"{prefix}-StreamMap"

    if strm_sheet_name not in workbook.sheetnames:
        if log_callback:
            log_callback(f"StreamMap skipped: source sheet not found ({strm_sheet_name})")
        return None

    preserved_by_desc = {}
    next_number = 1

    def _norm_text(value) -> str:
        return str(value or "").strip().lower()

    def _safe_int(value):
        try:
            return int(float(value))
        except Exception:
            return None

    def _make_backup_name(base_name: str) -> str:
        stamp = datetime.now().strftime("%m%d%H%M%S")
        suffix = f"-B{stamp}"
        max_base_len = 31 - len(suffix)
        trimmed = base_name[:max_base_len]
        return f"{trimmed}{suffix}"

    if map_sheet_name in workbook.sheetnames:
        old_ws = workbook[map_sheet_name]

        if preserve_numbering:
            for row in range(2, old_ws.max_row + 1):
                old_proii_desc = _norm_text(old_ws.cell(row=row, column=4).value)
                if not old_proii_desc:
                    old_proii_desc = _norm_text(old_ws.cell(row=row, column=3).value)
                desc_key = old_proii_desc
                if not desc_key:
                    continue

                num = _safe_int(old_ws.cell(row=row, column=1).value)
                if num is None:
                    continue

                old_selected = str(old_ws.cell(row=row, column=5).value or "").strip()
                old_custom = str(old_ws.cell(row=row, column=6).value or "").strip()
                if not old_selected:
                    old_selected = str(old_ws.cell(row=row, column=4).value or "").strip()
                    old_custom = str(old_ws.cell(row=row, column=5).value or "").strip()

                preserved_by_desc[desc_key] = {
                    "number": num,
                    "selected": old_selected or "N",
                    "custom": old_custom,
                }
                if num >= next_number:
                    next_number = num + 1

        if create_backup:
            backup_name = _make_backup_name(map_sheet_name)
            backup_ws = workbook.copy_worksheet(old_ws)
            backup_ws.title = backup_name

            if log_callback:
                log_callback(
                    f"StreamMap backup created: {backup_name} (preserved rows: {len(preserved_by_desc)})"
                )

        del workbook[map_sheet_name]

    source_ws = workbook[strm_sheet_name]
    map_ws = workbook.create_sheet(map_sheet_name)

    headers = [
        "PFD Stream No.",
        "PRO/II Stream Name",
        "HMB Stream Name Description",
        "PRO/II Stream Description",
        'Selected Custom Description "Y/N"',
        "Custom Stream Description",
    ]
    for col_idx, header in enumerate(headers, start=1):
        map_ws.cell(row=1, column=col_idx, value=header)

    header_fill = PatternFill(fill_type="solid", fgColor="D9E1F2")
    for col_idx in range(1, 7):
        cell = map_ws.cell(row=1, column=col_idx)
        cell.font = Font(bold=True)
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    map_ws.freeze_panes = "A2"
    map_ws.column_dimensions["A"].width = 16
    map_ws.column_dimensions["B"].width = 20
    map_ws.column_dimensions["C"].width = 34
    map_ws.column_dimensions["D"].width = 34
    map_ws.column_dimensions["E"].width = 30
    map_ws.column_dimensions["F"].width = 34

    last_col = source_ws.cell(row=2, column=source_ws.max_column).column
    for col in range(source_ws.max_column, 2, -1):
        if str(source_ws.cell(row=2, column=col).value or "").strip():
            last_col = col
            break

    desc_row = None
    for row_idx in range(1, source_ws.max_row + 1):
        if str(source_ws.cell(row=row_idx, column=1).value or "").strip().lower() == "stream description":
            desc_row = row_idx
            break

    out_row = 2
    new_count = 0
    for col in range(3, last_col + 1):
        stream_name = str(source_ws.cell(row=2, column=col).value or "").strip()
        if not stream_name:
            continue

        stream_desc = ""
        if desc_row is not None:
            stream_desc = str(source_ws.cell(row=desc_row, column=col).value or "").strip()

        desc_key = _norm_text(stream_desc if stream_desc else stream_name)
        preserved = preserved_by_desc.get(desc_key) if preserve_numbering else None

        if preserved is not None:
            row_number = preserved["number"]
            selected_flag = "Y" if str(preserved["selected"]).strip().upper() == "Y" else "N"
            custom_desc = preserved["custom"]
        else:
            row_number = next_number
            next_number += 1
            selected_flag = "N"
            custom_desc = ""

        map_ws.cell(row=out_row, column=1, value=row_number)
        map_ws.cell(row=out_row, column=2, value=stream_name)
        map_ws.cell(row=out_row, column=3, value=f'=IF(UPPER(E{out_row})="Y",F{out_row},D{out_row})')
        map_ws.cell(row=out_row, column=4, value=stream_desc if stream_desc else stream_name)
        map_ws.cell(row=out_row, column=5, value=selected_flag)
        map_ws.cell(row=out_row, column=6, value=custom_desc)

        out_row += 1
        new_count += 1

    last_data_row = max(2, out_row - 1)
    map_ws.auto_filter.ref = f"A1:F{last_data_row}"

    yn_validation = DataValidation(type="list", formula1='"Y,N"', allow_blank=False)
    map_ws.add_data_validation(yn_validation)
    yn_validation.add(f"E2:E{max(last_data_row, 2)}")

    if log_callback:
        log_callback(
            f"StreamMap created: {map_sheet_name} ({new_count} rows, preserved numbering rows: {len(preserved_by_desc)})"
        )

    return map_ws


def create_hmbl_sheet(workbook, prefix: str, log_callback=None, replace_existing: bool = False):
    """Create [Prefix]-HMBL from template and seed key input cells."""
    sheet_name = f"{prefix}-HMBL"
    existed_before = sheet_name in workbook.sheetnames

    if existed_before and not replace_existing:
        if log_callback:
            log_callback(f"HMBL already exists: {sheet_name} (preserved by setting)")
            log_callback(f"HMBL summary [{prefix}]: preserved ({sheet_name})")
        return workbook[sheet_name]

    ws = write_hmbl_template(workbook=workbook, sheet_name=sheet_name)
    ws["B1"] = prefix

    for col in range(7, ws.max_column + 1):
        col_letter = get_column_letter(col)
        ws[f"{col_letter}1"] = f'=IF({col_letter}6="","",ProII_StreamMap_ProIIStreamName($B$1,{col_letter}6))'
        ws[f"{col_letter}2"] = f'=IF({col_letter}6="","",ProII_StreamMap_ProIIDescription($B$1,{col_letter}6))'
        ws[f"{col_letter}8"] = f'=IF({col_letter}6="","",ProII_StreamMap_HMBDescription($B$1,{col_letter}6))'

        for row in range(10, 30):
            ws[f"{col_letter}{row}"] = (
                f'=IF(OR($B$1="",{col_letter}$1="",$B{row}=""),"",'
                f'IFERROR(ProII_LookUp_Stream_HMB($B$1,{col_letter}$1,$B{row},$F{row}),""))'
            )

        ws[f"{col_letter}30"] = (
            f'=IF(OR($B$1="",{col_letter}$1=""),"",SUM({col_letter}10:{col_letter}29))'
        )

        for row in range(32, min(ws.max_row + 1, 69)):
            ws[f"{col_letter}{row}"] = (
                f'=IF(OR($B$1="",{col_letter}$1="",$B{row}=""),"",'
                f'IFERROR(ProII_LookUp_Stream_HMB($B$1,{col_letter}$1,$B{row},$F{row}),""))'
            )

    if log_callback:
        log_callback(f"HMBL created: {sheet_name} (B1 and stream lookup formulas initialized)")
        outcome = "replaced" if existed_before else "created"
        log_callback(f"HMBL summary [{prefix}]: {outcome} ({sheet_name})")

    return ws


def auto_import_vba_modules(excel_path: str, log_callback=None) -> bool:
    """Automatically import VBA modules from assets/ folder into an .xlsm workbook."""
    if not excel_path.endswith(".xlsm"):
        if log_callback:
            log_callback("File is not macro-enabled (.xlsm), skipping VBA import.")
        return False

    if not check_vba_access():
        if log_callback:
            log_callback(
                "VBA access not enabled in Excel. VBA modules not imported. "
                "Enable in: File > Options > Trust Center > Trust access to VBA project object model"
            )
        return False

    def _resolve_module_path(module_file: str, assets_dir: str, root_dir: str) -> str:
        candidate_assets = os.path.join(assets_dir, module_file)
        if os.path.exists(candidate_assets):
            return candidate_assets
        candidate_root = os.path.join(root_dir, module_file)
        if os.path.exists(candidate_root):
            return candidate_root
        return ""

    def _is_disconnected_error(exc: Exception) -> bool:
        msg = str(exc).lower()
        return "-2147417848" in msg or "disconnected from its clients" in msg

    def _existing_vba_component_names(workbook_obj) -> set[str]:
        names = set()
        try:
            for comp in workbook_obj.VBProject.VBComponents:
                try:
                    names.add(str(comp.Name))
                except Exception:
                    pass
        except Exception:
            pass
        return names

    project_root = os.path.dirname(__file__)
    assets_path = os.path.join(project_root, "assets")
    bas_files = [
        "ProII_LookUps.bas",
        "ProII_UDFHelpers.bas",
        "ProII_Ribbon.bas",
        "ProII_AppEvents.cls",
        "LumpingModule.bas",
        "UOM.BAS",
    ]

    resolved_modules = []
    for bas_file in bas_files:
        bas_path = _resolve_module_path(bas_file, assets_path, project_root)
        if bas_path:
            resolved_modules.append((bas_file, bas_path))
        elif log_callback:
            log_callback(f"  Skipped: {bas_file} (not found in assets/ or project root)")

    if not resolved_modules:
        if log_callback:
            log_callback("No VBA modules were found to import.")
        return False

    expected_module_names = {parse_vba_module_name_from_file(path) for _, path in resolved_modules}

    for attempt in range(2):
        excel = None
        workbook = None
        coinit_done = False
        try:
            pythoncom.CoInitialize()
            coinit_done = True
            excel = win32com.client.DispatchEx("Excel.Application")
            configure_excel_automation_app(excel, log_callback=log_callback)

            if log_callback:
                log_callback(f"Opening {os.path.basename(excel_path)} for VBA import...")

            workbook = excel.Workbooks.Open(os.path.abspath(excel_path))
            imported_count = 0
            removed_count = 0
            legacy_removed = remove_legacy_uom_duplicate_modules(workbook)
            if legacy_removed and log_callback:
                log_callback(
                    f"  Removed {legacy_removed} legacy duplicate module(s) containing ConvertPressure()."
                )

            for bas_file, bas_path in resolved_modules:
                try:
                    module_name = parse_vba_module_name_from_file(bas_path)
                    if remove_vba_component_if_present(workbook, module_name):
                        removed_count += 1
                    workbook.VBProject.VBComponents.Import(bas_path)
                    imported_count += 1
                    if log_callback:
                        log_callback(f"  Imported: {bas_file} ({bas_path})")
                except Exception as exc:
                    if _is_disconnected_error(exc):
                        raise RuntimeError(f"Excel COM disconnected while importing {bas_file}: {exc}")
                    if log_callback:
                        log_callback(f"  Warning: Could not import {bas_file}: {exc}")

            if imported_count > 0:
                workbook.Save()
                if log_callback:
                    log_callback(
                        f"VBA modules saved successfully ({imported_count} imported, {removed_count} replaced, {legacy_removed} legacy duplicates removed)."
                    )
                return True

            existing_names = _existing_vba_component_names(workbook)
            intact_modules = sorted(expected_module_names.intersection(existing_names))
            if intact_modules:
                if log_callback:
                    log_callback(
                        "No new VBA modules imported, but existing modules are intact: "
                        + ", ".join(intact_modules)
                    )
                return True

            if log_callback:
                log_callback("No VBA modules were imported and none were detected in workbook.")
            return False

        except Exception as exc:
            if _is_disconnected_error(exc) and attempt == 0:
                if log_callback:
                    log_callback("Excel COM disconnected during VBA import. Retrying once...")
                continue
            if log_callback:
                log_callback(f"Error during VBA import: {exc}")
            return False
        finally:
            try:
                if workbook:
                    workbook.Close()
            except Exception:
                pass
            try:
                if excel:
                    excel.DisplayAlerts = True
                    excel.Quit()
            except Exception:
                pass
            try:
                if coinit_done:
                    pythoncom.CoUninitialize()
            except Exception:
                pass

    return False
