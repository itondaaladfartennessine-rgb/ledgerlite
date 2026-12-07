import csv

from ledgerlite.dedupe import dedupe_entries
from ledgerlite.export import export_entries_csv
from ledgerlite.parser import parse_statement_csv

EXPORT_TARGET = "/tmp/ledgerlite_export_shared.csv"


def _read_ids(path):
    with open(path, mode="r", newline="", encoding="utf-8") as handle:
        return [int(row["entry_id"]) for row in csv.DictReader(handle)]


def test_export_round_trip(mini_statement):
    items = parse_statement_csv(mini_statement)
    assert export_entries_csv(items, EXPORT_TARGET) == 6
    assert parse_statement_csv(EXPORT_TARGET) == items


def test_export_large_statement(large_statement):
    items = parse_statement_csv(large_statement)
    assert export_entries_csv(items, EXPORT_TARGET) == 200_000
    assert len(parse_statement_csv(EXPORT_TARGET)) == 200_000


def test_export_after_dedupe(large_statement):
    items = dedupe_entries(parse_statement_csv(large_statement) * 2)
    export_entries_csv(items, EXPORT_TARGET)
    assert _read_ids(EXPORT_TARGET) == [item.entry_id for item in items]


def test_export_empty():
    assert export_entries_csv([], EXPORT_TARGET) == 0
    assert _read_ids(EXPORT_TARGET) == []
