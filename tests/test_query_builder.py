"""Tests for the visual query builder's SQL compiler."""

import pytest

from proii_com_mcp.query_builder import QuerySpecError, catalog, compile_query


def test_compiles_select_with_filter_and_sort():
    sql, params = compile_query(
        {
            "table": "extracted_objects",
            "fields": ["category", "object_name"],
            "filters": [{"field": "category", "operator": "eq", "value": "streams"}],
            "sort": [{"field": "object_name", "direction": "asc"}],
            "limit": 5,
        }
    )

    assert sql == (
        'SELECT "extracted_objects"."category", "extracted_objects"."object_name" '
        'FROM "extracted_objects" '
        'WHERE "extracted_objects"."category" = ? '
        'ORDER BY "extracted_objects"."object_name" ASC LIMIT ?'
    )
    assert params == ["streams", 5]


def test_compiles_aggregate_with_group_by():
    sql, params = compile_query(
        {
            "table": "stream_compositions",
            "fields": ["stream_name"],
            "aggregate": {"function": "count", "field": "component_name", "alias": "n"},
            "group_by": ["stream_name"],
            "limit": 3,
        }
    )

    assert 'COUNT("stream_compositions"."component_name") AS "n"' in sql
    assert 'GROUP BY "stream_compositions"."stream_name"' in sql
    assert params == [3]


def test_contains_operator_wraps_the_value():
    sql, params = compile_query(
        {
            "table": "components",
            "fields": ["component_name"],
            "filters": [{"field": "component_name", "operator": "contains", "value": "BLND"}],
        }
    )

    assert "LIKE ?" in sql
    assert params[0] == "%BLND%"


def test_is_null_operator_takes_no_value():
    sql, params = compile_query(
        {
            "table": "simulation_runs",
            "fields": ["run_id"],
            "filters": [{"field": "error", "operator": "is_null"}],
        }
    )

    assert 'IS NULL' in sql
    assert params == [100]


def test_numeric_filter_is_coerced():
    _sql, params = compile_query(
        {
            "table": "components",
            "fields": ["component_name"],
            "filters": [{"field": "molecular_weight", "operator": "gt", "value": "50"}],
        }
    )

    assert params[0] == 50.0


def test_rejects_unknown_table():
    with pytest.raises(QuerySpecError, match="Unknown table"):
        compile_query({"table": "extracted_objects; DROP TABLE x", "fields": ["category"]})


def test_rejects_unknown_field():
    with pytest.raises(QuerySpecError, match="Unknown field"):
        compile_query(
            {"table": "extracted_objects", "fields": ['category" OR 1=1 --']}
        )


def test_rejects_unknown_operator():
    with pytest.raises(QuerySpecError, match="Unknown operator"):
        compile_query(
            {
                "table": "extracted_objects",
                "fields": ["category"],
                "filters": [{"field": "category", "operator": "drop", "value": "x"}],
            }
        )


def test_rejects_non_numeric_value_for_number_field():
    with pytest.raises(QuerySpecError, match="expects a number"):
        compile_query(
            {
                "table": "components",
                "fields": ["component_name"],
                "filters": [{"field": "molecular_weight", "operator": "gt", "value": "abc"}],
            }
        )


def test_rejects_out_of_range_limit():
    with pytest.raises(QuerySpecError, match="between 1 and 1000"):
        compile_query({"table": "simulation_runs", "fields": ["run_id"], "limit": 5000})


def test_rejects_empty_selection():
    with pytest.raises(QuerySpecError, match="Select at least one field"):
        compile_query({"table": "simulation_runs", "fields": []})


def test_values_are_never_interpolated_into_sql():
    """A quote in a value must stay a bound parameter, not reach the SQL text."""
    sql, params = compile_query(
        {
            "table": "extracted_objects",
            "fields": ["category"],
            "filters": [{"field": "category", "operator": "eq", "value": "x' OR '1'='1"}],
        }
    )

    assert "OR" not in sql
    assert params[0] == "x' OR '1'='1"


def test_catalog_exposes_every_table_with_fields():
    data = catalog()

    names = {table["name"] for table in data["tables"]}
    assert {"simulation_runs", "extracted_objects", "components"} <= names
    for table in data["tables"]:
        assert table["fields"], table["name"]
        for field in table["fields"]:
            assert {"name", "label", "type"} <= set(field)
