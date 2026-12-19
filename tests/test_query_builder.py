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


def test_stream_property_table_reads_json_from_streams_only():
    """A virtual stream-property table reads from extracted_objects, restricts
    to streams, and exposes nested JSON as filterable columns."""
    sql, params = compile_query(
        {
            "table": "total_stream_properties",
            "fields": ["stream_name", "temperature", "total_mass_rate"],
            "filters": [{"field": "total_mass_rate", "operator": "gt", "value": "100"}],
            "sort": [{"field": "temperature", "direction": "desc"}],
            "limit": 10,
        }
    )

    assert 'FROM "extracted_objects"' in sql
    assert '"extracted_objects"."category" = ?' in sql
    assert (
        "json_extract(\"extracted_objects\".payload_json, "
        "'$.stream.\"Total Stream Properties\".\"Temperature\"') AS \"temperature\""
    ) in sql
    assert (
        "json_extract(\"extracted_objects\".payload_json, "
        "'$.stream.\"Total Stream Properties\".\"Total Mass Rate\"') > ?"
    ) in sql
    # The base stream filter plus the user filter plus the limit.
    assert params == ["streams", 100.0, 10]


def test_vapor_and_liquid_property_tables():
    vapor_sql, vapor_params = compile_query(
        {"table": "vapor_stream_properties", "fields": ["stream_name", "vapor_molar_rate"], "limit": 3}
    )
    assert (
        "'$.stream.\"Vapor Properties\".\"Vapor Molar Rate\"'" in vapor_sql
    )
    assert vapor_params[0] == "streams"

    liquid_sql, _params = compile_query(
        {"table": "liquid_stream_properties", "fields": ["stream_name", "liquid_molar_rate"], "limit": 3}
    )
    assert (
        "'$.stream.\"Liquid Properties\".\"Liquid Molar Rate\"'" in liquid_sql
    )


def test_stream_property_table_rejects_unknown_json_field():
    with pytest.raises(QuerySpecError, match="Unknown field"):
        compile_query(
            {
                "table": "total_stream_properties",
                "fields": ['temperature"; DROP TABLE x--'],
                "limit": 1,
            }
        )


def test_stream_property_aggregate_targets_json_expression():
    sql, params = compile_query(
        {
            "table": "total_stream_properties",
            "fields": ["stream_name"],
            "aggregate": {"function": "avg", "field": "temperature", "alias": "avg_t"},
            "group_by": ["stream_name"],
            "limit": 5,
        }
    )

    assert (
        "AVG(json_extract(\"extracted_objects\".payload_json, "
        "'$.stream.\"Total Stream Properties\".\"Temperature\"')) AS \"avg_t\""
    ) in sql
    assert 'GROUP BY "extracted_objects"."object_name"' in sql
    assert params[0] == "streams"


def test_component_property_table_reads_top_level_json():
    """The full componentsDB metadata is exposed as filterable columns."""
    sql, params = compile_query(
        {
            "table": "component_properties",
            "fields": ["component_name", "molecular_weight", "specific_gravity", "family_name"],
            "filters": [{"field": "molecular_weight", "operator": "gt", "value": "50"}],
            "sort": [{"field": "molecular_weight", "direction": "desc"}],
            "limit": 25,
        }
    )

    assert 'FROM "extracted_objects"' in sql
    assert '"extracted_objects"."category" = ?' in sql
    assert (
        "json_extract(\"extracted_objects\".payload_json, '$.Molecular Weight')"
        " AS \"molecular_weight\""
    ) in sql
    assert (
        "json_extract(\"extracted_objects\".payload_json, '$.Specific Gravity')"
        " AS \"specific_gravity\""
    ) in sql
    assert "json_extract(\"extracted_objects\".payload_json, '$.Family Name')" in sql
    # base stream filter + user filter + limit
    assert params == ["components", 50.0, 25]
