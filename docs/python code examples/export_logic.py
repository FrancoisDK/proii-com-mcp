import os


def normalize_batch_workbook_path(path_text: str, mode: str = "auto") -> str:
    """Normalize a batch workbook path for the selected export mode."""
    path_norm = os.path.normpath(path_text)
    base, ext = os.path.splitext(path_norm)
    ext_lower = ext.lower()

    if mode == "xlsx":
        return base + ".xlsx"
    if mode == "xlsm":
        return base + ".xlsm"
    if ext_lower in (".xlsx", ".xlsm"):
        return path_norm
    return path_norm + ".xlsx"
