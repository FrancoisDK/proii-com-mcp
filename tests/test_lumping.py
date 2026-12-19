"""Tests for stream composition lumping."""


import pytest

from proii_com_mcp.database import create_run, initialize_database, store_category
from proii_com_mcp.lumping import (
    CUT_PRESETS,
    Lump,
    LumpingError,
    lump_stream,
    lump_stream_from_db,
    resolve_lumps,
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


def _seed(database):
    """Seed a database with components and a stream composition.

    Components (NBP in kelvin, carbon number, databank):
      - H2:  pure, NBP 20 K, carbon 0
      - C3:  pure, NBP 231 K, carbon 3
      - PSEUDO-50:  assay, NBP 323 K (50 C), carbon 5
      - PSEUDO-150: assay, NBP 423 K (150 C), carbon 8
      - PSEUDO-250: assay, NBP 523 K (250 C), carbon 12
    """
    initialize_database(database)
    create_run(database, _run())
    store_category(
        database,
        "run-1",
        "components",
        [
            ("H2", {"Component Name": "H2", "Databank": "Library", "Normal Boiling Point": 20.0, "Carbon Number": 0.0}),
            ("C3", {"Component Name": "C3", "Databank": "Library", "Normal Boiling Point": 231.0, "Carbon Number": 3.0}),
            ("PSEUDO-50", {"Component Name": "PSEUDO-50", "Databank": "Assay Pseudocomponent", "Normal Boiling Point": 323.0, "Carbon Number": 5.0}),
            ("PSEUDO-150", {"Component Name": "PSEUDO-150", "Databank": "Assay Pseudocomponent", "Normal Boiling Point": 423.0, "Carbon Number": 8.0}),
            ("PSEUDO-250", {"Component Name": "PSEUDO-250", "Databank": "Assay Pseudocomponent", "Normal Boiling Point": 523.0, "Carbon Number": 12.0}),
        ],
    )
    # Total composition, mol%: H2 10, C3 20, PSEUDO-50 30, PSEUDO-150 25, PSEUDO-250 15
    store_category(
        database,
        "run-1",
        "streams",
        [
            (
                "S1",
                {
                    "stream": {"General Data": {"Stream Name": "S1"}},
                    "composition": {
                        "Total Composition": {
                            "mol%": {
                                "PII Component Names": ["H2", "C3", "PSEUDO-50", "PSEUDO-150", "PSEUDO-250"],
                                "SimSciLib Component Names": ["H2", "C3", "PSEUDO-50", "PSEUDO-150", "PSEUDO-250"],
                                "Component MW": [2.0, 44.0, 72.0, 114.0, 170.0],
                                "Carbon Number": [0.0, 3.0, 5.0, 8.0, 12.0],
                                "Composition Percentages": [10.0, 20.0, 30.0, 25.0, 15.0],
                            }
                        }
                    },
                },
            )
        ],
    )


def test_lump_by_nbp_pseudos_only(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)

    result = lump_stream(
        database,
        "run-1",
        "S1",
        [
            Lump("naphtha", nbp_c=(30, 120)),
            Lump("kerosene", nbp_c=(120, 200)),
        ],
        selection="pseudos",
        phases=("Total Composition",),
        bases=("mol%",),
    )

    total = result["phases"]["Total Composition"]["mol%"]
    assert total["naphtha"]["fraction"] == 30.0  # PSEUDO-50
    assert total["naphtha"]["components"] == ["PSEUDO-50"]
    assert total["kerosene"]["fraction"] == 25.0  # PSEUDO-150
    assert total["kerosene"]["components"] == ["PSEUDO-150"]
    # PSEUDO-250 (250 C) is outside both ranges; pure components excluded.
    assert total["unassigned"]["fraction"] == 15.0
    assert total["unassigned"]["components"] == ["PSEUDO-250"]


def test_lump_by_nbp_all_components(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)

    result = lump_stream(
        database,
        "run-1",
        "S1",
        [Lump("light", nbp_c=(-50, 100))],
        selection="all",
        phases=("Total Composition",),
        bases=("mol%",),
    )

    total = result["phases"]["Total Composition"]["mol%"]
    # H2 (20 K = -253 C) is below -50; C3 (231 K = -42 C) and PSEUDO-50 (50 C) are in.
    assert total["light"]["fraction"] == 50.0
    assert total["light"]["components"] == ["C3", "PSEUDO-50"]


def test_lump_by_carbon_number(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)

    result = lump_stream(
        database,
        "run-1",
        "S1",
        [Lump("c5_c8", carbon=(5, 8))],
        selection="all",
        phases=("Total Composition",),
        bases=("mol%",),
    )

    total = result["phases"]["Total Composition"]["mol%"]
    assert total["c5_c8"]["fraction"] == 55.0  # PSEUDO-50 (5) + PSEUDO-150 (8)
    assert total["c5_c8"]["components"] == ["PSEUDO-150", "PSEUDO-50"]


def test_lump_rejects_invalid_lump():
    with pytest.raises(LumpingError, match="exactly one"):
        Lump("bad", nbp_c=(1, 2), carbon=(1, 2))
    with pytest.raises(LumpingError, match="lower > upper"):
        Lump("bad", nbp_c=(200, 100))


def test_lump_rejects_unknown_selection(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)
    with pytest.raises(LumpingError, match="Unknown selection"):
        lump_stream(
            database, "run-1", "S1", [Lump("x", nbp_c=(0, 100))], selection="bogus"
        )


def test_lump_stream_from_db_wrapper(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)

    result = lump_stream_from_db(
        "run-1",
        "S1",
        [{"name": "naphtha", "nbp_c": [30, 120]}],
        selection="pseudos",
        phases=("Total Composition",),
        bases=("mol%",),
        database_path=database,
    )
    assert result["phases"]["Total Composition"]["mol%"]["naphtha"]["fraction"] == 30.0


def test_presets_define_standard_cuts():
    assert "refinery" in CUT_PRESETS
    assert "crude_assay" in CUT_PRESETS
    names = [name for name, _ in CUT_PRESETS["refinery"]]
    assert "naphtha" in " ".join(names)
    assert "kerosene" in names
    assert "diesel" in names


def test_lump_with_preset(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)

    result = lump_stream_from_db(
        "run-1",
        "S1",
        preset="crude_assay",
        selection="pseudos",
        phases=("Total Composition",),
        bases=("mol%",),
        database_path=database,
    )
    total = result["phases"]["Total Composition"]["mol%"]
    # crude_assay: naphtha (30-150 C) holds PSEUDO-50 (50 C) and PSEUDO-150
    # (150 C); kerosene (150-250 C) holds PSEUDO-250 (250 C).
    assert total["naphtha"]["fraction"] == 55.0
    assert total["kerosene"]["fraction"] == 15.0
    assert total["diesel"]["fraction"] == 0.0


def test_lump_requires_lumps_or_preset(tmp_path):
    database = tmp_path / "runs.sqlite3"
    _seed(database)
    with pytest.raises(LumpingError, match="at least one lump or a preset"):
        lump_stream_from_db(
            "run-1", "S1", database_path=database
        )


def test_resolve_lumps_combines_preset_and_explicit():
    lumps = resolve_lumps([{"name": "custom", "nbp_c": [1, 2]}], preset="light_ends")
    names = [lump.name for lump in lumps]
    assert names == ["fuel_gas", "light_naphtha", "heavy_naphtha", "custom"]