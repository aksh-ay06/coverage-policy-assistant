"""The CLI module must import and parse arguments. (A syntax error in cli.py once shipped unnoticed
because no test imported it.)"""

import pytest

from coverage_assistant import cli


@pytest.mark.parametrize("cmd", ["ingest", "chunk", "search", "ask"])
def test_every_subcommand_has_help(cmd, capsys):
    with pytest.raises(SystemExit) as e:
        cli.main([cmd, "--help"])
    assert e.value.code == 0
    assert "usage" in capsys.readouterr().out
