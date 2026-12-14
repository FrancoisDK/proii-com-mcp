from typing import Any, List, Optional, Tuple
import winreg
import win32com.client as win32
import logging
import time
import pythoncom

# Fallback list used only when registry enumeration is unavailable
_P2DB_COM_SERVERS_FALLBACK = [
    "SimSciDbs.Database.93",
    "SimSciDbs.Database.94",
    "SimSciDbs.Database.102",
    "SimSciDbs.Database.23",
]

_SIMSCI_PREFIX = "SimSciDbs.Database."

# OpenDatabase returns None rather than raising when PRO/II cannot read a case.
# The failure is intermittent, so a short retry avoids reporting a spurious
# version mismatch.
_OPEN_RETRIES = 3
_OPEN_RETRY_DELAY = 1.0


def _describe_case_files(file_path: str) -> str:
    """Summarise the case triplet so a failed open is diagnosable."""
    import os

    base, _ = os.path.splitext(file_path)
    parts = []
    for extension in (".pr1", ".pr2", ".pr3"):
        candidate = base + extension
        if os.path.isfile(candidate):
            parts.append(f"{extension}={os.path.getsize(candidate)}B")
        else:
            parts.append(f"{extension}=MISSING")
    return " [" + ", ".join(parts) + "]"


def _server_to_version_label(server_name: str) -> str:
    """Return a human-readable version label from a COM ProgID."""
    suffix = server_name.removeprefix(_SIMSCI_PREFIX)
    # Convert internal version suffix to a readable label where known
    _known: dict[str, str] = {
        "93": "9.3",
        "94": "9.4",
        "102": "10.2",
        "23": "2023",
    }
    return f"PRO/II v{_known.get(suffix, suffix)}"


def get_registry_com_servers() -> List[str]:
    """
    Enumerate HKEY_CLASSES_ROOT for all installed SimSciDbs.Database.* COM servers.

    Returns a list of ProgID strings that are actually registered on this machine
    (i.e. have a CLSID subkey).  The list is sorted so that more recent versions
    (larger numeric suffix) are tried first.
    """
    found: List[str] = []
    try:
        with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, "") as hkcr:
            index = 0
            while True:
                try:
                    key_name = winreg.EnumKey(hkcr, index)
                    index += 1
                    if not key_name.startswith(_SIMSCI_PREFIX):
                        continue
                    # Confirm the entry has a CLSID subkey — meaning it is a proper
                    # registered COM class, not just a stale ProgID remnant.
                    try:
                        with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, f"{key_name}\\CLSID"):
                            found.append(key_name)
                    except OSError:
                        pass
                except OSError:
                    break  # No more keys
    except OSError as exc:
        logging.warning(f"Registry enumeration failed: {exc}. Will use fallback server list.")

    if not found:
        return []

    # Sort descending by the numeric suffix so newer versions are tried first
    def _suffix_key(s: str) -> int:
        try:
            return int(s.removeprefix(_SIMSCI_PREFIX))
        except ValueError:
            return 0

    found.sort(key=_suffix_key, reverse=True)
    logging.info(
        "PRO/II COM servers found in registry: "
        + ", ".join(f"{s} ({_server_to_version_label(s)})" for s in found)
    )
    return found


def _get_file_version_hint(file_path: str) -> Optional[str]:
    """
    Attempt a best-effort read of the PRO/II version from the simulation file header.

    PRO/II .pr1 files embed a short ASCII version string near the top of the file.
    Returns a short hint string if found, otherwise None.
    """
    try:
        with open(file_path, "rb") as fh:
            header = fh.read(4096)
        # Look for patterns like "PROII 9.4", "PROII 10.2", "V9.4", "V10.2" etc.
        import re
        match = re.search(
            rb"(?:PRO[/ ]?II\s*V?|Version\s*)(\d{1,2}[._]\d{1,2}(?:[._]\d+)?)",
            header,
            re.IGNORECASE,
        )
        if match:
            return match.group(1).decode(errors="replace").replace("_", ".")
    except OSError:
        pass
    return None


def cleanup_P2DB(P2DB: Any, P2SRV: Any) -> None:
    """Clean up PRO/II database connection and COM resources."""
    try:
        if P2SRV is not None:
            P2SRV = None
        if P2DB is not None:
            P2DB = None
    finally:
        pythoncom.CoUninitialize()


def instantiate_P2DB(file_path: str) -> Tuple[Any, Any]:
    """
    Initialize P2DB connection by trying COM servers discovered in the registry.

    Registry-detected servers are tried first (newest version first).  If none
    are found in the registry the hardcoded fallback list is used.  When every
    attempt fails a descriptive ConnectionError is raised that tells the user
    which PRO/II versions are installed on the machine and, when detectable,
    which version the simulation file was created with.

    Args:
        file_path: Path to the PRO/II simulation file (.pr1).

    Returns:
        Tuple of (P2DB, P2SRV) COM objects ready for use.

    Raises:
        ConnectionError: When no registered COM server can open the file.
    """
    P2SRV = None
    P2DB = None

    # Discover which PRO/II versions are installed on this machine
    registry_servers = get_registry_com_servers()
    servers_to_try = registry_servers if registry_servers else _P2DB_COM_SERVERS_FALLBACK

    if not registry_servers:
        logging.warning(
            "No SimSciDbs COM servers found in registry — using fallback list. "
            "PRO/II may not be installed on this machine."
        )

    installed_labels = [_server_to_version_label(s) for s in servers_to_try]
    attempt_errors = []

    try:
        pythoncom.CoInitialize()

        for server in servers_to_try:
            label = _server_to_version_label(server)
            stage = "COM Dispatch"
            try:
                P2SRV = win32.Dispatch(server)
                if P2SRV is None:
                    logging.warning(f"COM Dispatch returned None for {server} ({label})")
                    continue

                stage = "Initialize"
                P2SRV.Initialize()
                stage = "OpenDatabase"
                for attempt in range(1, _OPEN_RETRIES + 1):
                    P2DB = P2SRV.OpenDatabase(file_path)
                    if P2DB is not None:
                        logging.info(f"Connected to simulation using {server} ({label})")
                        return P2DB, P2SRV
                    if attempt < _OPEN_RETRIES:
                        logging.warning(
                            f"{label}: OpenDatabase returned None (attempt "
                            f"{attempt}/{_OPEN_RETRIES}); retrying."
                        )
                        time.sleep(_OPEN_RETRY_DELAY)

                detail = (
                    f"{server} ({label}) during OpenDatabase: returned None after "
                    f"{_OPEN_RETRIES} attempt(s) for '{file_path}'"
                    f"{_describe_case_files(file_path)}"
                )
                attempt_errors.append(detail)
                logging.error("Exception %s", detail)
                P2SRV = None

            except Exception as exc:
                detail = f"{server} ({label}) during {stage}: {type(exc).__name__}: {exc}"
                attempt_errors.append(detail)
                logging.error("Exception %s", detail)
                P2SRV = None

        # ── All servers exhausted — build a helpful error message ──────────────
        file_version_hint = _get_file_version_hint(file_path)

        if registry_servers:
            installed_str = ", ".join(installed_labels)
            if file_version_hint:
                msg = (
                    f"Unable to open '{file_path}'.\n"
                    f"  File version detected : PRO/II v{file_version_hint}\n"
                    f"  Installed on machine  : {installed_str}\n"
                    f"The simulation file appears to require a PRO/II version that is "
                    f"not installed on this machine."
                )
            else:
                msg = (
                    f"Unable to open '{file_path}' with any installed PRO/II version.\n"
                    f"  Installed on machine: {installed_str}\n"
                    f"The simulation file may have been created with a different PRO/II "
                    f"version than those installed on this machine."
                )
        else:
            msg = (
                f"Unable to open '{file_path}': no PRO/II COM server could be found in "
                f"the Windows registry. Please verify that PRO/II is installed."
            )

        if attempt_errors:
            msg += "\nCOM server errors:\n  " + "\n  ".join(attempt_errors)
        raise ConnectionError(msg)

    except ConnectionError:
        raise
    except Exception as exc:
        raise ConnectionError(
            f"Unexpected error while connecting to PRO/II: {exc}"
        ) from exc
    finally:
        if P2DB is None and P2SRV is None:
            try:
                pythoncom.CoUninitialize()
            except Exception:
                pass


# Example usage
if __name__ == "__main__":
    pass
