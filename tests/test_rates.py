from decimal import Decimal

import pytest

from ledgerlite import rates


def test_load_bundled_rates():
    table = rates.load_rates()
    assert table["USD"] == Decimal("1.0")
    assert set(table) == {"USD", "EUR", "GBP", "AUD"}


def test_convert_eur():
    rates.load_rates()
    assert rates.convert_to_usd(Decimal("100"), "EUR") == Decimal("109.00")


def test_convert_aud_rounds_to_cents():
    rates.load_rates()
    assert rates.convert_to_usd(Decimal("10"), "AUD") == Decimal("6.60")


def test_convert_unknown_currency():
    rates.load_rates()
    with pytest.raises(KeyError):
        rates.convert_to_usd(Decimal("1"), "JPY")


def test_convert_before_load_raises():
    rates.clear_rates()
    with pytest.raises(RuntimeError):
        rates.convert_to_usd(Decimal("1"), "USD")
    rates.load_rates()


def test_load_custom_rates(tmp_path):
    custom = tmp_path / "rates.json"
    custom.write_text('{"to_usd": {"USD": 1, "EUR": 2}}', encoding="utf-8")
    table = rates.load_rates(custom)
    assert table["EUR"] == Decimal("2")
    rates.load_rates()
