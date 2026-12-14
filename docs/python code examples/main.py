import sys
import os

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QFileDialog, QMessageBox, QVBoxLayout, QWidget,
    QTextEdit, QInputDialog, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout,
    QGroupBox, QLabel
)
from PySide6.QtGui import QIcon
from PySide6.QtCore import QThread, QSettings
from batch_table_utils import (
    build_normalized_batch_entries,
    load_batch_json,
    populate_table_from_batch_data,
    save_batch_json,
    table_to_batch_data,
)
from export_workers import BatchExportWorker
from excel_vba_services import check_excel_automation
from help_dialog import show_about_dialog
from ui_file_vba_workflows import (
    handle_import_extraction_folder,
    handle_save_extraction_package,
    handle_import_vba_modules,
    handle_open_proii_file,
    handle_reimport_app_vba_modules,
)
from ui_export_workflow import (
    cleanup_export_worker,
    handle_export_to_excel,
    on_export_error,
    on_export_finished,
    on_export_progress,
    start_export_worker,
)
from ui_menu_toolbar import create_menu_bar as build_menu_bar, create_toolbar as build_toolbar
from ui_stream_viewer_window import StreamViewerWindow
import textwrap

# Export workers and Excel/VBA service logic are split into dedicated modules.

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pro/II Data Exporter")
        self.setGeometry(100, 100, 800, 600)

        self.streammap_preserve_numbering = True
        self.streammap_backup_on_overwrite = True
        self.replace_existing_hmbl = False
        self.hide_imported_sheets_except_hmbl_streammap = False
        self.load_app_settings()

        # Initialize batch table data
        self.batch_data = []

        # Initialize other attributes before GUI wiring so setup can assign them safely.
        self.P2SRV = None
        self.P2DB = None
        self.proii_file = None
        self.excel_file = None
        self.extraction_json_path = None
        self.extraction_payload = None
        self.viewer_window = None
        self._export_thread = None
        self._export_worker = None
        self._batch_export_thread = None
        self._batch_export_worker = None

        # Add icons path as class attribute first
        self.icons_path = os.path.join(os.path.dirname(__file__), 'assets')

        # Initialize GUI elements
        self.setup_gui()
        
        # Set up the application icon
        icon_path = os.path.join(self.icons_path, 'app.ico')
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        else:
            self.log_message("Warning: Icon file not found at: " + icon_path)

        # Check Excel automation
        self.excel_automation_available = check_excel_automation()
        if not self.excel_automation_available:
            self.log_message(
                "Excel automation check failed at startup; macro-enabled workbook features may be unavailable."
            )

    @staticmethod
    def _to_bool(value, default=True):
        if value is None:
            return default
        if isinstance(value, bool):
            return value
        return str(value).strip().lower() in ("1", "true", "yes", "y", "on")

    def load_app_settings(self):
        settings = QSettings("PROII_Export", "PROII_Export")
        self.streammap_preserve_numbering = self._to_bool(
            settings.value("streammap_preserve_numbering", True),
            True,
        )
        self.streammap_backup_on_overwrite = self._to_bool(
            settings.value("streammap_backup_on_overwrite", True),
            True,
        )
        self.replace_existing_hmbl = self._to_bool(
            settings.value("replace_existing_hmbl", False),
            False,
        )
        self.hide_imported_sheets_except_hmbl_streammap = self._to_bool(
            settings.value("hide_imported_sheets_except_hmbl_streammap", False),
            False,
        )

    def save_app_settings(self):
        settings = QSettings("PROII_Export", "PROII_Export")
        settings.setValue("streammap_preserve_numbering", self.streammap_preserve_numbering)
        settings.setValue("streammap_backup_on_overwrite", self.streammap_backup_on_overwrite)
        settings.setValue("replace_existing_hmbl", self.replace_existing_hmbl)
        settings.setValue(
            "hide_imported_sheets_except_hmbl_streammap",
            self.hide_imported_sheets_except_hmbl_streammap,
        )

    def setup_gui(self):
        """Set up all GUI elements."""
        central_widget = QWidget()
        layout = QVBoxLayout()

        # Add terminal window
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setStyleSheet("""
            QTextEdit {
            background-color: #1E1E1E;
            color: #FFFFFF;
            font-family: Consolas, monospace;
            font-size: 10pt;
            padding: 5px;
            }
        """)
        layout.addWidget(self.terminal)

        # Batch processing section
        batch_group = QGroupBox("Batch Processing")
        batch_layout = QVBoxLayout()

        # Add batch table
        self.batch_table = QTableWidget()
        self.batch_table.setColumnCount(3)
        self.batch_table.setHorizontalHeaderLabels(["Case Name", "Workbook Path", "Simulation Path"])
        batch_layout.addWidget(self.batch_table)

        # Add buttons for batch operations
        button_layout = QHBoxLayout()
        add_button = QPushButton("Add Entry")
        add_button.clicked.connect(self.add_batch_entry)
        button_layout.addWidget(add_button)

        delete_button = QPushButton("Delete Entry")
        delete_button.clicked.connect(self.delete_batch_entry)
        button_layout.addWidget(delete_button)

        save_button = QPushButton("Save Batch")
        save_button.clicked.connect(self.save_batch_to_json)
        button_layout.addWidget(save_button)

        load_button = QPushButton("Load Batch")
        load_button.clicked.connect(self.load_batch_from_json)
        button_layout.addWidget(load_button)

        export_button = QPushButton("Export Batch (Auto)")
        export_button.clicked.connect(self.export_batch_to_excel)
        button_layout.addWidget(export_button)

        export_batch_xlsx_button = QPushButton("Batch Data Only")
        export_batch_xlsx_button.clicked.connect(self.export_batch_to_xlsx_only)
        button_layout.addWidget(export_batch_xlsx_button)

        export_batch_full_button = QPushButton("Batch Full Monty")
        export_batch_full_button.clicked.connect(self.export_batch_to_xlsm_full)
        button_layout.addWidget(export_batch_full_button)

        batch_layout.addLayout(button_layout)
        batch_group.setLayout(batch_layout)
        layout.addWidget(batch_group)

        # App-wide status bar placed below batch functionality.
        self.status_bar_label = QLabel("Status: Ready")
        self.status_bar_label.setStyleSheet(
            "QLabel {"
            "background-color: #2D2D30;"
            "color: #DCDCDC;"
            "padding: 6px 10px;"
            "border: 1px solid #3E3E42;"
            "border-radius: 4px;"
            "}"
        )
        layout.addWidget(self.status_bar_label)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
        
        # Menu bar
        self.create_menu_bar()
        # Toolbar
        self.create_toolbar()

    def ensure_viewer_window(self):
        if self.viewer_window is None:
            self.viewer_window = StreamViewerWindow(self)
            self.viewer_window.stream_dashboard.load_package_requested.connect(self.import_extraction_folder)
            self.viewer_window.stream_dashboard.save_package_requested.connect(self.save_extraction_package)
            if self.extraction_payload is not None:
                self.viewer_window.set_payload(self.extraction_payload)
            if self.extraction_json_path is not None:
                self.viewer_window.set_loaded_package_info(self.extraction_json_path)
        return self.viewer_window

    def show_stream_viewer(self):
        viewer = self.ensure_viewer_window()
        if self.extraction_payload is not None:
            viewer.set_payload(self.extraction_payload)
        viewer.show()
        viewer.raise_()
        viewer.activateWindow()

    def set_status(self, message: str):
        """Update the app status label and process events for immediate UI feedback."""
        if hasattr(self, "status_bar_label") and self.status_bar_label is not None:
            self.status_bar_label.setText(f"Status: {message}")
            self.status_bar_label.setToolTip(message)
            QApplication.processEvents()

    def set_status_progress(self, percent: int, message: str):
        """Show overview status with a progress percentage."""
        pct = max(0, min(100, int(percent)))
        compact = message
        if len(compact) > 48:
            compact = compact[:45] + "..."

        if hasattr(self, "status_bar_label") and self.status_bar_label is not None:
            self.status_bar_label.setText(f"Status: {pct}% - {compact}")
            self.status_bar_label.setToolTip(f"{pct}% | {message}")
            QApplication.processEvents()
        else:
            self.set_status(f"{pct}% - {compact}")

    def set_batch_status(self, message: str):
        """Backward-compatible wrapper for batch status updates."""
        self.set_status(f"Batch: {message}")

    def create_menu_bar(self):
        build_menu_bar(self)

    def toggle_streammap_preserve_numbering(self, checked: bool):
        self.streammap_preserve_numbering = bool(checked)
        self.save_app_settings()
        mode = "ON" if self.streammap_preserve_numbering else "OFF"
        self.log_message(f"Setting updated: Preserve StreamMap numbering = {mode}")

    def toggle_streammap_backup_on_overwrite(self, checked: bool):
        self.streammap_backup_on_overwrite = bool(checked)
        self.save_app_settings()
        mode = "ON" if self.streammap_backup_on_overwrite else "OFF"
        self.log_message(f"Setting updated: StreamMap backup on overwrite = {mode}")

    def toggle_replace_existing_hmbl(self, checked: bool):
        self.replace_existing_hmbl = bool(checked)
        self.save_app_settings()
        mode = "ON" if self.replace_existing_hmbl else "OFF (preserve existing)"
        self.log_message(f"Setting updated: Replace existing HMBL on export = {mode}")

    def toggle_hide_imported_sheets_except_hmbl_streammap(self, checked: bool):
        self.hide_imported_sheets_except_hmbl_streammap = bool(checked)
        self.save_app_settings()
        mode = "ON" if self.hide_imported_sheets_except_hmbl_streammap else "OFF"
        self.log_message(f"Setting updated: Hide imported sheets except HMBL/StreamMap = {mode}")

    def create_toolbar(self):
        build_toolbar(self)

    def open_proii_file(self):
        handle_open_proii_file(self)

    def import_extraction_folder(self):
        handle_import_extraction_folder(self)

    def save_extraction_package(self):
        handle_save_extraction_package(self)

    def export_dashboard_presets(self):
        viewer = self.ensure_viewer_window()
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Dashboard Presets",
            "",
            "Dashboard Presets (*.json)",
        )
        if not file_path:
            self.set_status("Dashboard preset export cancelled")
            return
        if not file_path.lower().endswith(".json"):
            file_path += ".json"
        output_path = viewer.export_dashboard_presets_to_path(file_path)
        self.log_message(f"Dashboard presets exported to {output_path}")
        self.set_status(f"Dashboard presets exported: {output_path.name}")

    def import_dashboard_presets(self):
        viewer = self.ensure_viewer_window()
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Import Dashboard Presets",
            "",
            "Dashboard Presets (*.json)",
        )
        if not file_path:
            self.set_status("Dashboard preset import cancelled")
            return
        try:
            input_path = viewer.import_dashboard_presets_from_path(file_path)
        except Exception as exc:
            QMessageBox.critical(self, "Import Failed", f"Could not load preset file:\n{exc}")
            self.set_status("Dashboard preset import failed")
            return
        self.log_message(f"Dashboard presets imported from {input_path}")
        self.set_status(f"Dashboard presets imported: {input_path.name}")

    def import_dashboard_presets_from_data(self, data: dict):
        viewer = self.ensure_viewer_window()
        viewer.load_dashboard_presets_from_data(data)
        self.log_message("Dashboard presets imported from extraction package")

    def set_extraction_payload(self, payload: dict | None):
        self.extraction_payload = payload
        if self.viewer_window is not None:
            self.viewer_window.set_payload(payload)

    def set_loaded_package_info(self, extraction_path, preset_path=None):
        if self.viewer_window is not None:
            self.viewer_window.set_loaded_package_info(extraction_path, preset_path)

    def log_message(self, message: str):
        """Add a message to the terminal window and process events to update in real time."""
        self.terminal.append(message)
        # Auto-scroll to bottom
        self.terminal.verticalScrollBar().setValue(
            self.terminal.verticalScrollBar().maximum()
        )
        # Process events to update the GUI immediately
        QApplication.processEvents()

    def clear_terminal(self):
        """Clear all text from the terminal window."""
        self.terminal.clear()
        self.log_message("Terminal cleared")
        self.set_status("Terminal cleared")

    def export_to_excel(self, mode: str = "auto"):
        handle_export_to_excel(self, mode=mode)

    def export_to_xlsx_only(self):
        """Export data only to .xlsx (no ribbon, no VBA import)."""
        self.export_to_excel(mode="xlsx")

    def export_to_xlsm_full(self):
        """Export full feature workbook to .xlsm with ribbon and VBA modules."""
        self.export_to_excel(mode="xlsm")

    def _start_export_worker(self, proii_file: str, excel_path: str, prefix: str):
        start_export_worker(self, proii_file, excel_path, prefix)

    def _cleanup_export_worker(self):
        cleanup_export_worker(self)

    def _on_export_finished(self, excel_path: str):
        on_export_finished(self, excel_path)

    def _on_export_error(self, error_msg: str):
        on_export_error(self, error_msg)

    def _on_export_progress(self, percent: int, message: str):
        on_export_progress(self, percent, message)

    def import_vba_modules(self):
        handle_import_vba_modules(self)

    def reimport_app_vba_modules(self):
        handle_reimport_app_vba_modules(self)

    def show_about(self):
        """Show a tabbed Help dialog with overview, workflow, and troubleshooting guidance."""
        show_about_dialog(self)

    def add_batch_entry(self):
        """Add a new entry to the batch table."""
        case_name, ok = QInputDialog.getText(self, "Case Name", "Enter case name (prefix):")
        if not ok or not case_name.strip():
            return

        workbook_path, _ = QFileDialog.getSaveFileName(self, "Select Workbook", "", "Excel Files (*.xlsx *.xlsm)")
        if not workbook_path:
            return

        simulation_path, _ = QFileDialog.getOpenFileName(self, "Select Simulation File", "", "Pro/II Files (*.pr1 *.prz)")
        if not simulation_path:
            return

        row_position = self.batch_table.rowCount()
        self.batch_table.insertRow(row_position)
        self.batch_table.setItem(row_position, 0, QTableWidgetItem(case_name.strip()))
        self.batch_table.setItem(row_position, 1, QTableWidgetItem(workbook_path))
        self.batch_table.setItem(row_position, 2, QTableWidgetItem(simulation_path))
        self.set_batch_status(f"Added entry '{case_name.strip()}'")

    def delete_batch_entry(self):
        """Delete the selected entry from the batch table."""
        selected_row = self.batch_table.currentRow()
        if selected_row != -1:
            case_item = self.batch_table.item(selected_row, 0)
            self.batch_table.removeRow(selected_row)
            case_name = case_item.text() if case_item else "row"
            self.set_batch_status(f"Deleted entry '{case_name}'")
        else:
            self.set_batch_status("No row selected for deletion")

    def save_batch_to_json(self):
        """Save the batch table to a JSON file."""
        batch_data = table_to_batch_data(self.batch_table)

        json_path, _ = QFileDialog.getSaveFileName(self, "Save Batch File", "", "JSON Files (*.json)")
        if json_path:
            save_batch_json(json_path, batch_data)
            self.log_message(f"Batch saved to {json_path}")
            self.set_batch_status(f"Batch saved to {os.path.basename(json_path)}")

    def load_batch_from_json(self):
        """Load the batch table from a JSON file."""
        json_path, _ = QFileDialog.getOpenFileName(self, "Load Batch File", "", "JSON Files (*.json)")
        if json_path:
            batch_data = load_batch_json(json_path)
            populate_table_from_batch_data(self.batch_table, batch_data, QTableWidgetItem)

            self.log_message(f"Batch loaded from {json_path}")
            self.set_batch_status(f"Batch loaded from {os.path.basename(json_path)}")

    def export_batch_to_excel(self, mode: str = "auto"):
        """Export all entries in the batch table to their respective Excel files."""
        if self._batch_export_thread is not None:
            QMessageBox.warning(self, "Batch Export In Progress", "Please wait for the current batch export to finish.")
            return

        batch_entries = build_normalized_batch_entries(self.batch_table, mode=mode)

        if not batch_entries:
            QMessageBox.warning(self, "No Batch Entries", "Please add at least one batch entry before exporting.")
            self.set_batch_status("No entries to export")
            return

        if mode == "xlsx":
            self.log_message("Batch mode selected: Data Only (.xlsx) for all entries.")
        elif mode == "xlsm":
            self.log_message("Batch mode selected: Full Monty (.xlsm + Ribbon + VBA) for all entries.")
        else:
            self.log_message("Batch mode selected: Auto (use each entry's extension).")

        self.log_message("Starting background batch export...")
        self.set_status_progress(0, f"Batch export: 0/{len(batch_entries)} case(s)")
        self._batch_export_thread = QThread()
        self._batch_export_worker = BatchExportWorker(
            batch_entries,
            preserve_streammap_numbering=self.streammap_preserve_numbering,
            backup_streammap_on_overwrite=self.streammap_backup_on_overwrite,
            replace_existing_hmbl=self.replace_existing_hmbl,
            hide_imported_sheets_except_hmbl_streammap=self.hide_imported_sheets_except_hmbl_streammap,
        )
        self._batch_export_worker.moveToThread(self._batch_export_thread)

        self._batch_export_thread.started.connect(self._batch_export_worker.run)
        self._batch_export_worker.log.connect(self.log_message)
        self._batch_export_worker.progress.connect(self._on_batch_export_progress)
        self._batch_export_worker.finished.connect(self._on_batch_export_finished)
        self._batch_export_worker.error.connect(self._on_batch_export_error)
        self._batch_export_worker.finished.connect(self._cleanup_batch_export_worker)
        self._batch_export_worker.error.connect(self._cleanup_batch_export_worker)

        self._batch_export_thread.start()

    def export_batch_to_xlsx_only(self):
        """Batch export data only to .xlsx (no ribbon/VBA)."""
        self.export_batch_to_excel(mode="xlsx")

    def export_batch_to_xlsm_full(self):
        """Batch export full feature workbooks to .xlsm with ribbon and VBA."""
        self.export_batch_to_excel(mode="xlsm")

    def _cleanup_batch_export_worker(self):
        if self._batch_export_thread is not None:
            self._batch_export_thread.quit()
            self._batch_export_thread.wait()
        self._batch_export_thread = None
        self._batch_export_worker = None

    def _on_batch_export_finished(self, completed_count: int):
        self.set_status_progress(100, f"Batch completed {completed_count} case(s)")
        QMessageBox.information(self, "Batch Export Complete", f"Successfully processed {completed_count} case(s).")

    def _on_batch_export_error(self, error_msg: str):
        self.log_message(f"ERROR: {error_msg}")
        self.set_batch_status("Batch export failed")
        QMessageBox.critical(self, "Batch Export Failed", error_msg)

    def _on_batch_export_progress(self, percent: int, message: str):
        self.set_status_progress(percent, message)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
