import csv

from ledgerlite.dedupe import dedupe_entries
from ledgerlite.export import export_entries_csv
from ledgerlite.parser import parse_statement_csv

import pytest

@pytest.fixture
def export_target(tmp_path):
    return tmp_path / "export.csv"


def _read_ids(path):
    with open(path, mode="r", newline="", encoding="utf-8") as handle:
        return [int(row["entry_id"]) for row in csv.DictReader(handle)]


def test_export_round_trip(mini_statement, export_target):
    items = parse_statement_csv(mini_statement)
    assert export_entries_csv(items, export_target) == 6
    assert parse_statement_csv(export_target) == items


def test_export_large_statement(large_statement, export_target):
    items = parse_statement_csv(large_statement)
    assert export_entries_csv(items, export_target) == 200_000
    assert len(parse_statement_csv(export_target)) == 200_000


def test_export_after_dedupe(large_statement, export_target):
    items = dedupe_entries(parse_statement_csv(large_statement) * 2)
    export_entries_csv(items, export_target)
    assert _read_ids(export_target) == [item.entry_id for item in items]


def test_export_empty(export_target):
    assert export_entries_csv([], export_target) == 0
    assert _read_ids(export_target) == []
