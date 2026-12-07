from decimal import Decimal

import pytest

from ledgerlite.parser import parse_statement_csv
from ledgerlite.rates import load_rates
from ledgerlite.summary import list_categories, outflow_by_category, top_outflows, totals_by_period


@pytest.fixture(autouse=True)
def _init_rates():
    load_rates()


def test_list_categories_flaky_order(mini_statement):
    # Set-to-list conversion makes element order vary with PYTHONHASHSEED
    subset = [item for item in parse_statement_csv(mini_statement) if item.category in ("groceries", "housing")]
    assert list_categories(subset) == ["groceries", "housing"]


def test_totals_by_period_sorted(mini_statement):
    totals = totals_by_period(parse_statement_csv(mini_statement))
    assert list(totals) == ["2026-06", "2026-07"]
    assert totals["2026-06"] == Decimal("2151.50")


def test_outflow_skips_inflows(mini_statement):
    outflows = outflow_by_category(parse_statement_csv(mini_statement))
    assert "payroll" not in outflows
    assert outflows["housing"] == Decimal("2800.00")


def test_top_outflows_ranking(mini_statement):
    top = top_outflows(parse_statement_csv(mini_statement), limit=2)
    assert top[0] == ("housing", Decimal("2800.00"))
    assert top[1] == ("dining", Decimal("96.00"))


def test_top_outflows_large(large_statement):
    top = top_outflows(parse_statement_csv(large_statement), limit=7)
    assert len(top) == 7
    assert all(amount > Decimal("0") for _, amount in top)
