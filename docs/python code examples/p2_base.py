import re
from typing import Any, Optional


class P2Base:
    """Shared helpers for PRO/II extraction classes."""

    def __init__(self, P2DB: Any, log_callback: Optional[object] = None) -> None:
        self.P2DB = P2DB
        self.log_callback = log_callback
        sim_name = self._get_simname_from_p2db()
        # Keep both naming styles for backward compatibility.
        self.SimName = sim_name
        self.simname = sim_name

    def log(self, message: str) -> None:
        if self.log_callback:
            self.log_callback(message)
        else:
            print(message)

    def _get_simname_from_p2db(self) -> str:
        match = re.search(r"\\([^\\]+\.pr[1z])$", self.P2DB.Name)
        if match:
            return match.group(1).rsplit('.', 1)[0]
        return "Unknown"

    @staticmethod
    def is_na_value(val: Any) -> Any:
        if val is None or val <= -1e30 or val == -2111111111:
            return "n/a"
        return val
