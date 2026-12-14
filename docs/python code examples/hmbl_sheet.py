from copy import copy
from pathlib import Path

from openpyxl import load_workbook


TEMPLATE_WORKBOOK = Path(__file__).with_name("HMB Template.xlsx")
TEMPLATE_SHEET_NAME = "HMBL"


def _copy_sheet_contents(source_ws, target_ws):
    """Copy values, formulas, formatting, dimensions, and validations between worksheets."""
    def _try_set(attr_name, value):
        try:
            setattr(target_ws, attr_name, value)
        except Exception:
            pass

    for row in source_ws.iter_rows():
        for source_cell in row:
            target_cell = target_ws.cell(row=source_cell.row, column=source_cell.column)
            target_cell.value = source_cell.value

            if source_cell.has_style:
                target_cell.font = copy(source_cell.font)
                target_cell.fill = copy(source_cell.fill)
                target_cell.border = copy(source_cell.border)
                target_cell.alignment = copy(source_cell.alignment)
                target_cell.number_format = source_cell.number_format
                target_cell.protection = copy(source_cell.protection)

    for column_letter, dimension in source_ws.column_dimensions.items():
        target_dimension = target_ws.column_dimensions[column_letter]
        target_dimension.width = dimension.width
        target_dimension.hidden = dimension.hidden
        target_dimension.bestFit = dimension.bestFit
        target_dimension.outlineLevel = dimension.outlineLevel

    for row_idx, dimension in source_ws.row_dimensions.items():
        target_dimension = target_ws.row_dimensions[row_idx]
        target_dimension.height = dimension.height
        target_dimension.hidden = dimension.hidden
        target_dimension.outlineLevel = dimension.outlineLevel

    for merged_range in source_ws.merged_cells.ranges:
        target_ws.merge_cells(str(merged_range))

    if source_ws.data_validations is not None:
        for validation in source_ws.data_validations.dataValidation:
            copied_validation = copy(validation)
            target_ws.add_data_validation(copied_validation)

    if hasattr(source_ws, "freeze_panes"):
        _try_set("freeze_panes", source_ws.freeze_panes)
    if hasattr(source_ws, "print_options"):
        _try_set("print_options", copy(source_ws.print_options))
    if hasattr(source_ws, "page_margins"):
        _try_set("page_margins", copy(source_ws.page_margins))
    if hasattr(source_ws, "page_setup"):
        _try_set("page_setup", copy(source_ws.page_setup))
    if hasattr(source_ws, "sheet_properties"):
        _try_set("sheet_properties", copy(source_ws.sheet_properties))
    if hasattr(source_ws, "sheet_state"):
        _try_set("sheet_state", source_ws.sheet_state)
    if hasattr(source_ws, "auto_filter"):
        _try_set("auto_filter", copy(source_ws.auto_filter))
    if hasattr(source_ws, "print_area"):
        _try_set("print_area", source_ws.print_area)
    if hasattr(source_ws, "print_title_cols"):
        _try_set("print_title_cols", source_ws.print_title_cols)
    if hasattr(source_ws, "print_title_rows"):
        _try_set("print_title_rows", source_ws.print_title_rows)


def write_hmbl_template(workbook, sheet_name: str = "HMBL", stream_columns: int = 24, component_rows: int = 20):
    """Create or replace the HMBL worksheet from the maintained Excel template workbook.

    The stream_columns/component_rows parameters are retained for API compatibility,
    but the authoritative layout now comes from HMB Template.xlsx.
    """
    del stream_columns
    del component_rows

    if not TEMPLATE_WORKBOOK.exists():
        raise FileNotFoundError(f"HMB template workbook not found: {TEMPLATE_WORKBOOK}")

    template_wb = load_workbook(TEMPLATE_WORKBOOK)
    if TEMPLATE_SHEET_NAME not in template_wb.sheetnames:
        raise KeyError(f"Template sheet '{TEMPLATE_SHEET_NAME}' not found in {TEMPLATE_WORKBOOK.name}")

    if sheet_name in workbook.sheetnames:
        del workbook[sheet_name]

    source_ws = template_wb[TEMPLATE_SHEET_NAME]
    target_ws = workbook.create_sheet(sheet_name)
    _copy_sheet_contents(source_ws, target_ws)
    return target_ws