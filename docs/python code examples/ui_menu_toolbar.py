import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QStyle


def create_menu_bar(window) -> None:
    menu_bar = window.menuBar()

    view_menu = menu_bar.addMenu("View")
    viewer_action = QAction(window)
    viewer_action.setText("Open Stream Viewer")
    viewer_action.setStatusTip("Open the stream viewer in a separate window")
    viewer_action.triggered.connect(window.show_stream_viewer)
    view_menu.addAction(viewer_action)

    file_menu = menu_bar.addMenu("File")

    proii_icon_path = os.path.join(window.icons_path, "PRO_II.png")
    open_action = QAction(window)
    if os.path.exists(proii_icon_path):
        open_action.setIcon(QIcon(proii_icon_path))
    open_action.setText("Open Pro/II File")
    open_action.triggered.connect(window.open_proii_file)
    file_menu.addAction(open_action)

    extraction_icon_path = os.path.join(window.icons_path, "folder.png")
    import_extraction_action = QAction(window)
    if os.path.exists(extraction_icon_path):
        import_extraction_action.setIcon(QIcon(extraction_icon_path))
    import_extraction_action.setText("Import Extraction Folder...")
    import_extraction_action.setStatusTip("Load a previously exported JSON extraction folder")
    import_extraction_action.triggered.connect(window.import_extraction_folder)
    file_menu.addAction(import_extraction_action)

    save_package_action = QAction(window)
    if os.path.exists(extraction_icon_path):
        save_package_action.setIcon(QIcon(extraction_icon_path))
    save_package_action.setText("Save Package Folder...")
    save_package_action.setStatusTip("Save extraction and dashboard preset JSON into a folder")
    save_package_action.triggered.connect(window.save_extraction_package)
    file_menu.addAction(save_package_action)

    excel_icon_path = os.path.join(window.icons_path, "EXCEL.jpg")
    export_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_action.setIcon(QIcon(excel_icon_path))
    export_action.setText("Export to Excel")
    export_action.triggered.connect(window.export_to_excel)
    file_menu.addAction(export_action)

    export_xlsx_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_xlsx_action.setIcon(QIcon(excel_icon_path))
    export_xlsx_action.setText("Export Data Only (.xlsx)")
    export_xlsx_action.setStatusTip("Export sheets only, no macros/ribbon")
    export_xlsx_action.triggered.connect(window.export_to_xlsx_only)
    file_menu.addAction(export_xlsx_action)

    export_full_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_full_action.setIcon(QIcon(excel_icon_path))
    export_full_action.setText("Export Full Monty (.xlsm + Ribbon + VBA)")
    export_full_action.setStatusTip("Export sheets plus ribbon injection and VBA module import")
    export_full_action.triggered.connect(window.export_to_xlsm_full)
    file_menu.addAction(export_full_action)

    file_menu.addSeparator()

    batch_export_auto_action = QAction(window)
    if os.path.exists(excel_icon_path):
        batch_export_auto_action.setIcon(QIcon(excel_icon_path))
    batch_export_auto_action.setText("Batch Export (Auto)")
    batch_export_auto_action.setStatusTip("Batch export using each row's file extension")
    batch_export_auto_action.triggered.connect(window.export_batch_to_excel)
    file_menu.addAction(batch_export_auto_action)

    batch_export_xlsx_action = QAction(window)
    if os.path.exists(excel_icon_path):
        batch_export_xlsx_action.setIcon(QIcon(excel_icon_path))
    batch_export_xlsx_action.setText("Batch Export Data Only (.xlsx)")
    batch_export_xlsx_action.setStatusTip("Force all batch outputs to .xlsx")
    batch_export_xlsx_action.triggered.connect(window.export_batch_to_xlsx_only)
    file_menu.addAction(batch_export_xlsx_action)

    batch_export_full_action = QAction(window)
    if os.path.exists(excel_icon_path):
        batch_export_full_action.setIcon(QIcon(excel_icon_path))
    batch_export_full_action.setText("Batch Export Full Monty (.xlsm + Ribbon + VBA)")
    batch_export_full_action.setStatusTip("Force all batch outputs to .xlsm with ribbon and VBA")
    batch_export_full_action.triggered.connect(window.export_batch_to_xlsm_full)
    file_menu.addAction(batch_export_full_action)

    file_menu.addSeparator()

    terminal_icon_path = os.path.join(window.icons_path, "Terminal.png")
    clear_action = QAction(window)
    if os.path.exists(terminal_icon_path):
        clear_action.setIcon(QIcon(terminal_icon_path))
    clear_action.setText("Clear Terminal")
    clear_action.triggered.connect(window.clear_terminal)
    file_menu.addAction(clear_action)

    file_menu.addSeparator()

    exit_action = QAction(window)
    exit_action.setIcon(window.style().standardIcon(QStyle.SP_TitleBarCloseButton))
    exit_action.setText("Exit")
    exit_action.setStatusTip("Exit the application")
    exit_action.triggered.connect(window.close)
    file_menu.addAction(exit_action)

    file_menu.addSeparator()
    vba_icon_path = os.path.join(window.icons_path, "VBA.png")
    import_vba_action = QAction(window)
    if os.path.exists(vba_icon_path):
        import_vba_action.setIcon(QIcon(vba_icon_path))
    import_vba_action.setText("Import VBA Modules...")
    import_vba_action.triggered.connect(window.import_vba_modules)
    file_menu.addAction(import_vba_action)

    reimport_app_vba_action = QAction(window)
    if os.path.exists(vba_icon_path):
        reimport_app_vba_action.setIcon(QIcon(vba_icon_path))
    reimport_app_vba_action.setText("Re-import App VBA into Workbook...")
    reimport_app_vba_action.setStatusTip("Re-import built-in app VBA modules using the Full Monty pipeline")
    reimport_app_vba_action.triggered.connect(window.reimport_app_vba_modules)
    file_menu.addAction(reimport_app_vba_action)

    help_menu = menu_bar.addMenu("Help")
    about_action = QAction(window)
    about_action.setIcon(window.style().standardIcon(QStyle.SP_MessageBoxQuestion))
    about_action.setText("About")
    about_action.setStatusTip("Show application information")
    about_action.triggered.connect(window.show_about)
    help_menu.addAction(about_action)

    settings_menu = menu_bar.addMenu("Settings")

    window.streammap_preserve_action = QAction("Preserve StreamMap numbering", window)
    window.streammap_preserve_action.setCheckable(True)
    window.streammap_preserve_action.setChecked(window.streammap_preserve_numbering)
    window.streammap_preserve_action.setStatusTip("Keep numbering and custom fields when rebuilding StreamMap")
    window.streammap_preserve_action.triggered.connect(window.toggle_streammap_preserve_numbering)
    settings_menu.addAction(window.streammap_preserve_action)

    window.streammap_backup_action = QAction("Create StreamMap backup on overwrite", window)
    window.streammap_backup_action.setCheckable(True)
    window.streammap_backup_action.setChecked(window.streammap_backup_on_overwrite)
    window.streammap_backup_action.setStatusTip("Create timestamped backup sheet before replacing StreamMap")
    window.streammap_backup_action.triggered.connect(window.toggle_streammap_backup_on_overwrite)
    settings_menu.addAction(window.streammap_backup_action)

    window.hmbl_replace_action = QAction("Replace existing HMBL sheet on export", window)
    window.hmbl_replace_action.setCheckable(True)
    window.hmbl_replace_action.setChecked(window.replace_existing_hmbl)
    window.hmbl_replace_action.setStatusTip(
        "When OFF (default), existing [Prefix]-HMBL sheet is preserved in existing workbooks"
    )
    window.hmbl_replace_action.triggered.connect(window.toggle_replace_existing_hmbl)
    settings_menu.addAction(window.hmbl_replace_action)

    window.hide_imported_sheets_action = QAction("Hide imported sheets except HMBL/StreamMap", window)
    window.hide_imported_sheets_action.setCheckable(True)
    window.hide_imported_sheets_action.setChecked(window.hide_imported_sheets_except_hmbl_streammap)
    window.hide_imported_sheets_action.setStatusTip(
        "Hide imported [Prefix]-* data sheets while keeping [Prefix]-HMBL and [Prefix]-StreamMap* visible"
    )
    window.hide_imported_sheets_action.triggered.connect(
        window.toggle_hide_imported_sheets_except_hmbl_streammap
    )
    settings_menu.addAction(window.hide_imported_sheets_action)

    settings_menu.addSeparator()

    export_dashboard_presets_action = QAction("Export Dashboard Presets...", window)
    export_dashboard_presets_action.setStatusTip("Export dashboard unit presets to a JSON file")
    export_dashboard_presets_action.triggered.connect(window.export_dashboard_presets)
    settings_menu.addAction(export_dashboard_presets_action)

    import_dashboard_presets_action = QAction("Import Dashboard Presets...", window)
    import_dashboard_presets_action.setStatusTip("Import dashboard unit presets from a JSON file")
    import_dashboard_presets_action.triggered.connect(window.import_dashboard_presets)
    settings_menu.addAction(import_dashboard_presets_action)


def create_toolbar(window) -> None:
    toolbar = window.addToolBar("Main Toolbar")
    toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

    viewer_action = QAction(window)
    viewer_action.setIcon(window.style().standardIcon(QStyle.SP_FileDialogDetailedView))
    viewer_action.setText("Viewer")
    viewer_action.setStatusTip("Open the stream viewer window")
    viewer_action.triggered.connect(window.show_stream_viewer)
    toolbar.addAction(viewer_action)

    toolbar.addSeparator()

    proii_icon_path = os.path.join(window.icons_path, "PRO_II.png")
    open_action = QAction(window)
    if os.path.exists(proii_icon_path):
        open_action.setIcon(QIcon(proii_icon_path))
    open_action.setText("Open Pro/II File")
    open_action.setStatusTip("Open a Pro/II simulation file")
    open_action.triggered.connect(window.open_proii_file)
    toolbar.addAction(open_action)

    extraction_icon_path = os.path.join(window.icons_path, "folder.png")
    import_extraction_action = QAction(window)
    if os.path.exists(extraction_icon_path):
        import_extraction_action.setIcon(QIcon(extraction_icon_path))
    import_extraction_action.setText("Import Extraction")
    import_extraction_action.setStatusTip("Load a saved JSON extraction folder")
    import_extraction_action.triggered.connect(window.import_extraction_folder)
    toolbar.addAction(import_extraction_action)

    save_package_action = QAction(window)
    if os.path.exists(extraction_icon_path):
        save_package_action.setIcon(QIcon(extraction_icon_path))
    save_package_action.setText("Save Package")
    save_package_action.setStatusTip("Save extraction and preset JSON into a folder")
    save_package_action.triggered.connect(window.save_extraction_package)
    toolbar.addAction(save_package_action)

    excel_icon_path = os.path.join(window.icons_path, "EXCEL.jpg")
    export_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_action.setIcon(QIcon(excel_icon_path))
    export_action.setText("Export to Excel")
    export_action.setStatusTip("Export data to Excel workbook")
    export_action.triggered.connect(window.export_to_excel)
    toolbar.addAction(export_action)

    export_xlsx_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_xlsx_action.setIcon(QIcon(excel_icon_path))
    export_xlsx_action.setText("Data Only")
    export_xlsx_action.setStatusTip("Export .xlsx only (no ribbon/VBA)")
    export_xlsx_action.triggered.connect(window.export_to_xlsx_only)
    toolbar.addAction(export_xlsx_action)

    export_full_action = QAction(window)
    if os.path.exists(excel_icon_path):
        export_full_action.setIcon(QIcon(excel_icon_path))
    export_full_action.setText("Full Monty")
    export_full_action.setStatusTip("Export .xlsm with ribbon + VBA modules")
    export_full_action.triggered.connect(window.export_to_xlsm_full)
    toolbar.addAction(export_full_action)

    toolbar.addSeparator()

    terminal_icon_path = os.path.join(window.icons_path, "Terminal.png")
    clear_action = QAction(window)
    if os.path.exists(terminal_icon_path):
        clear_action.setIcon(QIcon(terminal_icon_path))
    clear_action.setText("Clear Terminal")
    clear_action.setStatusTip("Clear the terminal window")
    clear_action.triggered.connect(window.clear_terminal)
    toolbar.addAction(clear_action)

    toolbar.addSeparator()

    vba_icon_path = os.path.join(window.icons_path, "VBA.png")
    import_vba_action = QAction(window)
    if os.path.exists(vba_icon_path):
        import_vba_action.setIcon(QIcon(vba_icon_path))
    import_vba_action.setText("Import VBA Modules")
    import_vba_action.setStatusTip("Import VBA modules from .bas files")
    import_vba_action.triggered.connect(window.import_vba_modules)
    toolbar.addAction(import_vba_action)

    reimport_app_vba_action = QAction(window)
    if os.path.exists(vba_icon_path):
        reimport_app_vba_action.setIcon(QIcon(vba_icon_path))
    reimport_app_vba_action.setText("Re-import App VBA")
    reimport_app_vba_action.setStatusTip("Re-import built-in app VBA modules into a workbook")
    reimport_app_vba_action.triggered.connect(window.reimport_app_vba_modules)
    toolbar.addAction(reimport_app_vba_action)

    toolbar.addSeparator()

    about_action = QAction(window)
    about_action.setIcon(window.style().standardIcon(QStyle.SP_MessageBoxQuestion))
    about_action.setText("Help")
    about_action.setStatusTip("Show application information")
    about_action.triggered.connect(window.show_about)
    toolbar.addAction(about_action)
