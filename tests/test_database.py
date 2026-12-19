import json
import sqlite3

import pytest

from proii_com_mcp.database import (
    add_warning,
    create_run,
    delete_run,
    find_reusable_run,
    finish_run,
    initialize_database,
    list_runs,
    prune_runs,
    query_database,
    store_category,
)


def _run():
    return {
        "run_id": "run-1",
        "stem": "case",
        "fingerprint_sha256": "abc123",
        "files": {
            key: {"path": f"C:/runs/case.{key}"}
            for key in ("pr1", "pr2", "pr3")
        },
    }


def test_persists_run_objects_and_warnings(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    count = store_category(database, "run-1", "streams", [("S1", {"flow": 12.5})])
    add_warning(database, "run-1", "columns", "No column data was returned.")
    finish_run(database, "run-1", "partial")

    assert count == 1
    runs = list_runs(database)
    assert runs[0]["status"] == "partial"
    assert runs[0]["object_count"] == 1
    assert runs[0]["warning_count"] == 1
    result = query_database(
        database,
        "SELECT category, object_name, payload_json FROM extracted_objects",
    )
    assert json.loads(result["rows"][0]["payload_json"]) == {"flow": 12.5}


def test_query_is_bounded_and_rejects_writes(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    with pytest.raises(ValueError, match="Only SELECT or WITH"):
        query_database(database, "DELETE FROM simulation_runs")
    with pytest.raises(ValueError, match="one SQL statement"):
        query_database(database, "SELECT 1; SELECT 2")
    with pytest.raises(ValueError, match="between 1 and 1000"):
        query_database(database, "SELECT 1", limit=0)


def test_query_reads_from_database_in_read_only_mode(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    with pytest.raises(sqlite3.DatabaseError):
        query_database(database, "SELECT load_extension('untrusted.dll')")


def _composition_payload():
    return {
        "stream": {"General Data": {"Stream Name": "S1"}},
        "composition": {
            "Total Composition": {
                "mol%": {
                    "PII Component Names": ["H2", "CH4"],
                    "SimSciLib Component Names": ["HYDROGEN", "METHANE"],
                    "Component MW": [2.016, 16.043],
                    "Carbon Number": [0.0, 1.0],
                    "PlaceHolder": ["mol%", "mol%"],
                    "Composition Percentages": [70.0, 30.0],
                },
                "wt%": {
                    "PII Component Names": ["H2", "CH4"],
                    "SimSciLib Component Names": ["HYDROGEN", "METHANE"],
                    "Component MW": [2.016, 16.043],
                    "Carbon Number": [0.0, 1.0],
                    "PlaceHolder": ["wt%", "wt%"],
                    "Composition Percentages": [22.7, 77.3],
                },
            },
            "Vapor Composition": {
                "mol%": {
                    "PII Component Names": ["H2", "CH4"],
                    "SimSciLib Component Names": ["HYDROGEN", "METHANE"],
                    "Component MW": [2.016, 16.043],
                    "Carbon Number": [0.0, 1.0],
                    "PlaceHolder": ["mol%", "mol%"],
                    "Composition Percentages": [70.0, 30.0],
                }
            },
        },
    }


def test_composition_is_normalized_out_of_the_payload(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", _composition_payload())])

    payload = query_database(
        database, "SELECT payload_json FROM extracted_objects WHERE object_name = 'S1'"
    )["rows"][0]["payload_json"]
    assert "composition" not in json.loads(payload)

    components = query_database(
        database, "SELECT component_name, simsci_name, molecular_weight FROM components ORDER BY component_name"
    )["rows"]
    assert [row["component_name"] for row in components] == ["CH4", "H2"]
    assert components[1]["simsci_name"] == "HYDROGEN"
    assert components[1]["molecular_weight"] == 2.016

    percentages = query_database(
        database,
        "SELECT phase, basis, component_name, percentage FROM stream_compositions "
        "WHERE component_name = 'H2' ORDER BY phase, basis",
    )["rows"]
    assert [(row["phase"], row["basis"], row["percentage"]) for row in percentages] == [
        ("Total Composition", "mol%", 70.0),
        ("Total Composition", "wt%", 22.7),
        ("Vapor Composition", "mol%", 70.0),
    ]


def test_component_metadata_is_stored_once_per_run(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", _composition_payload())])

    count = query_database(database, "SELECT COUNT(*) AS n FROM components")["rows"][0]["n"]
    assert count == 2


def _component_payload():
    """A componentsDB-style payload with the full metadata."""
    return {
        "Component Name": "HYDROGEN",
        "Databank": "Library",
        "Phase": "Vap",
        "Molecular Weight": 2.016,
        "Specific Gravity": 0.069,
        "Normal Boiling Point": 20.39,
        "Critical Temperature": 33.19,
        "Critical Pressure": 1313.0,
        "Watson K": 12.5,
        "Carbon Number": 0.0,
        "Hydrogen Deficiency": 0.0,
        "Component Type": 109,
        "Family Name": "Paraffins",
        "Library Number": 1010010,
    }


def test_components_category_populates_full_component_columns(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "components", [("HYDROGEN", _component_payload())])

    rows = query_database(
        database,
        "SELECT component_name, simsci_name, molecular_weight, carbon_number, "
        "normal_boiling_point, specific_gravity, critical_temperature, critical_pressure, "
        "watson_k, hydrogen_deficiency, component_type, family_name, databank, "
        "library_number, phase FROM components",
    )["rows"]
    assert len(rows) == 1
    row = rows[0]
    assert row["component_name"] == "HYDROGEN"
    assert row["simsci_name"] == "HYDROGEN"
    assert row["normal_boiling_point"] == 20.39
    assert row["specific_gravity"] == 0.069
    assert row["critical_temperature"] == 33.19
    assert row["critical_pressure"] == 1313.0
    assert row["watson_k"] == 12.5
    assert row["hydrogen_deficiency"] == 0.0
    assert row["component_type"] == 109
    assert row["family_name"] == "Paraffins"
    assert row["databank"] == "Library"
    assert row["library_number"] == 1010010
    assert row["phase"] == "Vap"


def test_v2_database_is_migrated_to_v3_with_component_details(tmp_path):
    database = tmp_path / "runs.sqlite3"
    connection = sqlite3.connect(database)
    connection.executescript(
        """
        CREATE TABLE schema_info (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE simulation_runs (
            run_id TEXT PRIMARY KEY, source_pr1_path TEXT NOT NULL,
            source_pr2_path TEXT NOT NULL, source_pr3_path TEXT NOT NULL,
            source_stem TEXT NOT NULL, source_sha256 TEXT NOT NULL,
            status TEXT NOT NULL, started_at TEXT NOT NULL,
            completed_at TEXT, error TEXT
        );
        CREATE TABLE extracted_objects (
            run_id TEXT NOT NULL, category TEXT NOT NULL,
            object_name TEXT NOT NULL, payload_json TEXT NOT NULL,
            PRIMARY KEY (run_id, category, object_name)
        );
        CREATE TABLE extraction_warnings (
            warning_id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT NOT NULL,
            category TEXT NOT NULL, message TEXT NOT NULL, created_at TEXT NOT NULL
        );
        CREATE TABLE components (
            run_id TEXT NOT NULL, component_name TEXT NOT NULL,
            simsci_name TEXT, molecular_weight REAL, carbon_number REAL,
            PRIMARY KEY (run_id, component_name)
        );
        CREATE TABLE stream_compositions (
            run_id TEXT NOT NULL, stream_name TEXT NOT NULL,
            phase TEXT NOT NULL, basis TEXT NOT NULL,
            component_name TEXT NOT NULL, percentage REAL,
            PRIMARY KEY (run_id, stream_name, phase, basis, component_name)
        );
        INSERT INTO schema_info VALUES ('schema_version', '2');
        INSERT INTO simulation_runs VALUES
            ('run-1', 'a.pr1', 'a.pr2', 'a.pr3', 'a', 'abc123', 'completed',
             '2026-01-01T00:00:00+00:00', '2026-01-01T00:01:00+00:00', NULL);
        INSERT INTO components VALUES
            ('run-1', 'H2', 'HYDROGEN', 2.016, 0.0);
        """
    )
    connection.execute(
        "INSERT INTO extracted_objects VALUES ('run-1', 'components', 'HYDROGEN', ?)",
        (json.dumps(_component_payload()),),
    )
    connection.commit()
    connection.close()

    initialize_database(database)

    version = query_database(
        database, "SELECT value FROM schema_info WHERE key = 'schema_version'"
    )["rows"][0]["value"]
    assert version == "3"
    row = query_database(
        database,
        "SELECT normal_boiling_point, specific_gravity, critical_temperature, "
        "family_name, databank, library_number FROM components WHERE component_name = 'H2'",
    )["rows"][0]
    assert row["normal_boiling_point"] == 20.39
    assert row["specific_gravity"] == 0.069
    assert row["critical_temperature"] == 33.19
    assert row["family_name"] == "Paraffins"
    assert row["databank"] == "Library"
    assert row["library_number"] == 1010010


def test_find_reusable_run_requires_all_categories(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", {"flow": 1})])
    finish_run(database, "run-1", "completed")

    assert find_reusable_run(database, "abc123", ["streams"]) == "run-1"
    assert find_reusable_run(database, "abc123", ["streams", "columns"]) is None
    assert find_reusable_run(database, "other", ["streams"]) is None


def test_find_reusable_run_ignores_incomplete_runs(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", {"flow": 1})])
    finish_run(database, "run-1", "failed")

    assert find_reusable_run(database, "abc123", ["streams"]) is None


def test_delete_run_cascades_to_children(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", _composition_payload())])
    add_warning(database, "run-1", "streams", "warning")

    assert delete_run(database, "run-1") is True
    for table in ("extracted_objects", "extraction_warnings", "components", "stream_compositions"):
        count = query_database(database, f"SELECT COUNT(*) AS n FROM {table}")["rows"][0]["n"]
        assert count == 0, table


def test_prune_removes_failed_and_superseded_runs(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    finish_run(database, "run-1", "failed")

    older = dict(_run(), run_id="run-2")
    create_run(database, older)
    finish_run(database, "run-2", "completed")

    newer = dict(_run(), run_id="run-3")
    create_run(database, newer)
    finish_run(database, "run-3", "completed")

    removed = prune_runs(database)

    assert removed == {"failed": 1, "duplicate": 1}
    remaining = [row["run_id"] for row in list_runs(database)]
    assert remaining == ["run-3"]


def test_status_check_constraint_rejects_unknown_values(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())

    with pytest.raises(sqlite3.IntegrityError):
        finish_run(database, "run-1", "bogus")


def test_v1_database_is_migrated_to_normalized_tables(tmp_path):
    database = tmp_path / "runs.sqlite3"
    connection = sqlite3.connect(database)
    connection.executescript(
        """
        CREATE TABLE schema_info (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE simulation_runs (
            run_id TEXT PRIMARY KEY, source_pr1_path TEXT NOT NULL,
            source_pr2_path TEXT NOT NULL, source_pr3_path TEXT NOT NULL,
            source_stem TEXT NOT NULL, source_sha256 TEXT NOT NULL,
            status TEXT NOT NULL, started_at TEXT NOT NULL,
            completed_at TEXT, error TEXT
        );
        CREATE TABLE extracted_objects (
            run_id TEXT NOT NULL, category TEXT NOT NULL,
            object_name TEXT NOT NULL, payload_json TEXT NOT NULL,
            PRIMARY KEY (run_id, category, object_name)
        );
        CREATE TABLE extraction_warnings (
            warning_id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT NOT NULL,
            category TEXT NOT NULL, message TEXT NOT NULL, created_at TEXT NOT NULL
        );
        INSERT INTO schema_info VALUES ('schema_version', '1');
        INSERT INTO simulation_runs VALUES
            ('run-1', 'a.pr1', 'a.pr2', 'a.pr3', 'a', 'abc123', 'completed',
             '2026-01-01T00:00:00+00:00', '2026-01-01T00:01:00+00:00', NULL);
        """
    )
    connection.execute(
        "INSERT INTO extracted_objects VALUES ('run-1', 'streams', 'S1', ?)",
        (json.dumps(_composition_payload()),),
    )
    connection.commit()
    connection.close()

    initialize_database(database)

    version = query_database(
        database, "SELECT value FROM schema_info WHERE key = 'schema_version'"
    )["rows"][0]["value"]
    assert version == "3"
    assert query_database(database, "SELECT COUNT(*) AS n FROM components")["rows"][0]["n"] == 2
    assert (
        query_database(database, "SELECT COUNT(*) AS n FROM stream_compositions")["rows"][0]["n"]
        == 6
    )
    payload = query_database(
        database, "SELECT payload_json FROM extracted_objects WHERE object_name = 'S1'"
    )["rows"][0]["payload_json"]
    assert "composition" not in json.loads(payload)


def test_multiple_cases_coexist_without_collision(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    for run_id, stem, sha in (("run-a", "CASE_A", "sha-a"), ("run-b", "CASE_B", "sha-b")):
        run = dict(_run(), run_id=run_id, stem=stem, fingerprint_sha256=sha)
        create_run(database, run)
        store_category(database, run_id, "streams", [("S1", _composition_payload())])
        finish_run(database, run_id, "completed")

    runs = list_runs(database)
    assert {row["source_stem"] for row in runs} == {"CASE_A", "CASE_B"}

    per_run = query_database(
        database,
        "SELECT run_id, COUNT(*) AS n FROM stream_compositions GROUP BY run_id ORDER BY run_id",
    )["rows"]
    assert [row["run_id"] for row in per_run] == ["run-a", "run-b"]
    assert all(row["n"] == 6 for row in per_run)

    components = query_database(
        database, "SELECT run_id, COUNT(*) AS n FROM components GROUP BY run_id ORDER BY run_id"
    )["rows"]
    assert [row["n"] for row in components] == [2, 2]


def test_same_stream_name_in_two_cases_stays_distinct(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    for run_id, sha, flow in (("run-a", "sha-a", 1.0), ("run-b", "sha-b", 2.0)):
        run = dict(_run(), run_id=run_id, fingerprint_sha256=sha)
        create_run(database, run)
        store_category(database, run_id, "streams", [("S1", {"flow": flow})])
        finish_run(database, run_id, "completed")

    rows = query_database(
        database,
        "SELECT run_id, payload_json FROM extracted_objects WHERE object_name = 'S1' ORDER BY run_id",
    )["rows"]
    assert [json.loads(row["payload_json"])["flow"] for row in rows] == [1.0, 2.0]


def test_query_allows_pragma_introspection(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    result = query_database(
        database, "SELECT name FROM pragma_table_info('simulation_runs')"
    )

    names = {row["name"] for row in result["rows"]}
    assert {"run_id", "source_sha256", "status"} <= names


def test_query_still_blocks_writes_after_pragma_allowance(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    with pytest.raises(ValueError, match="Only SELECT or WITH"):
        query_database(database, "PRAGMA writable_schema=ON")
    with pytest.raises(ValueError, match="Only SELECT or WITH"):
        query_database(database, "DELETE FROM simulation_runs")


def test_prune_keeps_the_run_with_more_categories(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    older = dict(_run(), run_id="run-old")
    create_run(database, older)
    store_category(database, "run-old", "streams", [("S1", {"v": "old"})])
    store_category(database, "run-old", "columns", [("C1", {"v": "old"})])
    finish_run(database, "run-old", "completed")

    newer = dict(_run(), run_id="run-new")
    create_run(database, newer)
    store_category(database, "run-new", "streams", [("S1", {"v": "new"})])
    finish_run(database, "run-new", "completed")

    removed = prune_runs(database)

    assert removed == {"failed": 0, "duplicate": 1}
    remaining = [row["run_id"] for row in list_runs(database)]
    assert remaining == ["run-old"]
    assert find_reusable_run(database, "abc123", ["streams", "columns"]) == "run-old"


def test_initialize_rejects_a_newer_schema_version(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    connection = sqlite3.connect(database)
    connection.execute(
        "UPDATE schema_info SET value = '99' WHERE key = 'schema_version'"
    )
    connection.commit()
    connection.close()

    with pytest.raises(RuntimeError, match="newer than this build"):
        initialize_database(database)


def test_store_category_refuses_a_finished_run(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)
    create_run(database, _run())
    store_category(database, "run-1", "streams", [("S1", {"v": 1})])
    finish_run(database, "run-1", "completed")

    with pytest.raises(ValueError, match="can only be stored while it is running"):
        store_category(database, "run-1", "streams", [("S1", {"v": 2})])

    # The original row must be untouched.
    rows = query_database(
        database, "SELECT payload_json FROM extracted_objects WHERE object_name = 'S1'"
    )["rows"]
    assert json.loads(rows[0]["payload_json"]) == {"v": 1}


def test_store_category_rejects_unknown_run(tmp_path):
    database = tmp_path / "runs.sqlite3"
    initialize_database(database)

    with pytest.raises(ValueError, match="Unknown run"):
        store_category(database, "nope", "streams", [("S1", {"v": 1})])
