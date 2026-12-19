"""Run-aware SQLite storage and read-only query support."""

from __future__ import annotations

import json
import sqlite3
from collections.abc import Generator, Iterable
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .serialization import json_safe

SCHEMA_VERSION = "3"

RUN_STATUSES = ("running", "completed", "partial", "failed", "cancelled")

_SCHEMA = """
CREATE TABLE IF NOT EXISTS schema_info (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS simulation_runs (
    run_id TEXT PRIMARY KEY,
    source_pr1_path TEXT NOT NULL,
    source_pr2_path TEXT NOT NULL,
    source_pr3_path TEXT NOT NULL,
    source_stem TEXT NOT NULL,
    source_sha256 TEXT NOT NULL,
    status TEXT NOT NULL
        CHECK (status IN ('running', 'completed', 'partial', 'failed', 'cancelled')),
    started_at TEXT NOT NULL,
    completed_at TEXT,
    error TEXT
);
CREATE INDEX IF NOT EXISTS idx_simulation_runs_sha256
    ON simulation_runs(source_sha256, started_at);
CREATE TABLE IF NOT EXISTS extracted_objects (
    run_id TEXT NOT NULL REFERENCES simulation_runs(run_id) ON DELETE CASCADE,
    category TEXT NOT NULL,
    object_name TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    PRIMARY KEY (run_id, category, object_name)
);
CREATE INDEX IF NOT EXISTS idx_extracted_objects_run_category
    ON extracted_objects(run_id, category);
CREATE TABLE IF NOT EXISTS extraction_warnings (
    warning_id INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id TEXT NOT NULL REFERENCES simulation_runs(run_id) ON DELETE CASCADE,
    category TEXT NOT NULL,
    message TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_extraction_warnings_run
    ON extraction_warnings(run_id, category);
CREATE TABLE IF NOT EXISTS components (
    run_id TEXT NOT NULL REFERENCES simulation_runs(run_id) ON DELETE CASCADE,
    component_name TEXT NOT NULL,
    simsci_name TEXT,
    molecular_weight REAL,
    carbon_number REAL,
    normal_boiling_point REAL,
    specific_gravity REAL,
    critical_temperature REAL,
    critical_pressure REAL,
    watson_k REAL,
    hydrogen_deficiency REAL,
    component_type REAL,
    family_name TEXT,
    databank TEXT,
    library_number REAL,
    phase TEXT,
    PRIMARY KEY (run_id, component_name)
);
CREATE TABLE IF NOT EXISTS stream_compositions (
    run_id TEXT NOT NULL REFERENCES simulation_runs(run_id) ON DELETE CASCADE,
    stream_name TEXT NOT NULL,
    phase TEXT NOT NULL,
    basis TEXT NOT NULL,
    component_name TEXT NOT NULL,
    percentage REAL,
    PRIMARY KEY (run_id, stream_name, phase, basis, component_name)
);
"""


def default_database_path() -> Path:
    import os

    override = os.environ.get("PROII_COM_DB_PATH")
    if override:
        return Path(override).expanduser().resolve()
    root = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    return (root / "proii-com-mcp" / "simulations.sqlite3").resolve()


def connect_database(path: str | Path) -> sqlite3.Connection:
    db_path = Path(path).expanduser().resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(str(db_path), timeout=30)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    return connection


@contextmanager
def _database(path: str | Path) -> Generator[sqlite3.Connection, None, None]:
    connection = connect_database(path)
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def _migrate_v1_to_v2(connection: sqlite3.Connection) -> None:
    """Move composition blobs from v1 payloads into the normalized tables."""
    rows = connection.execute(
        "SELECT run_id, object_name, payload_json FROM extracted_objects WHERE category = 'streams'"
    ).fetchall()
    component_rows: dict[tuple[str, str], tuple[Any, ...]] = {}
    percentage_rows: list[tuple[Any, ...]] = []
    updated: list[tuple[str, str, str]] = []

    for run_id, object_name, payload_json in rows:
        try:
            payload = json.loads(payload_json)
        except (TypeError, ValueError):
            continue
        if not isinstance(payload, dict) or "composition" not in payload:
            continue
        components, percentages = _split_composition(
            run_id, object_name, payload.get("composition")
        )
        for row in components:
            component_rows.setdefault((run_id, row[1]), row)
        percentage_rows.extend(percentages)
        payload.pop("composition", None)
        updated.append(
            (
                json.dumps(payload, ensure_ascii=False, allow_nan=False),
                run_id,
                object_name,
            )
        )

    if component_rows:
        connection.executemany(
            """
            INSERT OR REPLACE INTO components(
                    run_id, component_name, simsci_name, molecular_weight, carbon_number,
                    normal_boiling_point, specific_gravity, critical_temperature,
                    critical_pressure, watson_k, hydrogen_deficiency, component_type,
                    family_name, databank, library_number, phase
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            list(component_rows.values()),
        )
    if percentage_rows:
        connection.executemany(
            """
            INSERT OR REPLACE INTO stream_compositions(
                run_id, stream_name, phase, basis, component_name, percentage
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            percentage_rows,
        )
    if updated:
        connection.executemany(
            "UPDATE extracted_objects SET payload_json = ? WHERE run_id = ? AND object_name = ?",
            updated,
        )


_COMPONENT_V3_COLUMNS = (
    "normal_boiling_point REAL",
    "specific_gravity REAL",
    "critical_temperature REAL",
    "critical_pressure REAL",
    "watson_k REAL",
    "hydrogen_deficiency REAL",
    "component_type REAL",
    "family_name TEXT",
    "databank TEXT",
    "library_number REAL",
    "phase TEXT",
)


def _migrate_v2_to_v3(connection: sqlite3.Connection) -> None:
    """Backfill the full component columns from existing components payloads.

    Schema v3 widened the components table with the properties the
    componentsDB extractor reports (NBP, specific gravity, critical
    properties, and so on). Rows created before v3 only carry the values the
    stream-composition payloads provided (MW, carbon number); the rest are
    filled from the components category payloads when those exist.
    """
    existing = {
        row[1]
        for row in connection.execute("PRAGMA table_info(components)").fetchall()
    }
    for definition in _COMPONENT_V3_COLUMNS:
        column = definition.split()[0]
        if column not in existing:
            connection.execute(f"ALTER TABLE components ADD COLUMN {definition}")
    rows = connection.execute(
        "SELECT run_id, object_name, payload_json FROM extracted_objects "
        "WHERE category = 'components'"
    ).fetchall()
    updates: list[tuple[Any, ...]] = []
    for run_id, object_name, payload_json in rows:
        try:
            payload = json.loads(payload_json)
        except (TypeError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        row = _component_row_from_payload(run_id, object_name, payload)
        name = row[1]
        # (all 14 property columns, run_id, name, name)
        updates.append((*row[2:], run_id, name, name))
    if updates:
        connection.executemany(
            """
            UPDATE components SET
                simsci_name = COALESCE(simsci_name, ?),
                molecular_weight = COALESCE(molecular_weight, ?),
                carbon_number = COALESCE(carbon_number, ?),
                normal_boiling_point = COALESCE(normal_boiling_point, ?),
                specific_gravity = COALESCE(specific_gravity, ?),
                critical_temperature = COALESCE(critical_temperature, ?),
                critical_pressure = COALESCE(critical_pressure, ?),
                watson_k = COALESCE(watson_k, ?),
                hydrogen_deficiency = COALESCE(hydrogen_deficiency, ?),
                component_type = COALESCE(component_type, ?),
                family_name = COALESCE(family_name, ?),
                databank = COALESCE(databank, ?),
                library_number = COALESCE(library_number, ?),
                phase = COALESCE(phase, ?)
                    WHERE run_id = ? AND (component_name = ? OR simsci_name = ?)
            """,
            updates,
        )


def initialize_database(path: str | Path) -> None:
    with _database(path) as connection:
        connection.executescript(_SCHEMA)
        row = connection.execute(
            "SELECT value FROM schema_info WHERE key = 'schema_version'"
        ).fetchone()
        previous = row[0] if row else None
        if previous is not None and previous.isdigit() and int(previous) > int(SCHEMA_VERSION):
            raise RuntimeError(
                f"Database schema version {previous} is newer than this build "
                f"understands ({SCHEMA_VERSION}). Upgrade proii-com-mcp."
            )
        if previous == "1":
            _migrate_v1_to_v2(connection)
        if previous in ("1", "2"):
            _migrate_v2_to_v3(connection)
        connection.execute(
            "INSERT OR REPLACE INTO schema_info(key, value) VALUES('schema_version', ?)",
            (SCHEMA_VERSION,),
        )


def create_run(path: str | Path, run: dict[str, Any]) -> None:
    initialize_database(path)
    with _database(path) as connection:
        connection.execute(
            """
            INSERT INTO simulation_runs (
                run_id, source_pr1_path, source_pr2_path, source_pr3_path,
                source_stem, source_sha256, status, started_at
            ) VALUES (?, ?, ?, ?, ?, ?, 'running', ?)
            """,
            (
                run["run_id"],
                run["files"]["pr1"]["path"],
                run["files"]["pr2"]["path"],
                run["files"]["pr3"]["path"],
                run["stem"],
                run["fingerprint_sha256"],
                datetime.now(timezone.utc).isoformat(),
            ),
        )


_COMPOSITION_PHASES = ("Total Composition", "Vapor Composition", "Liquid Composition")

# Keys in a componentsDB payload mapped to the components table columns, in
# table column order (after run_id, component_name, simsci_name). The
# payload's ``Component Name`` is the SimSciLib-resolved name (e.g.
# HYDROGEN), which the stream-composition path stores as ``simsci_name``;
# the PII id (e.g. H2) is not present in the components payload, so the row
# is keyed by the resolved name and matched back via ``simsci_name``.
_COMPONENT_PAYLOAD_COLUMNS = (
    ("Molecular Weight", "molecular_weight"),
    ("Carbon Number", "carbon_number"),
    ("Normal Boiling Point", "normal_boiling_point"),
    ("Specific Gravity", "specific_gravity"),
    ("Critical Temperature", "critical_temperature"),
    ("Critical Pressure", "critical_pressure"),
    ("Watson K", "watson_k"),
    ("Hydrogen Deficiency", "hydrogen_deficiency"),
    ("Component Type", "component_type"),
    ("Family Name", "family_name"),
    ("Databank", "databank"),
    ("Library Number", "library_number"),
    ("Phase", "phase"),
)


def _component_row_from_payload(
    run_id: str, object_name: str, payload: dict[str, Any]
) -> tuple[Any, ...]:
    """Build a components-table row from a componentsDB extractor payload.

    The payload keys are the display names from the Python example
    (componentsDB.py); the table stores them under snake_case columns. The
    row is keyed by the payload's own ``Component Name`` (the SimSciLib
    name), which is also stored as ``simsci_name`` so it can be matched back
    to stream-composition rows keyed by the PII id.
    """
    name = payload.get("Component Name") or object_name
    values = [run_id, str(name), str(name)]
    for payload_key, _column_name in _COMPONENT_PAYLOAD_COLUMNS:
        values.append(payload.get(payload_key))
    return tuple(values)


def _column(values: Any, index: int) -> Any:
    if isinstance(values, list) and index < len(values):
        return values[index]
    return None


def _split_composition(
    run_id: str, stream_name: str, composition: Any
) -> tuple[list[tuple[Any, ...]], list[tuple[Any, ...]]]:
    """Split a stream composition payload into component and percentage rows.

    The extractor repeats the full component metadata (names, molecular weight,
    carbon number) once per phase and per basis, which made composition data
    ~93% of every stream payload. Only the percentages actually vary, so the
    metadata is stored once per run and the percentages once per phase/basis.
    """
    if not isinstance(composition, dict):
        return [], []

    component_rows: dict[str, tuple[Any, ...]] = {}
    percentage_rows: list[tuple[Any, ...]] = []

    for phase in _COMPOSITION_PHASES:
        phase_data = composition.get(phase)
        if not isinstance(phase_data, dict):
            continue
        for basis, basis_data in phase_data.items():
            if not isinstance(basis_data, dict):
                continue
            names = basis_data.get("PII Component Names")
            if not isinstance(names, list):
                continue
            simsci_names = basis_data.get("SimSciLib Component Names")
            weights = basis_data.get("Component MW")
            carbons = basis_data.get("Carbon Number")
            percentages = basis_data.get("Composition Percentages")

            for index, name in enumerate(names):
                component_name = str(name)
                if component_name not in component_rows:
                    component_rows[component_name] = (
                        run_id,
                        component_name,
                        _column(simsci_names, index),
                        _column(weights, index),
                        _column(carbons, index),
                                    None,  # normal_boiling_point
                                    None,  # specific_gravity
                                    None,  # critical_temperature
                                    None,  # critical_pressure
                                    None,  # watson_k
                                    None,  # hydrogen_deficiency
                                    None,  # component_type
                                    None,  # family_name
                                    None,  # databank
                                    None,  # library_number
                                    None,  # phase
                    )
                percentage = _column(percentages, index)
                # A zero or missing percentage means the component is absent
                # from that phase/basis. Storing those rows made 70% of the
                # table empty, so absence is represented by a missing row.
                if not isinstance(percentage, (int, float)) or percentage == 0:
                    continue
                percentage_rows.append(
                    (
                        run_id,
                        stream_name,
                        phase,
                        str(basis),
                        component_name,
                        percentage,
                    )
                )

    return list(component_rows.values()), percentage_rows


def store_category(
    path: str | Path,
    run_id: str,
    category: str,
    objects: Iterable[tuple[str, Any]],
) -> int:
    rows = []
    component_rows: dict[str, tuple[Any, ...]] = {}
    percentage_rows: list[tuple[Any, ...]] = []

    for name, payload in objects:
        object_name = str(name)
        if category == "streams" and isinstance(payload, dict):
            components, percentages = _split_composition(
                run_id, object_name, payload.get("composition")
            )
            for row in components:
                component_rows.setdefault(row[1], row)
            percentage_rows.extend(percentages)
            payload = {key: value for key, value in payload.items() if key != "composition"}
        elif category == "components" and isinstance(payload, dict):
            # The componentsDB extractor returns the full component metadata.
            # Normalize it into the components table so NBP and the other
            # properties are always queryable, not only when the payload is
            # read back out of extracted_objects.
            component_rows.setdefault(
                object_name, _component_row_from_payload(run_id, object_name, payload)
            )
        rows.append(
            (
                run_id,
                category,
                object_name,
                json.dumps(json_safe(payload), ensure_ascii=False, allow_nan=False),
            )
        )

    with _database(path) as connection:
        # Refuse to write into a run that has already finished: INSERT OR REPLACE
        # would otherwise mix new rows into a completed run with no indication.
        status_row = connection.execute(
            "SELECT status FROM simulation_runs WHERE run_id = ?", (run_id,)
        ).fetchone()
        if status_row is None:
            raise ValueError(f"Unknown run: {run_id}")
        if status_row[0] != "running":
            raise ValueError(
                f"Run {run_id} is '{status_row[0]}'; data can only be stored while it is running."
            )
        connection.executemany(
            """
            INSERT OR REPLACE INTO extracted_objects(run_id, category, object_name, payload_json)
            VALUES (?, ?, ?, ?)
            """,
            rows,
        )
        if component_rows:
            connection.executemany(
                """
                INSERT INTO components(
                    run_id, component_name, simsci_name, molecular_weight, carbon_number,
                    normal_boiling_point, specific_gravity, critical_temperature,
                    critical_pressure, watson_k, hydrogen_deficiency, component_type,
                    family_name, databank, library_number, phase
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(run_id, component_name) DO UPDATE SET
                    simsci_name = COALESCE(components.simsci_name, excluded.simsci_name),
                    molecular_weight = COALESCE(components.molecular_weight, excluded.molecular_weight),
                    carbon_number = COALESCE(components.carbon_number, excluded.carbon_number),
                    normal_boiling_point = COALESCE(components.normal_boiling_point, excluded.normal_boiling_point),
                    specific_gravity = COALESCE(components.specific_gravity, excluded.specific_gravity),
                    critical_temperature = COALESCE(components.critical_temperature, excluded.critical_temperature),
                    critical_pressure = COALESCE(components.critical_pressure, excluded.critical_pressure),
                    watson_k = COALESCE(components.watson_k, excluded.watson_k),
                    hydrogen_deficiency = COALESCE(components.hydrogen_deficiency, excluded.hydrogen_deficiency),
                    component_type = COALESCE(components.component_type, excluded.component_type),
                    family_name = COALESCE(components.family_name, excluded.family_name),
                    databank = COALESCE(components.databank, excluded.databank),
                    library_number = COALESCE(components.library_number, excluded.library_number),
                    phase = COALESCE(components.phase, excluded.phase)
                """,
                list(component_rows.values()),
            )
            # The components category keys rows by the SimSciLib name (e.g.
            # HYDROGEN) while stream compositions key them by the PII id (e.g.
            # H2). When both categories are extracted, merge the full metadata
            # into the PII-keyed rows via the simsci_name bridge.
            simsci_updates = [
                (*row[3:], run_id, row[2])
                for row in component_rows.values()
                if row[2] is not None
            ]
            if simsci_updates:
                connection.executemany(
                    """
                    UPDATE components SET
                        molecular_weight = COALESCE(molecular_weight, ?),
                        carbon_number = COALESCE(carbon_number, ?),
                        normal_boiling_point = COALESCE(normal_boiling_point, ?),
                        specific_gravity = COALESCE(specific_gravity, ?),
                        critical_temperature = COALESCE(critical_temperature, ?),
                        critical_pressure = COALESCE(critical_pressure, ?),
                        watson_k = COALESCE(watson_k, ?),
                        hydrogen_deficiency = COALESCE(hydrogen_deficiency, ?),
                        component_type = COALESCE(component_type, ?),
                        family_name = COALESCE(family_name, ?),
                        databank = COALESCE(databank, ?),
                        library_number = COALESCE(library_number, ?),
                        phase = COALESCE(phase, ?)
                    WHERE run_id = ? AND simsci_name = ?
                    """,
                    simsci_updates,
                )
        if percentage_rows:
            connection.executemany(
                """
                INSERT OR REPLACE INTO stream_compositions(
                    run_id, stream_name, phase, basis, component_name, percentage
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                percentage_rows,
            )
    return len(rows)


def add_warning(path: str | Path, run_id: str, category: str, message: str) -> None:
    add_warnings(path, run_id, category, [message])


def add_warnings(
    path: str | Path, run_id: str, category: str, messages: Iterable[str]
) -> None:
    rows = [
        (run_id, category, message, datetime.now(timezone.utc).isoformat())
        for message in messages
    ]
    if not rows:
        return
    with _database(path) as connection:
        connection.executemany(
            """
            INSERT INTO extraction_warnings(run_id, category, message, created_at)
            VALUES (?, ?, ?, ?)
            """,
            rows,
        )


def finish_run(path: str | Path, run_id: str, status: str, error: str | None = None) -> None:
    with _database(path) as connection:
        connection.execute(
            """
            UPDATE simulation_runs
            SET status = ?, completed_at = ?, error = ?
            WHERE run_id = ?
            """,
            (status, datetime.now(timezone.utc).isoformat(), error, run_id),
        )


def _run_categories(connection: sqlite3.Connection, run_id: str) -> set[str]:
    return {
        row[0]
        for row in connection.execute(
            "SELECT DISTINCT category FROM extracted_objects WHERE run_id = ?",
            (run_id,),
        )
    }


def find_reusable_run(
    path: str | Path, source_sha256: str, categories: Iterable[str]
) -> str | None:
    """Return a completed run for the same source that already holds every category.

    Re-extracting an unchanged simulation produces identical data, so an earlier
    completed run can be reused instead of duplicating ~23 MB of payload. The
    newest qualifying run wins, matching what :func:`prune_runs` keeps.
    """
    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        return None
    wanted = set(categories)
    if not wanted:
        return None
    with _read_only_database(db_path) as connection:
        candidates = connection.execute(
            """
            SELECT run_id FROM simulation_runs
            WHERE source_sha256 = ? AND status = 'completed'
            ORDER BY started_at DESC
            """,
            (source_sha256,),
        ).fetchall()
        for (run_id,) in candidates:
            if wanted <= _run_categories(connection, run_id):
                return run_id
    return None


def delete_run(path: str | Path, run_id: str) -> bool:
    """Delete a run and everything that references it."""
    with _database(path) as connection:
        cursor = connection.execute("DELETE FROM simulation_runs WHERE run_id = ?", (run_id,))
        return cursor.rowcount > 0


def prune_runs(path: str | Path, keep_failed: bool = False) -> dict[str, int]:
    """Remove failed runs and superseded duplicates of the same source.

    For each ``source_sha256`` the run holding the most categories is kept, so a
    narrow re-extraction never displaces a richer earlier one. Ties are broken by
    the most recent ``started_at``. By default every failed run is dropped.

    Returns the number of runs removed per reason.
    """
    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        return {"failed": 0, "duplicate": 0}
    removed = {"failed": 0, "duplicate": 0}
    with _database(db_path) as connection:
        if not keep_failed:
            cursor = connection.execute("DELETE FROM simulation_runs WHERE status = 'failed'")
            removed["failed"] = cursor.rowcount

        completed = connection.execute(
            """
            SELECT run_id, source_sha256, started_at FROM simulation_runs
            WHERE status = 'completed'
            ORDER BY source_sha256, started_at DESC
            """
        ).fetchall()

        best_by_source: dict[str, tuple[str, int]] = {}
        for run_id, source_sha256, _started_at in completed:
            category_count = len(_run_categories(connection, run_id))
            current = best_by_source.get(source_sha256)
            # Rows arrive newest-first, so a strict ">" keeps the newest run on a
            # tie while still preferring a run with more categories.
            if current is None or category_count > current[1]:
                best_by_source[source_sha256] = (run_id, category_count)

        keep = {run_id for run_id, _count in best_by_source.values()}
        duplicates = [
            run_id for run_id, _sha, _started in completed if run_id not in keep
        ]
        for run_id in duplicates:
            connection.execute("DELETE FROM simulation_runs WHERE run_id = ?", (run_id,))
        removed["duplicate"] = len(duplicates)
    return removed


def vacuum_database(path: str | Path) -> None:
    """Reclaim space left behind by deleted runs."""
    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        return
    connection = sqlite3.connect(str(db_path), timeout=30)
    try:
        connection.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        connection.execute("VACUUM")
    finally:
        connection.close()


def list_runs(path: str | Path, limit: int = 50) -> list[dict[str, Any]]:
    if not 1 <= limit <= 500:
        raise ValueError("limit must be between 1 and 500")
    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        return []
    with _read_only_database(db_path) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT r.*,
                   (SELECT COUNT(*) FROM extracted_objects o WHERE o.run_id = r.run_id) AS object_count,
                   (SELECT COUNT(*) FROM extraction_warnings w WHERE w.run_id = r.run_id) AS warning_count
            FROM simulation_runs r
            ORDER BY r.started_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


def query_database(path: str | Path, query: str, limit: int = 100) -> dict[str, Any]:
    """Run a bounded read-only SELECT/WITH query against the simulation database."""
    if not 1 <= limit <= 1000:
        raise ValueError("limit must be between 1 and 1000")
    statement = query.strip()
    if not statement:
        raise ValueError("query cannot be empty")
    if statement.endswith(";"):
        statement = statement[:-1].rstrip()
    if ";" in statement:
        raise ValueError("Only one SQL statement is allowed.")
    if not statement[:6].upper() == "SELECT" and not statement[:4].upper() == "WITH":
        raise ValueError("Only SELECT or WITH queries are allowed.")

    db_path = Path(path).expanduser().resolve()
    if not db_path.is_file():
        raise FileNotFoundError(f"Simulation database does not exist: {db_path}")

    def authorize(action: int, *arguments: Any) -> int:
        read_actions = {
            sqlite3.SQLITE_SELECT,
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION,
            sqlite3.SQLITE_RECURSIVE,
        }
        function_name = (
            str(arguments[1]).lower()
            if len(arguments) > 1 and arguments[1] is not None
            else ""
        )
        if function_name == "load_extension":
            return sqlite3.SQLITE_DENY
        # Table-valued pragmas (pragma_table_info and friends) surface as
        # SQLITE_PRAGMA, not SQLITE_READ. They are read-only introspection and
        # the connection is already opened read-only, so allow them.
        if action == sqlite3.SQLITE_PRAGMA:
            return sqlite3.SQLITE_OK
        if action in read_actions:
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY

    with _read_only_database(db_path) as connection:
        connection.set_authorizer(authorize)
        cursor = connection.execute(f"SELECT * FROM ({statement}) AS bounded_query LIMIT ?", (limit,))
        columns = [column[0] for column in cursor.description or ()]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
    return {"columns": columns, "rows": json_safe(rows), "row_count": len(rows), "limit": limit}


@contextmanager
def _read_only_database(path: Path) -> Generator[sqlite3.Connection, None, None]:
    connection = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
    try:
        yield connection
    finally:
        connection.close()


def schema_description() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "tables": {
            "simulation_runs": [
                "run_id", "source_pr1_path", "source_pr2_path", "source_pr3_path",
                "source_stem", "source_sha256", "status", "started_at", "completed_at", "error",
            ],
            "extracted_objects": ["run_id", "category", "object_name", "payload_json"],
            "extraction_warnings": ["warning_id", "run_id", "category", "message", "created_at"],
            "components": [
                "run_id", "component_name", "simsci_name", "molecular_weight", "carbon_number",
                            "normal_boiling_point", "specific_gravity", "critical_temperature",
                            "critical_pressure", "watson_k", "hydrogen_deficiency", "component_type",
                            "family_name", "databank", "library_number", "phase",
            ],
            "stream_compositions": [
                "run_id", "stream_name", "phase", "basis", "component_name", "percentage",
            ],
            "schema_info": ["key", "value"],
        },
        "notes": {
            "status_values": list(RUN_STATUSES),
            "composition": (
                "Stream composition is normalized: component metadata lives in "
                "`components` once per run, and percentages live in "
                "`stream_compositions` keyed by phase (Total/Vapor/Liquid) and "
                "basis (mol%/wt%/LV%). Zero percentages are not stored: a missing "
                "row means the component is absent from that phase and basis."
            ),
        },
        "query_policy": "Read-only SELECT/WITH statements; results are capped by the requested limit.",
    }
