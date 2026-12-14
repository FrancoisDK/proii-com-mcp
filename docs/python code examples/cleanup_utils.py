from typing import Any


def cleanup_excel_com(excel_app: Any) -> None:
    """Clean up Excel COM resources by quitting the app if present."""
    if excel_app:
        try:
            excel_app.Quit()
        except Exception:
            pass
