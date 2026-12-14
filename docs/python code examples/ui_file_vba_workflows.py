import os
from pathlib import Path

import win32com.client
from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QFileDialog, QMessageBox

from excel_vba_services import (
    auto_import_vba_modules,
    check_vba_access,
    configure_excel_automation_app,
    parse_vba_module_name_from_file,
    remove_vba_component_if_present,
)
from stream_json_io import load_stream_export_package, write_stream_export_package


def handle_open_proii_file(window) -> None:
    settings = QSettings("PROII_Export", "PROII_Export")
    last_dir = settings.value("last_proii_dir", "")
    window.set_status("Selecting PRO/II file...")
    file_path, _ = QFileDialog.getOpenFileName(
        window, "Select Pro/II File", last_dir, "Pro/II Files (*.pr1 *.prz)"
    )
    if file_path:
        window.proii_file = file_path.replace("/", "\\")
        settings.setValue("last_proii_dir", os.path.dirname(window.proii_file))
        QMessageBox.information(window, "File Selected", f"Selected file: {window.proii_file}")
        window.set_status(f"PRO/II file selected: {os.path.basename(window.proii_file)}")
    else:
        window.set_status("PRO/II file selection cancelled")


def handle_import_extraction_folder(window) -> None:
    settings = QSettings("PROII_Export", "PROII_Export")
    last_dir = settings.value("last_extraction_dir", "")
    window.set_status("Selecting extraction folder...")
    folder_path = QFileDialog.getExistingDirectory(
        window,
        "Select Extraction Folder",
        last_dir,
    )
    if not folder_path:
        window.set_status("Extraction folder selection cancelled")
        return

    try:
        package = load_stream_export_package(folder_path)
    except Exception as exc:
        QMessageBox.critical(window, "Import Failed", f"Could not load extraction data:\n{exc}")
        window.log_message(f"Extraction folder import failed: {exc}")
        window.set_status("Extraction folder import failed")
        return

    settings.setValue("last_extraction_dir", folder_path)
    extraction_path = package["extraction_path"]
    window.extraction_json_path = str(extraction_path)
    window.extraction_payload = package["extraction_payload"]
    if hasattr(window, "set_extraction_payload"):
        window.set_extraction_payload(package["extraction_payload"])

    preset_path = package.get("preset_path")
    preset_payload = package.get("preset_payload")
    if preset_path is not None and preset_payload is not None and hasattr(window, "import_dashboard_presets_from_data"):
        try:
            window.import_dashboard_presets_from_data(preset_payload)
            window.log_message(f"Loaded dashboard presets: {preset_path}")
        except Exception as exc:
            window.log_message(f"Warning: dashboard preset import failed: {exc}")

    if hasattr(window, "viewer_window") and window.viewer_window is not None:
        manifest_path = package.get("manifest_path")
        window.viewer_window.set_loaded_package_info(extraction_path, preset_path, manifest_path)
        window.viewer_window.set_loaded_package_summary(package["extraction_payload"], preset_path, manifest_path)

    window.log_message(f"Loaded extraction JSON: {extraction_path}")
    window.set_status(f"Extraction loaded: {extraction_path.name}")


def handle_save_extraction_package(window) -> None:
    if not getattr(window, "extraction_payload", None):
        QMessageBox.warning(window, "No Extraction Loaded", "Load or export an extraction before saving a package.")
        window.set_status("Package save blocked: no extraction loaded")
        return

    settings = QSettings("PROII_Export", "PROII_Export")
    last_dir = settings.value("last_package_dir", settings.value("last_extraction_dir", ""))
    window.set_status("Selecting package folder...")
    folder_path = QFileDialog.getExistingDirectory(
        window,
        "Select Package Folder",
        last_dir,
    )
    if not folder_path:
        window.set_status("Package save cancelled")
        return

    preset_payload = None
    if hasattr(window, "viewer_window") and window.viewer_window is not None:
        preset_payload = window.viewer_window.serialize_dashboard_presets()

    try:
        package_paths = write_stream_export_package(
            folder_path,
            window.extraction_payload,
            preset_payload=preset_payload,
            extraction_json_path=getattr(window, "extraction_json_path", None),
        )
    except Exception as exc:
        QMessageBox.critical(window, "Package Save Failed", f"Could not save package:\n{exc}")
        window.log_message(f"Package save failed: {exc}")
        window.set_status("Package save failed")
        return

    settings.setValue("last_package_dir", folder_path)
    extraction_path = package_paths["extraction_path"]
    preset_path = package_paths.get("preset_path")
    manifest_path = package_paths.get("manifest_path")
    window.log_message(f"Saved extraction package JSON: {extraction_path}")
    if preset_path is not None:
        window.log_message(f"Saved dashboard preset JSON: {preset_path}")
    if hasattr(window, "viewer_window") and window.viewer_window is not None:
        window.viewer_window.set_loaded_package_info(extraction_path, preset_path, manifest_path)
        window.viewer_window.set_loaded_package_summary(window.extraction_payload, preset_path, manifest_path)
    window.set_status(f"Package saved: {Path(folder_path).name}")


def handle_import_vba_modules(window) -> None:
    """Import VBA modules from .bas/.cls files into an existing workbook."""
    window.set_status("Starting VBA module import...")
    if not check_vba_access():
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle("VBA Access Not Enabled")
        msg.setText("Excel VBA Project Access is not enabled")
        msg.setInformativeText(
            "To enable programmatic access to VBA:\n\n"
            "1. Open Excel\n"
            "2. Go to File > Options > Trust Center\n"
            "3. Click 'Trust Center Settings'\n"
            "4. Select 'Macro Settings'\n"
            "5. Check 'Trust access to the VBA project object model'\n"
            "6. Click OK and restart Excel"
        )
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec()
        window.set_status("VBA import blocked: Excel VBA access disabled")
        return

    try:
        excel_file, _ = QFileDialog.getOpenFileName(
            window,
            "Select Existing Excel Workbook",
            "",
            "Excel Macro-Enabled Workbook (*.xlsm)",
        )
        if not excel_file:
            window.set_status("VBA import cancelled")
            return

        bas_folder = QFileDialog.getExistingDirectory(
            window, "Select Folder Containing .bas Files"
        )
        if not bas_folder:
            window.set_status("VBA import cancelled")
            return

        excel_file = os.path.normpath(excel_file)

        try:
            if os.path.exists(excel_file):
                with open(excel_file, "r+b"):
                    pass
        except IOError:
            QMessageBox.critical(
                window,
                "File Access Error",
                "The selected file is being used by another program. Please close it and try again.",
            )
            window.set_status("VBA import failed: workbook is locked")
            return

        window.log_message(f"Opening Excel workbook: {excel_file}")
        excel = win32com.client.Dispatch("Excel.Application")
        configure_excel_automation_app(excel, log_callback=window.log_message)

        try:
            workbook = excel.Workbooks.Open(os.path.abspath(excel_file))
            bas_files_imported = 0
            for bas_file in os.listdir(bas_folder):
                if bas_file.lower().endswith((".bas", ".cls")):
                    bas_file_path = os.path.normpath(os.path.join(bas_folder, bas_file))
                    try:
                        module_name = parse_vba_module_name_from_file(bas_file_path)
                        remove_vba_component_if_present(workbook, module_name)
                        workbook.VBProject.VBComponents.Import(bas_file_path)
                        window.log_message(f"Imported: {bas_file}")
                        bas_files_imported += 1
                    except Exception as exc:
                        window.log_message(f"Error importing {bas_file}: {exc}")

            workbook.Save()

            if bas_files_imported > 0:
                QMessageBox.information(
                    window,
                    "Import Complete",
                    f"Successfully imported {bas_files_imported} VBA modules.",
                )
                window.set_status(f"VBA import completed: {bas_files_imported} module(s)")
            else:
                QMessageBox.warning(
                    window,
                    "No Modules Imported",
                    "No .bas files were found in the selected folder.",
                )
                window.set_status("VBA import completed: no modules found")

        except Exception as exc:
            window.log_message(f"Excel operation error: {exc}")
            raise
        finally:
            try:
                if "workbook" in locals():
                    workbook.Close()
                excel.DisplayAlerts = True
                excel.Quit()
            except Exception:
                pass

    except Exception as exc:
        QMessageBox.critical(
            window,
            "Error",
            f"An error occurred while importing VBA modules:\n{exc}",
        )
        window.log_message(f"Error: {exc}")
        window.set_status("VBA import failed")


def handle_reimport_app_vba_modules(window) -> None:
    """Re-import built-in app VBA modules using the same pipeline as Full Monty export."""
    window.set_status("Selecting workbook for app VBA re-import...")

    excel_file, _ = QFileDialog.getOpenFileName(
        window,
        "Select Existing Excel Workbook",
        "",
        "Excel Macro-Enabled Workbook (*.xlsm)",
    )
    if not excel_file:
        window.set_status("App VBA re-import cancelled")
        return

    excel_file = os.path.normpath(excel_file)
    window.log_message(f"Re-importing app VBA modules into: {excel_file}")
    window.set_status("Running app VBA re-import...")

    success = auto_import_vba_modules(excel_file, log_callback=window.log_message)
    if success:
        window.set_status("App VBA re-import completed")
        QMessageBox.information(
            window,
            "Re-import Complete",
            "Built-in app VBA modules were imported successfully.",
        )
    else:
        window.set_status("App VBA re-import failed")
        QMessageBox.warning(
            window,
            "Re-import Failed",
            "Built-in app VBA re-import did not complete successfully. Check terminal log for details.",
        )
