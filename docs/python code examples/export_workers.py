import os

import pythoncom
import win32com.client
from openpyxl import Workbook, load_workbook
from PySide6.QtCore import QObject, Signal

from P2com import cleanup_P2DB, instantiate_P2DB
from calc import Calculator
from cleanup_utils import cleanup_excel_com
from column import Column
from componentsDB import Components
from compressors import Compressors
from excel_vba_services import (
    auto_import_vba_modules,
    configure_excel_automation_app,
    create_hmbl_sheet,
    create_stream_map_sheet,
)
from flash import Flash
from pumps import Pumps
from ribbon_injector import inject_ribbon
from simple_heat_exchangers import SimpleHex
from streams import Streams
from stream_json_io import write_stream_export_json


class ExportWorker(QObject):
    log = Signal(str)
    progress = Signal(int, str)
    finished = Signal(str)
    error = Signal(str)

    def __init__(
        self,
        proii_file: str,
        excel_path: str,
        prefix: str,
        preserve_streammap_numbering: bool = True,
        backup_streammap_on_overwrite: bool = True,
        replace_existing_hmbl: bool = False,
        hide_imported_sheets_except_hmbl_streammap: bool = False,
    ):
        super().__init__()
        self.proii_file = proii_file
        self.excel_path = excel_path
        self.prefix = prefix
        self.preserve_streammap_numbering = preserve_streammap_numbering
        self.backup_streammap_on_overwrite = backup_streammap_on_overwrite
        self.replace_existing_hmbl = replace_existing_hmbl
        self.hide_imported_sheets_except_hmbl_streammap = hide_imported_sheets_except_hmbl_streammap

    def _apply_sheet_visibility_policy(self, wb):
        if not self.hide_imported_sheets_except_hmbl_streammap:
            return

        keep_hmbl = f"{self.prefix}-HMBL"
        keep_streammap_prefix = f"{self.prefix}-StreamMap"
        hide_suffixes = ["-Strm", "-Calc", "-Pumps", "-Hx", "-Comp", "-Col", "-Flash", "-Components"]

        hidden_count = 0
        for ws in wb.worksheets:
            name = ws.title
            if name == keep_hmbl or name.startswith(keep_streammap_prefix):
                ws.sheet_state = "visible"
                continue

            if any(name == f"{self.prefix}{suffix}" for suffix in hide_suffixes):
                ws.sheet_state = "hidden"
                hidden_count += 1

        self.log.emit(
            f"Sheet visibility policy [{self.prefix}]: hid {hidden_count} imported sheet(s), kept HMBL/StreamMap visible"
        )

    def run(self):
        P2DB = None
        P2SRV = None
        pythoncom.CoInitialize()
        try:
            self.progress.emit(2, "Preparing export")
            self.log.emit(
                "StreamMap policy: "
                f"preserve_numbering={'ON' if self.preserve_streammap_numbering else 'OFF'}, "
                f"backup_on_overwrite={'ON' if self.backup_streammap_on_overwrite else 'OFF'}"
            )
            self.log.emit(
                "HMBL policy: "
                f"replace_existing_hmbl={'ON' if self.replace_existing_hmbl else 'OFF (preserve existing)'}"
            )
            self.log.emit(
                "Sheet visibility policy: "
                f"hide_imported_except_hmbl_streammap={'ON' if self.hide_imported_sheets_except_hmbl_streammap else 'OFF'}"
            )
            is_macro_enabled = self.excel_path.endswith(".xlsm")
            suffixes = ["-Strm", "-Calc", "-Pumps", "-Hx", "-Comp", "-Col", "-Flash", "-Components", "-HMBL"]

            if is_macro_enabled and not os.path.exists(self.excel_path):
                excel_path_norm = os.path.normpath(self.excel_path)
                self.log.emit(f"Creating new macro-enabled workbook: {excel_path_norm}")
                self.progress.emit(4, "Creating macro-enabled workbook")

                excel_com_app = win32com.client.Dispatch("Excel.Application")
                configure_excel_automation_app(excel_com_app, log_callback=self.log.emit)

                try:
                    workbook_com = excel_com_app.Workbooks.Add()
                    workbook_com.SaveAs(excel_path_norm, FileFormat=52)
                    workbook_com.Close()
                    self.log.emit("New macro-enabled workbook created successfully.")
                finally:
                    excel_com_app.Quit()

            if os.path.exists(self.excel_path):
                self.log.emit(f"Opening existing workbook: {self.excel_path}")
                wb = load_workbook(filename=self.excel_path, keep_vba=is_macro_enabled)
            else:
                self.log.emit(f"Creating new standard workbook: {self.excel_path}")
                wb = Workbook()
                if "Sheet" in wb.sheetnames and len(wb.sheetnames) == 1 and wb.active.title == "Sheet":
                    self.log.emit("Removing default 'Sheet' from new workbook.")
                    wb.remove(wb["Sheet"])

            self.progress.emit(8, "Workbook ready")

            for suffix in suffixes:
                sheet_name_to_replace = f"{self.prefix}{suffix}"
                if suffix == "-HMBL" and sheet_name_to_replace in wb.sheetnames and not self.replace_existing_hmbl:
                    self.log.emit(f"Keeping existing sheet: {sheet_name_to_replace} (HMBL replace setting OFF)")
                    continue
                if sheet_name_to_replace in wb.sheetnames:
                    self.log.emit(f"Removing existing sheet: {sheet_name_to_replace} to replace it.")
                    wb.remove(wb[sheet_name_to_replace])

            self.log.emit(f"Initializing P2DB connection for {self.proii_file}")
            P2DB, P2SRV = instantiate_P2DB(self.proii_file)
            self.progress.emit(12, "Connected to PRO/II")

            self.log.emit("Importing PRO/II data objects...")
            streams_obj = Streams(P2DB, log_callback=self.log.emit)
            streams_count = int(getattr(streams_obj, "number_of_streams", len(getattr(streams_obj, "streams", {}))))
            self.progress.emit(22, f"Imported Streams ({streams_count})")

            calc_obj = Calculator(P2DB, log_callback=self.log.emit)
            calc_count = int(getattr(calc_obj, "number_of_calculators", len(getattr(calc_obj, "calculator_dict", {}))))
            self.progress.emit(30, f"Imported Calculators ({calc_count})")

            pumps_obj = Pumps(P2DB, log_callback=self.log.emit)
            pumps_count = int(getattr(pumps_obj, "number_of_pumps", len(getattr(pumps_obj, "pump_data", {}))))
            self.progress.emit(38, f"Imported Pumps ({pumps_count})")

            simple_hex_obj = SimpleHex(P2DB, log_callback=self.log.emit)
            hex_count = int(getattr(simple_hex_obj, "number_of_hex", len(getattr(simple_hex_obj, "df_SimpleHex", []))))
            self.progress.emit(46, f"Imported Heat Exchangers ({hex_count})")

            compressors_obj = Compressors(P2DB, log_callback=self.log.emit)
            comp_count = int(getattr(compressors_obj, "number_of_compressors", len(getattr(compressors_obj, "compressor_data", {}))))
            self.progress.emit(54, f"Imported Compressors ({comp_count})")

            column_obj = Column(P2DB, log_callback=self.log.emit)
            col_count = int(getattr(column_obj, "number_of_columns", len(getattr(column_obj, "column_dict", {}))))
            self.progress.emit(62, f"Imported Columns ({col_count})")

            flash_obj = Flash(P2DB, log_callback=self.log.emit)
            flash_count = int(getattr(flash_obj, "number_of_flashes", len(getattr(flash_obj, "flash_dict", {}))))
            self.progress.emit(68, f"Imported Flash Units ({flash_count})")

            components_obj = Components(P2DB, log_callback=self.log.emit)
            components_count = int(len(getattr(components_obj, "df_components", [])))
            self.progress.emit(74, f"Imported Components ({components_count})")

            self.log.emit("Exporting Streams data...")
            streams_obj.export_streams_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Strm")
            self.progress.emit(78, f"Wrote Streams ({streams_count})")
            self.log.emit("Exporting StreamMap data...")
            create_stream_map_sheet(
                workbook=wb,
                prefix=self.prefix,
                log_callback=self.log.emit,
                preserve_numbering=self.preserve_streammap_numbering,
                create_backup=self.backup_streammap_on_overwrite,
            )
            self.progress.emit(79, "Wrote StreamMap")
            self.log.emit("Exporting Flash data...")
            flash_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Flash")
            self.progress.emit(81, f"Wrote Flash Units ({flash_count})")
            self.log.emit("Exporting Calculator data...")
            calc_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Calc")
            self.progress.emit(84, f"Wrote Calculators ({calc_count})")
            self.log.emit("Exporting Pumps data...")
            pumps_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Pumps")
            self.progress.emit(86, f"Wrote Pumps ({pumps_count})")
            self.log.emit("Exporting Compressors data...")
            compressors_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Comp")
            self.progress.emit(88, f"Wrote Compressors ({comp_count})")
            self.log.emit("Exporting Heat Exchangers data...")
            simple_hex_obj.export_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Hx")
            self.progress.emit(90, f"Wrote Heat Exchangers ({hex_count})")
            self.log.emit("Exporting Column data...")
            column_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Col")
            self.progress.emit(92, f"Wrote Columns ({col_count})")
            self.log.emit("Exporting Components data...")
            components_obj.write_to_excel(workbook=wb, sheet_name=f"{self.prefix}-Components")
            self.progress.emit(94, f"Wrote Components ({components_count})")

            self.log.emit("Exporting HMBL template...")
            create_hmbl_sheet(
                workbook=wb,
                prefix=self.prefix,
                log_callback=self.log.emit,
                replace_existing=self.replace_existing_hmbl,
            )
            self.progress.emit(95, "Wrote HMBL template")

            self._apply_sheet_visibility_policy(wb)

            self.log.emit(f"Saving workbook with openpyxl to {self.excel_path}")
            wb.save(filename=self.excel_path)
            self.progress.emit(96, "Workbook saved")

            self.log.emit("Exporting stream JSON artifact...")
            json_path = write_stream_export_json(
                streams_obj=streams_obj,
                proii_file=self.proii_file,
                excel_path=self.excel_path,
                prefix=self.prefix,
            )
            self.log.emit(f"Stream JSON saved to {json_path}")
            self.progress.emit(97, "Stream JSON saved")

            if is_macro_enabled:
                assets_path = os.path.join(os.path.dirname(__file__), "assets")
                ribbon_xml_path = os.path.join(assets_path, "ribbon_customUI.xml")

                if os.path.exists(ribbon_xml_path):
                    self.log.emit("Injecting custom ribbon into workbook...")
                    self.progress.emit(97, "Injecting ribbon")
                    if inject_ribbon(self.excel_path, ribbon_xml_path, log_callback=self.log.emit):
                        self.log.emit("✓ Ribbon injection successful")
                    else:
                        self.log.emit("⚠ Ribbon injection failed, continuing...")
                else:
                    self.log.emit(f"⚠ Ribbon XML not found at {ribbon_xml_path}, skipping ribbon injection")

                self.log.emit("Attempting to import VBA modules...")
                self.progress.emit(99, "Importing VBA modules")
                auto_import_vba_modules(self.excel_path, log_callback=self.log.emit)
                self.log.emit("Macro-enabled workbook processed and saved successfully.")
            else:
                self.log.emit("Standard workbook saved successfully.")

            self.log.emit("Export completed successfully!")
            self.progress.emit(100, "Export completed")
            self.finished.emit(self.excel_path)

        except Exception as exc:
            self.error.emit(f"An error occurred during Excel export: {exc}")
        finally:
            if P2DB is not None and P2SRV is not None:
                try:
                    cleanup_P2DB(P2DB, P2SRV)
                    self.log.emit("PRO/II connection closed.")
                except Exception as e_p2:
                    self.log.emit(f"Error closing PRO/II connection: {e_p2}")
            try:
                pythoncom.CoUninitialize()
            except Exception:
                pass


class BatchExportWorker(QObject):
    log = Signal(str)
    progress = Signal(int, str)
    finished = Signal(int)
    error = Signal(str)

    def __init__(
        self,
        batch_entries,
        preserve_streammap_numbering: bool = True,
        backup_streammap_on_overwrite: bool = True,
        replace_existing_hmbl: bool = False,
        hide_imported_sheets_except_hmbl_streammap: bool = False,
        dry_run: bool = False,
    ):
        super().__init__()
        self.batch_entries = batch_entries
        self.preserve_streammap_numbering = preserve_streammap_numbering
        self.backup_streammap_on_overwrite = backup_streammap_on_overwrite
        self.replace_existing_hmbl = replace_existing_hmbl
        self.hide_imported_sheets_except_hmbl_streammap = hide_imported_sheets_except_hmbl_streammap
        self.dry_run = dry_run

    def _apply_sheet_visibility_policy(self, wb, case_name: str):
        if not self.hide_imported_sheets_except_hmbl_streammap:
            return

        keep_hmbl = f"{case_name}-HMBL"
        keep_streammap_prefix = f"{case_name}-StreamMap"
        hide_suffixes = ["-Strm", "-Calc", "-Pumps", "-Hx", "-Comp", "-Col", "-Flash", "-Components"]

        hidden_count = 0
        for ws in wb.worksheets:
            name = ws.title
            if name == keep_hmbl or name.startswith(keep_streammap_prefix):
                ws.sheet_state = "visible"
                continue

            if any(name == f"{case_name}{suffix}" for suffix in hide_suffixes):
                ws.sheet_state = "hidden"
                hidden_count += 1

        self.log.emit(
            f"Sheet visibility policy [{case_name}]: hid {hidden_count} imported sheet(s), kept HMBL/StreamMap visible"
        )

    def _run_dry_run_case(self, case_name: str, workbook_path: str) -> None:
        self.log.emit(f"Dry-run: creating placeholder export sheets for {case_name}")
        if os.path.exists(workbook_path):
            wb = load_workbook(filename=workbook_path, keep_vba=workbook_path.endswith(".xlsm"))
        else:
            wb = Workbook()
            if "Sheet" in wb.sheetnames and len(wb.sheetnames) == 1 and wb.active.title == "Sheet":
                wb.remove(wb["Sheet"])

        suffixes = ["-Strm", "-StreamMap", "-Calc", "-Pumps", "-Hx", "-Comp", "-Col", "-Flash", "-Components", "-HMBL"]
        for suffix in suffixes:
            name = f"{case_name}{suffix}"
            if name in wb.sheetnames:
                wb.remove(wb[name])
            ws = wb.create_sheet(name)
            ws["A1"] = "DRY_RUN_PLACEHOLDER"
            ws["A2"] = case_name
            ws["A3"] = suffix

        self._apply_sheet_visibility_policy(wb, case_name)
        wb.save(workbook_path)
        wb.close()

    def run(self):
        pythoncom.CoInitialize()
        completed = 0
        total_cases = max(len(self.batch_entries), 1)
        try:
            self.log.emit(
                "Batch StreamMap policy: "
                f"preserve_numbering={'ON' if self.preserve_streammap_numbering else 'OFF'}, "
                f"backup_on_overwrite={'ON' if self.backup_streammap_on_overwrite else 'OFF'}"
            )
            self.log.emit(
                "Batch HMBL policy: "
                f"replace_existing_hmbl={'ON' if self.replace_existing_hmbl else 'OFF (preserve existing)'}"
            )
            self.log.emit(
                "Batch sheet visibility policy: "
                f"hide_imported_except_hmbl_streammap={'ON' if self.hide_imported_sheets_except_hmbl_streammap else 'OFF'}"
            )
            if self.dry_run:
                self.log.emit("Batch mode running in dry-run (no COM/PRO-II access).")

            for idx, entry in enumerate(self.batch_entries, start=1):
                case_name = entry["case_name"]
                workbook_path = os.path.normpath(entry["workbook_path"])
                simulation_path = os.path.normpath(entry["simulation_path"])

                base_pct = int(((idx - 1) / total_cases) * 100)
                self.progress.emit(base_pct, f"Batch case {idx}/{total_cases}: {case_name}")

                self.log.emit(f"\nProcessing case: {case_name}")
                self.log.emit(f"Workbook Path: {workbook_path}")
                self.log.emit(f"Simulation Path: {simulation_path}")

                excel_app = None
                P2DB = None
                P2SRV = None

                try:
                    if self.dry_run:
                        self._run_dry_run_case(case_name, workbook_path)
                        completed += 1
                        self.log.emit(f"Dry-run case completed: {case_name}")
                        case_pct = int((idx / total_cases) * 100)
                        self.progress.emit(case_pct, f"Batch completed {idx}/{total_cases}: {case_name}")
                        continue

                    if os.path.exists(workbook_path):
                        try:
                            with open(workbook_path, "r+b"):
                                pass
                        except IOError:
                            excel_app = win32com.client.Dispatch("Excel.Application")
                            configure_excel_automation_app(excel_app, log_callback=self.log.emit)

                            for wb in excel_app.Workbooks:
                                if os.path.abspath(wb.FullName).lower() == os.path.abspath(workbook_path).lower():
                                    wb.Close(SaveChanges=True)
                                    break
                            cleanup_excel_com(excel_app)
                            excel_app = None

                    P2DB, P2SRV = instantiate_P2DB(simulation_path)

                    streams_obj = Streams(P2DB, log_callback=self.log.emit)
                    calc_obj = Calculator(P2DB, log_callback=self.log.emit)
                    pumps_obj = Pumps(P2DB, log_callback=self.log.emit)
                    simple_hex_obj = SimpleHex(P2DB, log_callback=self.log.emit)
                    compressors_obj = Compressors(P2DB, log_callback=self.log.emit)
                    column_obj = Column(P2DB, log_callback=self.log.emit)
                    flash_obj = Flash(P2DB, log_callback=self.log.emit)
                    components_obj = Components(P2DB, log_callback=self.log.emit)

                    is_macro_enabled = workbook_path.endswith(".xlsm")

                    if is_macro_enabled and not os.path.exists(workbook_path):
                        excel_app = win32com.client.Dispatch("Excel.Application")
                        configure_excel_automation_app(excel_app, log_callback=self.log.emit)
                        wb_com = excel_app.Workbooks.Add()
                        wb_com.SaveAs(os.path.abspath(workbook_path), FileFormat=52)
                        wb_com.Close()
                        cleanup_excel_com(excel_app)
                        excel_app = None

                    if not os.path.exists(workbook_path):
                        wb_new = Workbook()
                        wb_new.save(workbook_path)
                        wb_new.close()

                    self.log.emit(f"Loading workbook: {workbook_path}")
                    try:
                        wb = load_workbook(filename=workbook_path, keep_vba=is_macro_enabled)
                    except Exception as load_exc:
                        self.log.emit(
                            f"Workbook load failed ({load_exc}); recreating workbook: {workbook_path}"
                        )
                        wb = Workbook()
                        if "Sheet" in wb.sheetnames and len(wb.sheetnames) == 1 and wb.active.title == "Sheet":
                            wb.remove(wb["Sheet"])
                            wb.create_sheet("Sheet")
                        wb.save(workbook_path)
                        wb.close()
                        wb = load_workbook(filename=workbook_path, keep_vba=is_macro_enabled)

                    suffixes = [
                        ("-Strm", streams_obj.export_streams_to_excel),
                        (
                            "-StreamMap",
                            lambda workbook, sheet_name: create_stream_map_sheet(
                                workbook=workbook,
                                prefix=case_name,
                                log_callback=self.log.emit,
                                preserve_numbering=self.preserve_streammap_numbering,
                                create_backup=self.backup_streammap_on_overwrite,
                            ),
                        ),
                        ("-Calc", calc_obj.write_to_excel),
                        ("-Pumps", pumps_obj.write_to_excel),
                        ("-Hx", simple_hex_obj.export_to_excel),
                        ("-Comp", compressors_obj.write_to_excel),
                        ("-Col", column_obj.write_to_excel),
                        ("-Flash", flash_obj.write_to_excel),
                        ("-Components", components_obj.write_to_excel),
                        (
                            "-HMBL",
                            lambda workbook, sheet_name: create_hmbl_sheet(
                                workbook=workbook,
                                prefix=case_name,
                                log_callback=self.log.emit,
                                replace_existing=self.replace_existing_hmbl,
                            ),
                        ),
                    ]

                    for suffix, export_func in suffixes:
                        sheet_name = f"{case_name}{suffix}"
                        if sheet_name == "Sheet1":
                            self.log.emit("Skipping Sheet1: never update or remove this sheet.")
                            continue
                        if sheet_name in wb.sheetnames and suffix != "-StreamMap":
                            if suffix == "-HMBL" and not self.replace_existing_hmbl:
                                self.log.emit(
                                    f"Keeping existing sheet: {sheet_name} (HMBL replace setting OFF)"
                                )
                            else:
                                wb.remove(wb[sheet_name])
                        export_func(workbook=wb, sheet_name=sheet_name)

                    self._apply_sheet_visibility_policy(wb, case_name)

                    wb.save(workbook_path)
                    wb.close()

                    if is_macro_enabled:
                        assets_path = os.path.join(os.path.dirname(__file__), "assets")
                        ribbon_xml_path = os.path.join(assets_path, "ribbon_customUI.xml")

                        if os.path.exists(ribbon_xml_path):
                            self.log.emit("Injecting custom ribbon into workbook...")
                            if inject_ribbon(workbook_path, ribbon_xml_path, log_callback=self.log.emit):
                                self.log.emit("✓ Ribbon injection successful")
                            else:
                                self.log.emit("⚠ Ribbon injection failed, continuing...")
                        else:
                            self.log.emit(f"⚠ Ribbon XML not found at {ribbon_xml_path}, skipping ribbon injection")

                        self.log.emit("Attempting to import VBA modules...")
                        auto_import_vba_modules(workbook_path, log_callback=self.log.emit)

                    completed += 1
                    self.log.emit(f"Successfully processed case: {case_name}")
                    case_pct = int((idx / total_cases) * 100)
                    self.progress.emit(case_pct, f"Batch completed {idx}/{total_cases}: {case_name}")

                except Exception as exc:
                    self.log.emit(f"Error processing case {case_name}: {exc}")
                finally:
                    if P2DB is not None and P2SRV is not None:
                        cleanup_P2DB(P2DB, P2SRV)
                    if excel_app is not None:
                        cleanup_excel_com(excel_app)

            self.finished.emit(completed)
            self.progress.emit(100, f"Batch export completed ({completed}/{total_cases})")
        except Exception as exc:
            self.error.emit(f"Batch export failed: {exc}")
        finally:
            try:
                pythoncom.CoUninitialize()
            except Exception:
                pass
