import os

from PySide6.QtCore import QThread
from PySide6.QtWidgets import QFileDialog, QInputDialog, QLineEdit, QMessageBox

from export_workers import ExportWorker
from stream_json_io import get_stream_export_json_path, load_stream_export_json


def handle_export_to_excel(window, mode: str = "auto") -> None:
    if not window.proii_file:
        QMessageBox.warning(window, "No File Selected", "Please select a Pro/II file first.")
        window.set_status("Export blocked: no PRO/II file selected")
        return

    if mode == "xlsx":
        dialog_filter = "Excel Workbook (*.xlsx)"
        dialog_title = "Save Data-Only Excel File (.xlsx)"
    elif mode == "xlsm":
        dialog_filter = "Excel Macro-Enabled Workbook (*.xlsm)"
        dialog_title = "Save Full Monty Excel File (.xlsm)"
    else:
        dialog_filter = "Excel Workbook (*.xlsx);;Excel Macro-Enabled Workbook (*.xlsm)"
        dialog_title = "Save Excel File"

    excel_path, _selected_filter = QFileDialog.getSaveFileName(
        window,
        dialog_title,
        "",
        dialog_filter,
    )
    if not excel_path:
        window.set_status("Export cancelled")
        return

    if mode == "xlsx" and not excel_path.lower().endswith(".xlsx"):
        excel_path += ".xlsx"
    elif mode == "xlsm" and not excel_path.lower().endswith(".xlsm"):
        excel_path += ".xlsm"

    if os.path.exists(excel_path):
        response = QMessageBox.question(
            window,
            "Update Existing Workbook",
            "The selected workbook already exists.\n\n"
            "Continue and update matching [Prefix]-* sheets in this workbook?\n"
            "(This does not replace the entire workbook file.)",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes,
        )
        if response != QMessageBox.Yes:
            window.set_status("Export cancelled: existing workbook update not confirmed")
            return

    prefix_text, ok = QInputDialog.getText(
        window,
        "Sheet Name Prefix",
        "<html><body>"
        "<p style='font-size: 12pt; font-weight: bold;'>Enter Prefix for Sheet Names</p>"
        "<p>This prefix will be added to all worksheet names to make them unique.</p>"
        "<p style='font-style: italic; color: #666666;'>Examples: Case1, SOR, EOR</p>"
        "<p style='font-weight: bold;'>Sheet names will be:</p>"
        "<ul>"
        "<li>[Prefix]-Strm</li>"
        "<li>[Prefix]-StreamMap</li>"
        "<li>[Prefix]-Calc</li>"
        "<li>[Prefix]-Pumps</li>"
        "<li>[Prefix]-Hx</li>"
        "<li>[Prefix]-Comp</li>"
        "<li>[Prefix]-Col</li>"
        "<li>[Prefix]-Flash</li>"
        "<li>[Prefix]-Components</li>"
        "<li>[Prefix]-HMBL</li>"
        "</ul>"
        "<p style='color: #666666;'>Note: Existing sheets with matching names will be updated with new data. "
        "Existing [Prefix]-HMBL is preserved by default (toggle in Settings menu).</p>"
        "</body></html>",
        QLineEdit.Normal,
        "",
    )

    if not ok or not prefix_text.strip():
        window.log_message("Prefix input cancelled or empty. Aborting export.")
        window.set_status("Export cancelled: prefix missing")
        return

    prefix = prefix_text.strip()
    window.excel_file = excel_path
    start_export_worker(window, window.proii_file, excel_path, prefix)


def start_export_worker(window, proii_file: str, excel_path: str, prefix: str) -> None:
    if window._export_thread is not None:
        QMessageBox.warning(window, "Export In Progress", "Please wait for the current export to finish.")
        window.set_status("Export already in progress")
        return

    window.log_message("Starting background export...")
    window.set_status_progress(0, "Starting export")
    window._export_thread = QThread()
    window._export_worker = ExportWorker(
        proii_file,
        excel_path,
        prefix,
        preserve_streammap_numbering=window.streammap_preserve_numbering,
        backup_streammap_on_overwrite=window.streammap_backup_on_overwrite,
        replace_existing_hmbl=window.replace_existing_hmbl,
        hide_imported_sheets_except_hmbl_streammap=window.hide_imported_sheets_except_hmbl_streammap,
    )
    window._export_worker.moveToThread(window._export_thread)

    window._export_thread.started.connect(window._export_worker.run)
    window._export_worker.log.connect(window.log_message)
    window._export_worker.progress.connect(window._on_export_progress)
    window._export_worker.finished.connect(window._on_export_finished)
    window._export_worker.error.connect(window._on_export_error)
    window._export_worker.finished.connect(window._cleanup_export_worker)
    window._export_worker.error.connect(window._cleanup_export_worker)

    window._export_thread.start()


def cleanup_export_worker(window) -> None:
    if window._export_thread is not None:
        window._export_thread.quit()
        window._export_thread.wait()
    window._export_thread = None
    window._export_worker = None


def on_export_finished(window, excel_path: str) -> None:
    window.set_status_progress(100, f"Export completed: {os.path.basename(excel_path)}")
    json_path = get_stream_export_json_path(excel_path)
    if json_path.exists():
        try:
            payload = load_stream_export_json(json_path)
            if hasattr(window, "set_extraction_payload"):
                window.set_extraction_payload(payload)
            window.extraction_json_path = str(json_path)
        except Exception as exc:
            window.log_message(f"Warning: could not load stream JSON artifact: {exc}")
    QMessageBox.information(window, "Export Successful", f"Data exported to {excel_path}")


def on_export_error(window, error_msg: str) -> None:
    window.log_message(f"ERROR: {error_msg}")
    window.set_status("Export failed")
    QMessageBox.critical(window, "Export Failed", error_msg)


def on_export_progress(window, percent: int, message: str) -> None:
    window.set_status_progress(percent, message)
