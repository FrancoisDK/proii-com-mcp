"""Compile a structured query specification into safe SQL.

The visual query builder never sends SQL from the browser. It sends a structured
spec (table, fields, filters, sort, limit) and this module compiles it, quoting
every identifier against a fixed catalog and binding every value as a parameter.
That keeps the builder free of injection risk while still producing ordinary
SQL that the existing read-only query path can execute.
"""

from __future__ import annotations

from typing import Any

# The catalog is the single source of truth for what the builder may reference.
# Anything not listed here cannot be selected, filtered, or sorted on.
#
# A table may declare a ``source_table`` (the physical SQL table used in FROM,
# which differs from the virtual name when fields are pulled out of a JSON
# payload) and ``base_filters`` (fixed equality predicates applied to that
# source, e.g. restricting stream-property rows to category = 'streams').
# A field may carry a ``column`` override (physical column name) and/or a
# ``json_path`` (compiled to json_extract() against the source payload).
FIELD_CATALOG: dict[str, dict[str, Any]] = {
    "simulation_runs": {
        "label": "Runs",
        "description": "One row per extraction run.",
        "fields": {
            "run_id": {"label": "Run ID", "type": "text"},
            "source_stem": {"label": "Case", "type": "text"},
            "status": {"label": "Status", "type": "badge"},
            "source_sha256": {"label": "Fingerprint", "type": "text"},
            "started_at": {"label": "Started", "type": "datetime"},
            "completed_at": {"label": "Completed", "type": "datetime"},
            "error": {"label": "Error", "type": "text"},
        },
    },
    "extracted_objects": {
        "label": "Objects",
        "description": "Extracted streams, columns, pumps, and so on.",
        "fields": {
            "run_id": {"label": "Run ID", "type": "text"},
            "category": {"label": "Category", "type": "badge"},
            "object_name": {"label": "Object", "type": "text"},
            "payload_json": {"label": "Payload", "type": "json"},
        },
    },
        # Stream property tables. Each one is a virtual view over the stream rows
        # of extracted_objects, exposing the nested Total/Vapor/Liquid property
        # dictionaries as flat, filterable and sortable columns. The field names
        # and labels mirror the property names produced by the python stream
        # extractor (docs/python code examples/stream.py).
        "stream_properties": {
            "label": "Stream Properties",
            "description": "Total, vapor and liquid stream properties.",
            "source_table": "extracted_objects",
            "base_filters": [{"field": "category", "operator": "eq", "value": "streams"}],
            "fields": {
                "run_id": {"label": "Run ID", "type": "text", "column": "run_id"},
                "stream_name": {"label": "Stream", "type": "text", "column": "object_name"},
                "phase": {"label": "Phase", "type": "badge"},
                "property": {"label": "Property", "type": "text"},
                "value": {"label": "Value", "type": "number"},
            },
        },
        "total_stream_properties": {
            "label": "Total Stream Properties",
            "description": "Stream-level properties of the total stream.",
            "source_table": "extracted_objects",
            "base_filters": [{"field": "category", "operator": "eq", "value": "streams"}],
            "fields": {
                "run_id": {"label": "Run ID", "type": "text", "column": "run_id"},
                "stream_name": {"label": "Stream", "type": "text", "column": "object_name"},
                "temperature": {"label": "Temperature", "type": "number", "json_path": '$.stream."Total Stream Properties"."Temperature"'},
                "pressure": {"label": "Pressure", "type": "number", "json_path": '$.stream."Total Stream Properties"."Pressure"'},
                "total_molar_rate": {"label": "Total Molar Rate", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Molar Rate"'},
                "total_mass_rate": {"label": "Total Mass Rate", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Mass Rate"'},
                "total_std_liquid_rate": {"label": "Total Standard Liquid Rate", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Standard Liquid Rate"'},
                "total_molecular_weight": {"label": "Total Molecular Weight", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Molecular Weight"'},
                "total_actual_density": {"label": "Total Actual Density", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Actual Density"'},
                "total_std_liquid_density": {"label": "Total Standard Liquid Density", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Standard Liquid Density"'},
                "total_std_liquid_sg": {"label": "Total Standard Liquid Specific Gravity", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Standard Liquid Specific Gravity"'},
                "total_std_api_gravity": {"label": "Total Standard API Gravity", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Standard API Gravity"'},
                "total_uop_k": {"label": "Total UOP K Value", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total UOP K Value"'},
                "total_enthalpy": {"label": "Total Enthalpy", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Enthalpy"'},
                "total_specific_enthalpy": {"label": "Total Specific Enthalpy", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Specific Enthalpy"'},
                "total_entropy": {"label": "Total Entropy", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Entropy"'},
                "total_specific_entropy": {"label": "Total Specific Entropy", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Specific Entropy"'},
                "vapor_molar_fraction": {"label": "Vapor Molar Fraction", "type": "number", "json_path": '$.stream."Total Stream Properties"."Vapor Molar Fraction"'},
                "liquid_molar_fraction": {"label": "Liquid Molar Fraction", "type": "number", "json_path": '$.stream."Total Stream Properties"."Liquid Molar Fraction"'},
                "vapor_weight_fraction": {"label": "Vapor Weight Fraction", "type": "number", "json_path": '$.stream."Total Stream Properties"."Vapor Weight Fraction"'},
                "liquid_weight_fraction": {"label": "Liquid Weight Fraction", "type": "number", "json_path": '$.stream."Total Stream Properties"."Liquid Weight Fraction"'},
                "total_critical_temperature": {"label": "Total Critical Temperature", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Critical Temperature"'},
                "total_critical_pressure": {"label": "Total Critical Pressure", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Critical Pressure"'},
                "total_reduced_temperature": {"label": "Total Reduced Temperature", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Reduced Temperature"'},
                "total_reduced_pressure": {"label": "Total Reduced Pressure", "type": "number", "json_path": '$.stream."Total Stream Properties"."Total Reduced Pressure"'},
                "gross_heating_value": {"label": "Gross Heating Value", "type": "number", "json_path": '$.stream."Total Stream Properties"."Gross Heating Value"'},
                "lower_heating_value": {"label": "Lower Heating Value", "type": "number", "json_path": '$.stream."Total Stream Properties"."Lower Heating Value"'},
                "kinematic_viscosity_50c": {"label": "Kinematic Viscosity at 50°C", "type": "number", "json_path": '$.stream."Total Stream Properties"."Kinematic Viscosity at 50°C"'},
                "kinematic_viscosity_100c": {"label": "Kinematic Viscosity at 100°C", "type": "number", "json_path": '$.stream."Total Stream Properties"."Kinematic Viscosity at 100°C"'},
                "dew_point_temperature": {"label": "Dew Point Temperature @ Stream P", "type": "number", "json_path": '$.stream."Total Stream Properties"."Dew Point Temperature @ Stream P"'},
                "boiling_point_temperature": {"label": "Boiling Point Temperature @ Stream P", "type": "number", "json_path": '$.stream."Total Stream Properties"."Boiling Point Temperature @ Stream P"'},
                "dew_point_pressure": {"label": "Dew Point Pressure @ Stream T", "type": "number", "json_path": '$.stream."Total Stream Properties"."Dew Point Pressure @ Stream T"'},
                "flash_vaporization_pressure": {"label": "Flash Vaporization Pressure", "type": "number", "json_path": '$.stream."Total Stream Properties"."Flash Vaporization Pressure"'},
            },
        },
        "vapor_stream_properties": {
            "label": "Vapor Stream Properties",
            "description": "Stream properties of the vapor phase.",
            "source_table": "extracted_objects",
            "base_filters": [{"field": "category", "operator": "eq", "value": "streams"}],
            "fields": {
                "run_id": {"label": "Run ID", "type": "text", "column": "run_id"},
                "stream_name": {"label": "Stream", "type": "text", "column": "object_name"},
                "vapor_molar_rate": {"label": "Vapor Molar Rate", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Molar Rate"'},
                "vapor_mass_rate": {"label": "Vapor Mass Rate", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Mass Rate"'},
                "vapor_actual_volume_rate": {"label": "Vapor Actual Volume Rate", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Actual Volume Rate"'},
                "vapor_molecular_weight": {"label": "Vapor Molecular Weight", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Molecular Weight"'},
                "vapor_actual_density": {"label": "Vapor Actual Density", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Actual Density"'},
                "vapor_std_sg": {"label": "Vapor Standard Specific Gravity", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Standard Specific Gravity"'},
                "vapor_total_enthalpy": {"label": "Vapor Total Enthalpy", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Total Enthalpy"'},
                "vapor_specific_enthalpy": {"label": "Vapor Specific Enthalpy", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Specific Enthalpy"'},
                "vapor_total_entropy": {"label": "Vapor Total Entropy", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Total Entropy"'},
                "vapor_specific_entropy": {"label": "Vapor Specific Entropy", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Specific Entropy"'},
                "vapor_heat_capacity": {"label": "Vapor Heat Capacity", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Heat Capacity"'},
                "vapor_viscosity": {"label": "Vapor Viscosity", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Viscosity"'},
                "vapor_thermal_conductivity": {"label": "Vapor Thermal Conductivity", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Thermal Conductivity"'},
                "vapor_z_from_density": {"label": "Vapor Z (from density)", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Z (from density)"'},
                "vapor_z_from_k": {"label": "Vapor Z (from K)", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Z (from K)"'},
                "vapor_cp_cv_ratio": {"label": "Vapor CP/CV Ratio", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor CP/CV Ratio"'},
                "vapor_critical_temperature": {"label": "Vapor Critical Temperature", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Critical Temperature"'},
                "vapor_critical_pressure": {"label": "Vapor Critical Pressure", "type": "number", "json_path": '$.stream."Vapor Properties"."Vapor Critical Pressure"'},
            },
        },
        "liquid_stream_properties": {
            "label": "Liquid Stream Properties",
            "description": "Stream properties of the liquid phase.",
            "source_table": "extracted_objects",
            "base_filters": [{"field": "category", "operator": "eq", "value": "streams"}],
            "fields": {
                "run_id": {"label": "Run ID", "type": "text", "column": "run_id"},
                "stream_name": {"label": "Stream", "type": "text", "column": "object_name"},
                "liquid_molar_rate": {"label": "Liquid Molar Rate", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Molar Rate"'},
                "liquid_mass_rate": {"label": "Liquid Mass Rate", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Mass Rate"'},
                "liquid_actual_volume_rate": {"label": "Liquid Actual Volume Rate", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Actual Volume Rate"'},
                "liquid_molecular_weight": {"label": "Liquid Molecular Weight", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Molecular Weight"'},
                "liquid_std_sg": {"label": "Liquid Standard Specific Gravity", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Standard Specific Gravity"'},
                "liquid_std_density": {"label": "Liquid Standard Density", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Standard Density"'},
                "liquid_std_api": {"label": "Liquid Standard API", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Standard API"'},
                "liquid_actual_density": {"label": "Liquid Actual Density", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Actual Density"'},
                "liquid_total_enthalpy": {"label": "Liquid Total Enthalpy", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Total Enthalpy"'},
                "liquid_specific_enthalpy": {"label": "Liquid Specific Enthalpy", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Specific Enthalpy"'},
                "liquid_total_entropy": {"label": "Liquid Total Entropy", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Total Entropy"'},
                "liquid_specific_entropy": {"label": "Liquid Specific Entropy", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Specific Entropy"'},
                "liquid_heat_capacity": {"label": "Liquid Heat Capacity", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Heat Capacity"'},
                "liquid_viscosity": {"label": "Liquid Viscosity", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Viscosity"'},
                "liquid_thermal_conductivity": {"label": "Liquid Thermal Conductivity", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Thermal Conductivity"'},
                "liquid_z_from_density": {"label": "Liquid Z (from density)", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Z (from density)"'},
                "liquid_std_volume_rate": {"label": "Liquid Standard Volume Rate", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Standard Volume Rate"'},
                "liquid_surface_tension": {"label": "Liquid Surface Tension", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Surface Tension"'},
                "liquid_critical_temperature": {"label": "Liquid Critical Temperature", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Critical Temperature"'},
                "liquid_critical_pressure": {"label": "Liquid Critical Pressure", "type": "number", "json_path": '$.stream."Liquid Properties"."Liquid Critical Pressure"'},
            },
        },
    "components": {
        "label": "Components",
        "description": "Component metadata, one row per run and component.",
        "fields": {
            "run_id": {"label": "Run ID", "type": "text"},
            "component_name": {"label": "Component", "type": "text"},
            "simsci_name": {"label": "SimSci Name", "type": "text"},
            "molecular_weight": {"label": "MW", "type": "number"},
            "carbon_number": {"label": "Carbon No.", "type": "number"},
        },
    },
    # Full component metadata from the componentsDB extractor. Each component is
    # stored as one extracted_objects row (category = 'components') whose payload
    # holds the properties at top level, so json_path points straight at them.
    "component_properties": {
        "label": "Component Properties",
        "description": "Full component metadata, one row per run and component.",
        "source_table": "extracted_objects",
        "base_filters": [{"field": "category", "operator": "eq", "value": "components"}],
        "fields": {
            "run_id": {"label": "Run ID", "type": "text", "column": "run_id"},
            "component_name": {"label": "Component", "type": "text", "column": "object_name"},
            "databank": {"label": "Databank", "type": "text", "json_path": '$.Databank'},
            "phase": {"label": "Phase", "type": "badge", "json_path": '$.Phase'},
            "molecular_weight": {"label": "Molecular Weight", "type": "number", "json_path": '$.Molecular Weight'},
            "specific_gravity": {"label": "Specific Gravity", "type": "number", "json_path": '$.Specific Gravity'},
            "normal_boiling_point": {"label": "Normal Boiling Point", "type": "number", "json_path": '$.Normal Boiling Point'},
            "critical_temperature": {"label": "Critical Temperature", "type": "number", "json_path": '$.Critical Temperature'},
            "critical_pressure": {"label": "Critical Pressure", "type": "number", "json_path": '$.Critical Pressure'},
            "watson_k": {"label": "Watson K", "type": "number", "json_path": '$.Watson K'},
            "carbon_number": {"label": "Carbon Number", "type": "number", "json_path": '$.Carbon Number'},
            "hydrogen_deficiency": {"label": "Hydrogen Deficiency", "type": "number", "json_path": '$.Hydrogen Deficiency'},
            "component_type": {"label": "Component Type", "type": "number", "json_path": '$.Component Type'},
            "family_name": {"label": "Family Name", "type": "text", "json_path": '$.Family Name'},
            "library_number": {"label": "Library Number", "type": "number", "json_path": '$.Library Number'},
        },
    },
    "stream_compositions": {
        "label": "Compositions",
        "description": "Stream composition percentages by phase and basis.",
        "fields": {
            "run_id": {"label": "Run ID", "type": "text"},
            "stream_name": {"label": "Stream", "type": "text"},
            "phase": {"label": "Phase", "type": "badge"},
            "basis": {"label": "Basis", "type": "badge"},
            "component_name": {"label": "Component", "type": "text"},
            "percentage": {"label": "Percent", "type": "number"},
        },
    },
    "extraction_warnings": {
        "label": "Warnings",
        "description": "Non-fatal problems recorded during extraction.",
        "fields": {
            "run_id": {"label": "Run ID", "type": "text"},
            "category": {"label": "Category", "type": "badge"},
            "message": {"label": "Message", "type": "text"},
            "created_at": {"label": "Created", "type": "datetime"},
        },
    },
}

# Fields that may be used to join a table back to its run.
JOIN_FIELDS = ("run_id",)

OPERATORS = {
    "eq": "=",
    "ne": "!=",
    "gt": ">",
    "gte": ">=",
    "lt": "<",
    "lte": "<=",
    "contains": "LIKE",
    "starts_with": "LIKE",
    "is_null": "IS NULL",
    "not_null": "IS NOT NULL",
}

AGGREGATES = {
    "count": "COUNT",
    "sum": "SUM",
    "avg": "AVG",
    "min": "MIN",
    "max": "MAX",
}


class QuerySpecError(ValueError):
    """Raised when a query specification references something not allowed."""


def _quote(identifier: str) -> str:
    """Quote an identifier that has already been validated against the catalog."""
    return '"' + identifier.replace('"', '""') + '"'


def _validate_field(table: str, field: str) -> dict[str, Any]:
    if table not in FIELD_CATALOG:
        raise QuerySpecError(f"Unknown table: {table}")
    fields = FIELD_CATALOG[table]["fields"]
    if field not in fields:
        raise QuerySpecError(f"Unknown field '{field}' on table '{table}'")
    meta = dict(fields[field])
    meta["name"] = field
    return meta


def _source_table(table: str) -> str:
    """The physical table the FROM clause reads for a virtual catalog table."""
    return str(FIELD_CATALOG[table].get("source_table") or table)


def _expression(table: str, field_meta: dict[str, Any], alias: bool = False) -> str:
    """Build the SELECT expression for a field.

    Real columns become ``"table"."column"``; JSON-backed fields become
    ``json_extract("source"."payload_json", '<json_path>')``. When ``alias`` is
    set the expression is wrapped ``(<expr>) AS "name"``, using the catalog
    field name so the result column carries a stable, readable label.
    """
    json_path = field_meta.get("json_path")
    column = field_meta.get("column") or field_meta.get("name")
    if json_path:
        expression = (
            f"json_extract({_quote(_source_table(table))}.payload_json, {json_path!r})"
        )
    else:
        expression = f"{_quote(_source_table(table))}.{_quote(str(column))}"
    # Only JSON-backed expressions need an alias so the result column carries a
    # stable, readable label; plain columns already have their column name.
    if alias and json_path:
        return f"{expression} AS {_quote(str(field_meta['name']))}"
    return expression


def _base_filter_clauses(table: str, params: list[Any]) -> list[str]:
    """Compile the fixed base_filters declared for a virtual table.

    The predicates reference columns of the underlying source table (e.g.
    ``category`` on extracted_objects), so they compile against ``source_table``
    rather than the virtual table name.
    """
    clauses = []
    source = _source_table(table)
    for item in FIELD_CATALOG.get(table, {}).get("base_filters") or []:
        clauses.append(_compile_filter(source, item, params))
    return clauses


def _compile_filter(table: str, spec: dict[str, Any], params: list[Any]) -> str:
    field = str(spec.get("field", ""))
    meta = _validate_field(table, field)
    operator = str(spec.get("operator", "eq"))
    if operator not in OPERATORS:
        raise QuerySpecError(f"Unknown operator: {operator}")

    expression = _expression(table, meta)
    sql_operator = OPERATORS[operator]

    if operator in ("is_null", "not_null"):
        return f"{expression} {sql_operator}"

    value = spec.get("value")
    if operator == "contains":
        params.append(f"%{value}%")
        return f"{expression} LIKE ?"
    if operator == "starts_with":
        params.append(f"{value}%")
        return f"{expression} LIKE ?"

    if meta["type"] == "number":
        try:
            value = float(value)
        except (TypeError, ValueError) as error:
            raise QuerySpecError(f"'{field}' expects a number") from error
    elif meta["type"] == "json":
        raise QuerySpecError(f"'{field}' cannot be filtered directly")

    params.append(value)
    return f"{expression} {sql_operator} ?"


def compile_query(spec: dict[str, Any]) -> tuple[str, list[Any]]:
    """Compile a builder specification into ``(sql, parameters)``.

    The specification shape is::

        {
          "table": "extracted_objects",
          "fields": ["category", "object_name"],
          "aggregate": {"function": "count", "field": "object_name", "alias": "n"},
          "group_by": ["category"],
          "filters": [{"field": "category", "operator": "eq", "value": "streams"}],
          "sort": [{"field": "object_name", "direction": "asc"}],
          "limit": 100
        }
    """
    table = str(spec.get("table", ""))
    if table not in FIELD_CATALOG:
        raise QuerySpecError(f"Unknown table: {table}")

    source = _source_table(table)
    params: list[Any] = []
    selected: list[str] = []

    for field in spec.get("fields") or []:
        meta = _validate_field(table, str(field))
        selected.append(_expression(table, meta, alias=True))

    aggregate = spec.get("aggregate")
    if aggregate:
        function = str(aggregate.get("function", "")).lower()
        if function not in AGGREGATES:
            raise QuerySpecError(f"Unknown aggregate: {function}")
        alias = str(aggregate.get("alias") or f"{function}_value")
        if not alias.replace("_", "").isalnum():
            raise QuerySpecError("Aggregate alias must be alphanumeric")
        target = aggregate.get("field")
        if target:
            target_meta = _validate_field(table, str(target))
            expression = f"{AGGREGATES[function]}({_expression(table, target_meta)})"
        else:
            expression = f"{AGGREGATES[function]}(*)"
        selected.append(f"{expression} AS {_quote(alias)}")

    if not selected:
        raise QuerySpecError("Select at least one field")

    sql = f"SELECT {', '.join(selected)} FROM {_quote(source)}"

    filters = spec.get("filters") or []
    clauses = list(_base_filter_clauses(table, params))
    clauses.extend(_compile_filter(table, item, params) for item in filters)
    if clauses:
        sql += " WHERE " + " AND ".join(clauses)

    group_by = spec.get("group_by") or []
    if group_by:
        group_exprs = []
        for field in group_by:
            group_exprs.append(_expression(table, _validate_field(table, str(field))))
        sql += " GROUP BY " + ", ".join(group_exprs)

    sort = spec.get("sort") or []
    if sort:
        order = []
        for item in sort:
            field = str(item.get("field", ""))
            sort_meta = _validate_field(table, field)
            direction = "DESC" if str(item.get("direction", "asc")).lower() == "desc" else "ASC"
            order.append(f"{_expression(table, sort_meta)} {direction}")
        sql += " ORDER BY " + ", ".join(order)

    limit = spec.get("limit", 100)
    try:
        limit = int(limit)
    except (TypeError, ValueError) as error:
        raise QuerySpecError("limit must be an integer") from error
    if not 1 <= limit <= 1000:
        raise QuerySpecError("limit must be between 1 and 1000")
    sql += " LIMIT ?"
    params.append(limit)

    return sql, params


def catalog() -> dict[str, Any]:
    """Return the field catalog for the builder UI."""
    return {
        "tables": [
            {
                "name": name,
                "label": meta["label"],
                "description": meta["description"],
                "fields": [
                    {"name": field, "label": info["label"], "type": info["type"]}
                    for field, info in meta["fields"].items()
                ],
            }
            for name, meta in FIELD_CATALOG.items()
        ],
        "operators": [
            {"name": "eq", "label": "equals", "types": ["text", "number", "badge", "datetime"]},
            {"name": "ne", "label": "not equals", "types": ["text", "number", "badge", "datetime"]},
            {"name": "contains", "label": "contains", "types": ["text"]},
            {"name": "starts_with", "label": "starts with", "types": ["text"]},
            {"name": "gt", "label": "greater than", "types": ["number", "datetime"]},
            {"name": "gte", "label": "at least", "types": ["number", "datetime"]},
            {"name": "lt", "label": "less than", "types": ["number", "datetime"]},
            {"name": "lte", "label": "at most", "types": ["number", "datetime"]},
            {"name": "is_null", "label": "is empty", "types": ["text", "number", "badge", "datetime"]},
            {"name": "not_null", "label": "is not empty", "types": ["text", "number", "badge", "datetime"]},
        ],
        "aggregates": [
            {"name": "count", "label": "Count"},
            {"name": "sum", "label": "Sum"},
            {"name": "avg", "label": "Average"},
            {"name": "min", "label": "Minimum"},
            {"name": "max", "label": "Maximum"},
        ],
    }
