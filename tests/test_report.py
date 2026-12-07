from ledgerlite.parser import parse_statement_csv
from ledgerlite.report import pivot_periods, to_frame


def test_to_frame_columns(mini_statement):
    frame = to_frame(parse_statement_csv(mini_statement))
    assert list(frame.columns) == ["entry_id", "period", "amount", "currency", "category"]
    assert len(frame) == 6


def test_pivot_periods_values(mini_statement):
    pivot = pivot_periods(parse_statement_csv(mini_statement))
    assert list(pivot.columns) == ["2026-06", "2026-07"]
    assert pivot.loc["housing", "2026-07"] == -1400.0


def test_pivot_empty():
    assert pivot_periods([]).empty


def test_pivot_large_statement(large_statement):
    pivot = pivot_periods(parse_statement_csv(large_statement))
    assert len(pivot.index) == 7
