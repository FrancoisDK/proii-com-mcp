import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile

from openpyxl import Workbook

from P2com import instantiate_P2DB, cleanup_P2DB
from streams import Streams
from calc import Calculator
from pumps import Pumps
from simple_heat_exchangers import SimpleHex
from compressors import Compressors
from column import Column
from flash import Flash
from componentsDB import Components


def _log(msg: str) -> None:
    print(msg)


def run_smoke_test(
    simulation_path: str,
    output_path: str | None = None,
    strict_warnings: bool = False,
    dry_run: bool = False,
) -> int:
    P2DB = None
    P2SRV = None
    wb = Workbook()

    # Remove the default sheet so each exporter owns its target sheet name.
    if wb.active and wb.active.title == "Sheet":
        wb.remove(wb.active)

    try:
        if dry_run:
            _log("Running smoke test in dry-run mode (no PRO/II COM connection).")
            dry_run_sheets = [
                "SMK-Strm",
                "SMK-Calc",
                "SMK-Pumps",
                "SMK-Hx",
                "SMK-Comp",
                "SMK-Col",
                "SMK-Flash",
                "SMK-Components",
            ]
            for name in dry_run_sheets:
                ws = wb.create_sheet(name)
                ws["A1"] = "DRY_RUN_PLACEHOLDER"

            if output_path is None:
                with NamedTemporaryFile(prefix="proii_smoke_", suffix=".xlsx", delete=False) as tmp:
                    output_path = tmp.name

            out_path = Path(output_path)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            wb.save(str(out_path))
            _log(f"Dry-run smoke test completed successfully. Output workbook: {out_path}")
            return 0

        _log(f"Connecting to PRO/II simulation: {simulation_path}")
        P2DB, P2SRV = instantiate_P2DB(simulation_path)

        _log("Instantiating exporter classes...")
        streams_obj = Streams(P2DB, log_callback=_log)
        if streams_obj.stream_warning_count > 0:
            _log(
                "Stream extraction warnings: "
                f"{streams_obj.stream_warning_count} warning(s) across "
                f"{streams_obj.stream_warning_streams} stream(s)."
            )
            if strict_warnings:
                _log("Strict warnings mode enabled; failing smoke test due to stream warnings.")
                return 2

        calc_obj = Calculator(P2DB, log_callback=_log)
        pumps_obj = Pumps(P2DB, log_callback=_log)
        simple_hex_obj = SimpleHex(P2DB, log_callback=_log)
        compressors_obj = Compressors(P2DB, log_callback=_log)
        column_obj = Column(P2DB, log_callback=_log)
        flash_obj = Flash(P2DB, log_callback=_log)
        components_obj = Components(P2DB, log_callback=_log)

        _log("Writing smoke-test worksheets...")
        streams_obj.export_streams_to_excel(workbook=wb, sheet_name="SMK-Strm")
        calc_obj.write_to_excel(workbook=wb, sheet_name="SMK-Calc")
        pumps_obj.write_to_excel(workbook=wb, sheet_name="SMK-Pumps")
        simple_hex_obj.export_to_excel(workbook=wb, sheet_name="SMK-Hx")
        compressors_obj.write_to_excel(workbook=wb, sheet_name="SMK-Comp")
        column_obj.write_to_excel(workbook=wb, sheet_name="SMK-Col")
        flash_obj.write_to_excel(workbook=wb, sheet_name="SMK-Flash")
        components_obj.write_to_excel(workbook=wb, sheet_name="SMK-Components")

        if output_path is None:
            with NamedTemporaryFile(prefix="proii_smoke_", suffix=".xlsx", delete=False) as tmp:
                output_path = tmp.name

        out_path = Path(output_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        wb.save(str(out_path))
        _log(f"Smoke test completed successfully. Output workbook: {out_path}")
        return 0

    except Exception as exc:
        _log(f"Smoke test failed: {exc}")
        return 1

    finally:
        try:
            wb.close()
        except Exception:
            pass
        if P2DB is not None and P2SRV is not None:
            try:
                cleanup_P2DB(P2DB, P2SRV)
                _log("PRO/II connection closed.")
            except Exception as cleanup_exc:
                _log(f"Cleanup warning: {cleanup_exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test all PRO/II exporter classes.")
    parser.add_argument(
        "--simulation",
        required=False,
        help="Path to PRO/II .pr1/.prz simulation file (required unless --dry-run is used).",
    )
    parser.add_argument("--output", required=False, help="Output workbook path for smoke test")
    parser.add_argument(
        "--strict-warnings",
        action="store_true",
        help="Fail smoke test if any stream extraction warnings are encountered.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run without COM/PRO-II access; writes placeholder sheets for CI sanity checks.",
    )
    args = parser.parse_args()

    if not args.dry_run and not args.simulation:
        parser.error("--simulation is required unless --dry-run is specified.")

    return run_smoke_test(
        args.simulation or "DRY_RUN_SIMULATION",
        args.output,
        strict_warnings=args.strict_warnings,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
