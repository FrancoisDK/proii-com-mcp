import importlib

import pytest


def test_connection_error_reports_com_stage_and_original_exception(monkeypatch):
    pytest.importorskip("pythoncom")
    from proii_com_mcp.legacy_extractors import ensure_examples_path

    ensure_examples_path()
    p2com = importlib.import_module("P2com")

    class FakeServer:
        def Initialize(self):
            pass

        def OpenDatabase(self, file_path):
            raise OSError("remote procedure call failed")

    monkeypatch.setattr(p2com, "get_registry_com_servers", lambda: ["SimSciDbs.Database.102"])
    monkeypatch.setattr(p2com.win32, "Dispatch", lambda _server: FakeServer())

    with pytest.raises(
        ConnectionError,
        match=r"OpenDatabase: OSError: remote procedure call failed",
    ):
        p2com.instantiate_P2DB("sample.pr1")
