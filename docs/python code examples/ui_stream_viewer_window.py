from __future__ import annotations

from PySide6.QtWidgets import QMainWindow

from ui_stream_dashboard import build_stream_dashboard_widget


class StreamViewerWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Stream Viewer")
        self.setMinimumSize(1100, 750)

        self.stream_dashboard = build_stream_dashboard_widget(self)
        self.setCentralWidget(self.stream_dashboard)

    def set_payload(self, payload):
        self.stream_dashboard.set_payload(payload)

    def set_loaded_package_info(self, extraction_path, preset_path=None, manifest_path=None):
        self.stream_dashboard.set_loaded_package_info(extraction_path, preset_path, manifest_path)

    def set_loaded_package_summary(self, extraction_payload, preset_path=None, manifest_path=None):
        self.stream_dashboard.set_loaded_package_summary(extraction_payload, preset_path, manifest_path)

    def load_dashboard_presets_from_data(self, data):
        self.stream_dashboard.load_dashboard_presets_from_data(data)

    def export_dashboard_presets_to_path(self, file_path):
        return self.stream_dashboard.export_dashboard_presets_to_path(file_path)

    def import_dashboard_presets_from_path(self, file_path):
        return self.stream_dashboard.import_dashboard_presets_from_path(file_path)

    def serialize_dashboard_presets(self):
        return self.stream_dashboard.serialize_dashboard_presets()