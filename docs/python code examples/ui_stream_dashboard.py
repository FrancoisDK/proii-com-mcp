from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from PySide6.QtCore import Qt, QSettings, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTabWidget,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
    QTableWidget,
    QTableWidgetItem,
)

from stream_unit_conversion import UNIT_PROFILES, format_display_text


def _flatten_mapping(value: Any, prefix: str = "") -> list[tuple[str, Any]]:
    rows: list[tuple[str, Any]] = []
    if isinstance(value, dict):
        for key, item in value.items():
            label = f"{prefix}.{key}" if prefix else str(key)
            rows.extend(_flatten_mapping(item, label))
        return rows

    if isinstance(value, list):
        for index, item in enumerate(value):
            label = f"{prefix}[{index}]" if prefix else f"[{index}]"
            rows.extend(_flatten_mapping(item, label))
        return rows

    return [(prefix or "Value", value)]


class StreamDashboardWidget(QWidget):
    load_package_requested = Signal()
    save_package_requested = Signal()

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._payload: dict[str, Any] = {}
        self._current_stream_name: str | None = None
        self._current_section_name: str | None = None
        self._dashboard_presets = self._load_dashboard_presets()
        self._current_preset_name: str = self._load_current_preset_name()

        self.preset_combo = QComboBox()
        self.preset_combo.currentTextChanged.connect(self._on_preset_changed)
        self.unit_profile_combo = QComboBox()
        self.unit_profile_combo.addItems(list(UNIT_PROFILES.keys()))
        self.unit_profile_combo.currentTextChanged.connect(self._on_unit_profile_changed)

        self.new_preset_button = QPushButton("New")
        self.new_preset_button.clicked.connect(self._create_preset)

        self.save_preset_button = QPushButton("Save")
        self.save_preset_button.clicked.connect(self._save_current_preset)

        self.load_package_button = QPushButton("Load Package")
        self.load_package_button.clicked.connect(self.load_package_requested.emit)

        self.save_package_button = QPushButton("Save Package")
        self.save_package_button.clicked.connect(self.save_package_requested.emit)

        self.rename_preset_button = QPushButton("Rename")
        self.rename_preset_button.clicked.connect(self._rename_current_preset)

        self.delete_preset_button = QPushButton("Delete")
        self.delete_preset_button.clicked.connect(self._delete_current_preset)

        self.package_info_label = QLabel("No extraction package loaded")
        self.package_summary_label = QLabel("Package summary: not available")
        self.current_preset_label = QLabel()

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search stream names...")
        self.search_box.textChanged.connect(self._apply_filter)

        self.stream_tree = QTreeWidget()
        self.stream_tree.setHeaderLabels(["Streams"])
        self.stream_tree.itemSelectionChanged.connect(self._on_selection_changed)

        self.stream_count_label = QLabel("No extraction loaded")

        controls_row = QWidget()
        controls_layout = QHBoxLayout(controls_row)
        controls_layout.setContentsMargins(0, 0, 0, 0)
        controls_layout.addWidget(QLabel("Preset:"))
        controls_layout.addWidget(self.preset_combo, 1)
        controls_layout.addWidget(self.new_preset_button)
        controls_layout.addWidget(self.save_preset_button)
        controls_layout.addWidget(self.load_package_button)
        controls_layout.addWidget(self.save_package_button)
        controls_layout.addWidget(self.rename_preset_button)
        controls_layout.addWidget(self.delete_preset_button)
        controls_layout.addWidget(QLabel("Units:"))
        controls_layout.addWidget(self.unit_profile_combo, 1)

        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.addWidget(controls_row)
        left_layout.addWidget(self.package_info_label)
        left_layout.addWidget(self.package_summary_label)
        left_layout.addWidget(self.current_preset_label)
        left_layout.addWidget(self.search_box)
        left_layout.addWidget(self.stream_tree)
        left_layout.addWidget(self.stream_count_label)

        self.tab_widget = QTabWidget()
        self.tab_widget.currentChanged.connect(self._on_tab_changed)

        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.splitter.addWidget(left_panel)
        self.splitter.addWidget(self.tab_widget)
        self.splitter.setStretchFactor(0, 1)
        self.splitter.setStretchFactor(1, 3)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.splitter)

        self._refresh_preset_combo()
        self._update_current_preset_label()
        self._set_placeholder("Load an extraction folder to inspect stream data.")

    def _set_placeholder(self, message: str) -> None:
        self.tab_widget.clear()
        placeholder = QLabel(message)
        placeholder.setWordWrap(True)
        placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tab_widget.addTab(placeholder, "Dashboard")

    def set_payload(self, payload: dict[str, Any] | None) -> None:
        self._payload = payload or {}
        self._current_stream_name = None
        self._current_section_name = None

        self.stream_tree.clear()
        stream_order = list(self._payload.get("stream_order") or self._payload.get("streams", {}).keys())
        streams = self._payload.get("streams", {}) or {}

        for stream_name in stream_order:
            item = QTreeWidgetItem([stream_name])
            item.setData(0, Qt.ItemDataRole.UserRole, stream_name)
            self.stream_tree.addTopLevelItem(item)

        self.stream_tree.expandAll()
        self.stream_count_label.setText(f"{len(stream_order)} stream(s) loaded")

        if stream_order:
            first_item = self.stream_tree.topLevelItem(0)
            if first_item is not None:
                self.stream_tree.setCurrentItem(first_item)
            else:
                self._set_placeholder("No streams available in the extraction payload.")
        else:
            self._set_placeholder("No streams available in the extraction payload.")

        self._apply_filter(self.search_box.text())
        self._render_selected_stream()

    def _apply_filter(self, text: str) -> None:
        query = text.strip().lower()
        for index in range(self.stream_tree.topLevelItemCount()):
            item = self.stream_tree.topLevelItem(index)
            if item is None:
                continue
            item.setHidden(bool(query) and query not in item.text(0).lower())

    def _on_selection_changed(self) -> None:
        selected_items = self.stream_tree.selectedItems()
        if not selected_items:
            return

        stream_name = selected_items[0].data(0, Qt.ItemDataRole.UserRole)
        if not stream_name:
            return

        self._current_stream_name = str(stream_name)
        self._render_selected_stream()

    def _render_selected_stream(self) -> None:
        if not self._current_stream_name:
            return
        self._render_stream(self._current_stream_name)

    def _render_stream(self, stream_name: str) -> None:
        streams = self._payload.get("streams", {}) or {}
        stream_payload = streams.get(stream_name, {}) or {}

        self.tab_widget.clear()
        sections = []
        stream_data = stream_payload.get("stream_data", {}) or {}
        for section_name, section_value in stream_data.items():
            sections.append((section_name, section_value))

        composition = stream_payload.get("composition") or {}
        if composition:
            sections.append(("Compositions", composition))

        if not sections:
            self._set_placeholder(f"No data available for {stream_name}.")
            return

        for section_name, section_value in sections:
            section_widget = self._build_section_widget(section_name, section_value)
            self.tab_widget.addTab(section_widget, section_name)

        self._apply_current_section_selection()

    def _build_section_widget(self, section_name: str, section_value: Any) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(6, 6, 6, 6)

        section_controls = QWidget()
        section_controls_layout = QHBoxLayout(section_controls)
        section_controls_layout.setContentsMargins(0, 0, 0, 0)
        section_controls_layout.addWidget(QLabel("Display profile:"))

        unit_profile_combo = QComboBox()
        unit_profile_combo.addItems(list(UNIT_PROFILES.keys()))
        unit_profile_combo.setCurrentText(self._get_section_profile_name(section_name))
        unit_profile_combo.currentTextChanged.connect(
            lambda profile_name, section=section_name: self._on_section_profile_changed(section, profile_name)
        )
        section_controls_layout.addWidget(unit_profile_combo, 1)

        layout.addWidget(section_controls)

        table = self._build_table(section_name, section_value)
        layout.addWidget(table)
        return container

    def _build_table(self, section_name: str, section_value: Any) -> QTableWidget:
        rows = _flatten_mapping(section_value)
        table = QTableWidget(len(rows), 2)
        table.setHorizontalHeaderLabels(["Property", "Value"])
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        profile_name = self._get_section_profile_name(section_name)
        for row_index, (label, value) in enumerate(rows):
            table.setItem(row_index, 0, QTableWidgetItem(str(label)))
            table.setItem(row_index, 1, QTableWidgetItem(format_display_text(label, value, profile_name)))

        table.resizeColumnsToContents()
        return table

    def _refresh_preset_combo(self) -> None:
        current = self._current_preset_name
        self.preset_combo.blockSignals(True)
        self.preset_combo.clear()
        self.preset_combo.addItems(sorted(self._dashboard_presets.keys()))
        if current in self._dashboard_presets:
            self.preset_combo.setCurrentText(current)
        self.preset_combo.blockSignals(False)

    def _load_dashboard_presets(self) -> dict[str, dict[str, str]]:
        settings = QSettings("PROII_Export", "PROII_Export")
        raw_value = settings.value("stream_dashboard_presets", "{}")
        try:
            presets = json.loads(raw_value) if isinstance(raw_value, str) else dict(raw_value or {})
        except Exception:
            presets = {}
        if not presets:
            presets = {"Default": {}}
        return presets

    def _load_current_preset_name(self) -> str:
        settings = QSettings("PROII_Export", "PROII_Export")
        preset_name = str(settings.value("stream_dashboard_current_preset", "Default") or "Default")
        if preset_name not in self._dashboard_presets:
            return "Default"
        return preset_name

    def _save_dashboard_presets(self) -> None:
        settings = QSettings("PROII_Export", "PROII_Export")
        settings.setValue("stream_dashboard_presets", json.dumps(self._dashboard_presets))

    def _save_current_preset_name(self) -> None:
        settings = QSettings("PROII_Export", "PROII_Export")
        settings.setValue("stream_dashboard_current_preset", self._current_preset_name)

    def _update_current_preset_label(self) -> None:
        self.current_preset_label.setText(f"Active preset: {self._current_preset_name}")
        self.current_preset_label.setToolTip(f"Current dashboard preset: {self._current_preset_name}")

    def set_loaded_package_info(
        self,
        extraction_path: str | Path | None,
        preset_path: str | Path | None = None,
        manifest_path: str | Path | None = None,
    ) -> None:
        extraction_text = Path(extraction_path).name if extraction_path is not None else "unknown"
        if preset_path is not None:
            preset_text = Path(preset_path).name
            if manifest_path is not None:
                manifest_text = Path(manifest_path).name
                self.package_info_label.setText(f"Loaded package: {extraction_text} + {preset_text} via {manifest_text}")
                self.package_info_label.setToolTip(
                    f"Extraction: {extraction_path}\nPresets: {preset_path}\nManifest: {manifest_path}"
                )
            else:
                self.package_info_label.setText(f"Loaded package: {extraction_text} + {preset_text}")
                self.package_info_label.setToolTip(f"Extraction: {extraction_path}\nPresets: {preset_path}")
        else:
            if manifest_path is not None:
                manifest_text = Path(manifest_path).name
                self.package_info_label.setText(f"Loaded package: {extraction_text} via {manifest_text}")
                self.package_info_label.setToolTip(
                    f"Extraction: {extraction_path}\nNo preset file found\nManifest: {manifest_path}"
                )
            else:
                self.package_info_label.setText(f"Loaded package: {extraction_text}")
                self.package_info_label.setToolTip(f"Extraction: {extraction_path}\nNo preset file found")

    def set_loaded_package_summary(
        self,
        extraction_payload: dict[str, Any] | None,
        preset_path: str | Path | None = None,
        manifest_path: str | Path | None = None,
    ) -> None:
        summary = extraction_payload.get("summary", {}) if isinstance(extraction_payload, dict) else {}
        stream_count = int(summary.get("stream_count", 0) or 0)
        warning_count = int(summary.get("warning_count", 0) or 0)
        preset_state = "yes" if preset_path is not None else "no"

        summary_text = f"Package summary: {stream_count} stream(s), {warning_count} warning(s), presets: {preset_state}"
        if manifest_path is not None:
            summary_text += f", manifest: {Path(manifest_path).name}"

        self.package_summary_label.setText(summary_text)
        self.package_summary_label.setToolTip(summary_text)

    def serialize_dashboard_presets(self) -> dict[str, Any]:
        return {
            "schema_version": 1,
            "current_preset": self._current_preset_name,
            "presets": self._dashboard_presets,
        }

    def export_dashboard_presets_to_path(self, file_path: str | Path) -> Path:
        output_path = Path(file_path)
        output_path.write_text(json.dumps(self.serialize_dashboard_presets(), indent=2), encoding="utf-8")
        return output_path

    def load_dashboard_presets_from_data(self, data: dict[str, Any]) -> None:
        presets = data.get("presets", {}) if isinstance(data, dict) else {}
        if not isinstance(presets, dict) or not presets:
            raise ValueError("Dashboard preset file is missing presets")

        normalized_presets: dict[str, dict[str, str]] = {}
        for preset_name, preset_data in presets.items():
            if not isinstance(preset_name, str):
                continue
            normalized_presets[preset_name] = {
                str(section_name): str(profile_name)
                for section_name, profile_name in (preset_data or {}).items()
            }

        if "Default" not in normalized_presets:
            normalized_presets["Default"] = {}

        current_preset = str(data.get("current_preset", "Default")) if isinstance(data, dict) else "Default"
        if current_preset not in normalized_presets:
            current_preset = "Default"

        self._dashboard_presets = normalized_presets
        self._current_preset_name = current_preset
        self._save_dashboard_presets()
        self._save_current_preset_name()
        self._refresh_preset_combo()
        self._update_current_preset_label()
        if self._current_stream_name:
            self._render_selected_stream()

    def import_dashboard_presets_from_path(self, file_path: str | Path) -> Path:
        input_path = Path(file_path)
        data = json.loads(input_path.read_text(encoding="utf-8"))
        self.load_dashboard_presets_from_data(data)
        return input_path

    def _get_section_profile_name(self, section_name: str) -> str:
        preset = self._dashboard_presets.get(self._current_preset_name, {})
        return preset.get(section_name, "Raw")

    def _set_section_profile_name(self, section_name: str, profile_name: str) -> None:
        preset = self._dashboard_presets.setdefault(self._current_preset_name, {})
        preset[section_name] = profile_name
        self._save_dashboard_presets()

    def _copy_current_preset(self, new_name: str) -> None:
        self._dashboard_presets[new_name] = dict(self._dashboard_presets.get(self._current_preset_name, {}))
        self._current_preset_name = new_name
        self._save_dashboard_presets()
        self._save_current_preset_name()
        self._refresh_preset_combo()
        self._update_current_preset_label()

    def _create_preset(self) -> None:
        preset_name, ok = QInputDialog.getText(self, "New Preset", "Enter a preset name:")
        if not ok:
            return
        preset_name = preset_name.strip()
        if not preset_name:
            QMessageBox.warning(self, "Invalid Preset", "Preset name cannot be empty.")
            return
        if preset_name in self._dashboard_presets:
            QMessageBox.warning(self, "Duplicate Preset", "A preset with that name already exists.")
            return
        self._copy_current_preset(preset_name)

    def _save_current_preset(self) -> None:
        if self._current_preset_name not in self._dashboard_presets:
            self._dashboard_presets[self._current_preset_name] = {}
        self._save_dashboard_presets()
        self._save_current_preset_name()
        self._update_current_preset_label()
        QMessageBox.information(self, "Preset Saved", f"Preset '{self._current_preset_name}' saved.")

    def _rename_current_preset(self) -> None:
        if self._current_preset_name == "Default":
            QMessageBox.information(self, "Rename Not Allowed", "The Default preset cannot be renamed.")
            return
        new_name, ok = QInputDialog.getText(self, "Rename Preset", "Enter a new preset name:", text=self._current_preset_name)
        if not ok:
            return
        new_name = new_name.strip()
        if not new_name:
            QMessageBox.warning(self, "Invalid Preset", "Preset name cannot be empty.")
            return
        if new_name in self._dashboard_presets and new_name != self._current_preset_name:
            QMessageBox.warning(self, "Duplicate Preset", "A preset with that name already exists.")
            return
        self._dashboard_presets[new_name] = self._dashboard_presets.pop(self._current_preset_name, {})
        self._current_preset_name = new_name
        self._save_dashboard_presets()
        self._save_current_preset_name()
        self._refresh_preset_combo()
        self._update_current_preset_label()

    def _delete_current_preset(self) -> None:
        if self._current_preset_name == "Default":
            QMessageBox.information(self, "Delete Not Allowed", "The Default preset cannot be deleted.")
            return
        response = QMessageBox.question(
            self,
            "Delete Preset",
            f"Delete preset '{self._current_preset_name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if response != QMessageBox.StandardButton.Yes:
            return
        self._dashboard_presets.pop(self._current_preset_name, None)
        self._current_preset_name = "Default"
        self._save_dashboard_presets()
        self._save_current_preset_name()
        self._refresh_preset_combo()
        self._update_current_preset_label()

    def _on_preset_changed(self, preset_name: str) -> None:
        if not preset_name:
            return
        self._current_preset_name = preset_name
        self._save_current_preset_name()
        self._update_current_preset_label()
        if self._current_stream_name:
            self._render_selected_stream()

    def _on_unit_profile_changed(self, profile_name: str) -> None:
        if not self._current_section_name:
            return
        self._set_section_profile_name(self._current_section_name, profile_name)
        self._render_selected_stream()

    def _on_section_profile_changed(self, section_name: str, profile_name: str) -> None:
        self._current_section_name = section_name
        self._set_section_profile_name(section_name, profile_name)
        self.unit_profile_combo.blockSignals(True)
        self.unit_profile_combo.setCurrentText(profile_name)
        self.unit_profile_combo.blockSignals(False)
        self._render_selected_stream()

    def _apply_current_section_selection(self) -> None:
        current_index = self.tab_widget.currentIndex()
        if current_index < 0:
            return
        current_widget = self.tab_widget.widget(current_index)
        if current_widget is None:
            return
        current_tab_name = self.tab_widget.tabText(current_index)
        self._current_section_name = current_tab_name
        self.unit_profile_combo.blockSignals(True)
        self.unit_profile_combo.setCurrentText(self._get_section_profile_name(current_tab_name))
        self.unit_profile_combo.blockSignals(False)

    def _on_tab_changed(self, index: int) -> None:
        if index < 0:
            self._current_section_name = None
            return
        current_tab_name = self.tab_widget.tabText(index)
        self._current_section_name = current_tab_name
        self.unit_profile_combo.blockSignals(True)
        self.unit_profile_combo.setCurrentText(self._get_section_profile_name(current_tab_name))
        self.unit_profile_combo.blockSignals(False)


def build_stream_dashboard_widget(parent: QWidget | None = None) -> StreamDashboardWidget:
    return StreamDashboardWidget(parent=parent)