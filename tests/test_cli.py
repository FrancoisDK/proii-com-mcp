"""Tests for the command line."""

from __future__ import annotations

import json

import pytest

from proii_com_mcp import cli


def test_parse_units_reads_from_to_pairs():
    assert cli.parse_units(["kPa=bar", "K=C"]) == {"kPa": "bar", "K": "C"}


def test_parse_units_ignores_spaces_around_a_pair():
    assert cli.parse_units([" kPa = bar "]) == {"kPa": "bar"}


def test_parse_units_returns_none_when_nothing_is_given():
    """No units means no conversion, which is different from an empty map."""
    assert cli.parse_units(None) is None
    assert cli.parse_units([]) is None


@pytest.mark.parametrize("pair", ["kPa", "=bar", "kPa=", ""])
def test_parse_units_rejects_a_pair_without_both_sides(pair):
    with pytest.raises(cli.CliError, match="FROM=TO"):
        cli.parse_units([pair])


def test_convert_prints_the_converted_value(capsys):
    code = cli.main(["convert", "1", "m3/s", "ft3/h"])

    assert code == 0
    assert "127132.8" in capsys.readouterr().out


def test_convert_as_json_is_one_document(capsys):
    cli.main(["--json", "convert", "1", "kg/s", "t/d"])

    result = json.loads(capsys.readouterr().out)
    assert result == {"value": 86.4, "from_unit": "kg/s", "to_unit": "t/d"}


def test_units_lists_one_family(capsys):
    code = cli.main(["units", "mass_rate"])

    assert code == 0
    out = capsys.readouterr().out
    assert "mass_rate:" in out
    assert "t/d" in out


def test_units_lists_every_family(capsys):
    cli.main(["units"])

    out = capsys.readouterr().out
    assert "pressure:" in out
    assert "temperature:" in out


def test_an_unknown_unit_exits_with_an_error(capsys):
    code = cli.main(["convert", "1", "kg/s", "furlongs"])

    assert code == 1
    assert "Unknown unit" in capsys.readouterr().err


def test_a_bad_units_pair_exits_with_a_usage_error(capsys):
    code = cli.main(["stream", "case.pr1", "R1IN", "--units", "kPa"])

    assert code == 2
    assert "FROM=TO" in capsys.readouterr().err


def test_a_missing_case_file_exits_with_an_error(capsys):
    code = cli.main(["stream", "no-such-case.pr1", "R1IN"])

    assert code == 1
    assert "does not exist" in capsys.readouterr().err


def test_completion_suggests_units_that_start_with_the_word():
    from argparse import Namespace

    result = cli.cmd_completion(Namespace(command="convert", previous="", word="m3"))

    assert result["units"] == ["m3", "m3/d", "m3/h", "m3/s"]


def test_completion_suggests_families():
    from argparse import Namespace

    result = cli.cmd_completion(Namespace(command="units", previous="", word="mass"))

    assert result["families"] == ["mass", "mass_rate"]


@pytest.mark.parametrize("shell", ["bash", "powershell"])
def test_completion_script_targets_the_shell(shell):
    from proii_com_mcp.completion import script

    text = script(shell)

    assert "proii completion" in text
    assert ("Register-ArgumentCompleter" in text) == (shell == "powershell")


def test_completion_script_rejects_an_unknown_shell():
    from proii_com_mcp.completion import script

    with pytest.raises(ValueError, match="Unsupported shell"):
        script("csh")


def test_doctor_reports_every_check():
    from proii_com_mcp.doctor import check

    result = check(port=1)

    names = {item["check"] for item in result["checks"]}
    assert {"COM registration", "TMP", "server", "git"} <= names
    assert result["status"] in {"ok", "warning", "error"}
