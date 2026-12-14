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
    return fields[field]


def _compile_filter(table: str, spec: dict[str, Any], params: list[Any]) -> str:
    field = str(spec.get("field", ""))
    meta = _validate_field(table, field)
    operator = str(spec.get("operator", "eq"))
    if operator not in OPERATORS:
        raise QuerySpecError(f"Unknown operator: {operator}")

    column = f"{_quote(table)}.{_quote(field)}"
    sql_operator = OPERATORS[operator]

    if operator in ("is_null", "not_null"):
        return f"{column} {sql_operator}"

    value = spec.get("value")
    if operator == "contains":
        params.append(f"%{value}%")
        return f"{column} LIKE ?"
    if operator == "starts_with":
        params.append(f"{value}%")
        return f"{column} LIKE ?"

    if meta["type"] == "number":
        try:
            value = float(value)
        except (TypeError, ValueError) as error:
            raise QuerySpecError(f"'{field}' expects a number") from error
    elif meta["type"] == "json":
        raise QuerySpecError(f"'{field}' cannot be filtered directly")

    params.append(value)
    return f"{column} {sql_operator} ?"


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

    params: list[Any] = []
    selected: list[str] = []

    for field in spec.get("fields") or []:
        _validate_field(table, str(field))
        selected.append(f"{_quote(table)}.{_quote(str(field))}")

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
            _validate_field(table, str(target))
            expression = f"{AGGREGATES[function]}({_quote(table)}.{_quote(str(target))})"
        else:
            expression = f"{AGGREGATES[function]}(*)"
        selected.append(f"{expression} AS {_quote(alias)}")

    if not selected:
        raise QuerySpecError("Select at least one field")

    sql = f"SELECT {', '.join(selected)} FROM {_quote(table)}"

    filters = spec.get("filters") or []
    if filters:
        clauses = [_compile_filter(table, item, params) for item in filters]
        sql += " WHERE " + " AND ".join(clauses)

    group_by = spec.get("group_by") or []
    if group_by:
        for field in group_by:
            _validate_field(table, str(field))
        sql += " GROUP BY " + ", ".join(
            f"{_quote(table)}.{_quote(str(field))}" for field in group_by
        )

    sort = spec.get("sort") or []
    if sort:
        order = []
        for item in sort:
            field = str(item.get("field", ""))
            _validate_field(table, field)
            direction = "DESC" if str(item.get("direction", "asc")).lower() == "desc" else "ASC"
            order.append(f"{_quote(table)}.{_quote(field)} {direction}")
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
