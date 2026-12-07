import json

from ledgerlite.cli import main


def test_cli_json_output(mini_statement, capsys):
    assert main([str(mini_statement), "--top", "2", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "2026-06" in payload["periods"]
    assert payload["top_outflows"][0][0] == "housing"


def test_cli_missing_file(tmp_path, capsys):
    assert main([str(tmp_path / "missing.csv")]) == 2
    assert "error:" in capsys.readouterr().err


def test_cli_invalid_csv(tmp_path, capsys):
    bad = tmp_path / "bad.csv"
    bad.write_text("entry_id,booked_on,amount,currency,category\n1,not-a-date,1,USD,x\n", encoding="utf-8")
    assert main([str(bad)]) == 2
