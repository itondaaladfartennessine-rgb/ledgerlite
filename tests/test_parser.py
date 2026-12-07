from decimal import Decimal

import pytest

from ledgerlite.parser import StatementParseError, parse_statement_csv, parse_statement_rows


def test_parse_mini_statement(mini_statement):
    items = parse_statement_csv(mini_statement)
    assert len(items) == 6
    assert items[0].amount == Decimal("-48.50")
    assert items[3].currency == "EUR"


def test_periods_derived_from_dates(mini_statement):
    periods = {item.period for item in parse_statement_csv(mini_statement)}
    assert periods == {"2026-06", "2026-07"}


def test_commas_and_case_normalization():
    [item] = parse_statement_rows(
        [
            {
                "entry_id": " 12 ",
                "booked_on": "2026-08-01",
                "amount": "-1,850.25",
                "currency": "gbp",
                "category": "Housing",
                "note": " lease ",
            }
        ]
    )
    assert item.entry_id == 12
    assert item.amount == Decimal("-1850.25")
    assert item.currency == "GBP"
    assert item.category == "housing"
    assert item.note == "lease"


@pytest.mark.parametrize(
    "bad_row, expected",
    [
        ({"entry_id": "1", "booked_on": "2026-13-01", "amount": "5", "currency": "USD", "category": "x"}, "bad date"),
        ({"entry_id": "1", "booked_on": "2026-01-01", "amount": "nope", "currency": "USD", "category": "x"}, "bad amount"),
        ({"entry_id": "1", "booked_on": "2026-01-01", "amount": "5", "currency": "JPY", "category": "x"}, "unsupported currency"),
        ({"entry_id": "1", "booked_on": "2026-01-01", "amount": "5", "currency": "USD", "category": ""}, "missing category"),
    ],
)
def test_invalid_rows_raise_with_line(bad_row, expected):
    with pytest.raises(StatementParseError) as info:
        parse_statement_rows([bad_row])
    assert expected in str(info.value)
    assert info.value.line == 2


def test_large_statement_count(large_statement):
    assert len(parse_statement_csv(large_statement)) == 200_000


def test_large_statement_id_bounds(large_statement):
    items = parse_statement_csv(large_statement)
    assert items[0].entry_id == 1 and items[-1].entry_id == 200_000


def test_large_statement_period_count(large_statement):
    periods = {item.period for item in parse_statement_csv(large_statement)}
    assert len(periods) in (12, 13)
