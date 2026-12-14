import argparse
from pathlib import Path

from export_logic import normalize_batch_workbook_path
from export_workers import BatchExportWorker


def _log(msg: str) -> None:
    print(msg)


def _build_entries(output_dir: Path, case_names: list[str], simulation_path: str, mode: str) -> list[dict[str, str]]:
    entries = []
    for case_name in case_names:
        target = output_dir / f"batch_worker_{case_name}"
        workbook_path = normalize_batch_workbook_path(str(target), mode=mode)
        entries.append(
            {
                "case_name": case_name,
                "workbook_path": workbook_path,
                "simulation_path": simulation_path,
            }
        )
    return entries


def main() -> int:
    parser = argparse.ArgumentParser(description="Smoke test BatchExportWorker path and workflow behavior.")
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Output directory for generated smoke-test workbooks.",
    )
    parser.add_argument(
        "--simulation",
        help="Path to a PRO/II .pr1/.prz file (required unless --dry-run is used).",
    )
    parser.add_argument(
        "--cases",
        default="U700A,U700B,U700C",
        help="Comma-separated case names.",
    )
    parser.add_argument(
        "--mode",
        choices=["auto", "xlsx", "xlsm"],
        default="xlsx",
        help="Workbook extension mode applied to generated output paths.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run without COM/PRO-II calls; creates placeholder sheets for CI sanity checks.",
    )
    args = parser.parse_args()

    if not args.dry_run and not args.simulation:
        parser.error("--simulation is required unless --dry-run is specified.")

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    case_names = [case.strip() for case in args.cases.split(",") if case.strip()]
    if not case_names:
        parser.error("At least one case name is required in --cases.")

    simulation_path = args.simulation if args.simulation else "DRY_RUN_SIMULATION"
    entries = _build_entries(output_dir, case_names, simulation_path, args.mode)

    for entry in entries:
        p = Path(entry["workbook_path"])
        if p.exists():
            p.unlink()

    worker = BatchExportWorker(entries, dry_run=args.dry_run)
    worker.log.connect(_log)

    result = {"completed": None, "error": None}

    def _on_finished(count: int) -> None:
        result["completed"] = count
        _log(f"Batch worker finished: {count} case(s) completed.")

    def _on_error(message: str) -> None:
        result["error"] = message
        _log(f"Batch worker error: {message}")

    worker.finished.connect(_on_finished)
    worker.error.connect(_on_error)

    worker.run()

    if result["error"]:
        return 1
    if result["completed"] != len(entries):
        _log(f"Unexpected completed count: {result['completed']}")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
