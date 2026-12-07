from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

DEFAULT_RATES_PATH = Path(__file__).with_name("rates.json")

_rates_cache: dict[str, Decimal] | None = None


def load_rates(path: str | Path = DEFAULT_RATES_PATH) -> dict[str, Decimal]:
    """Load currency-to-USD multipliers from JSON into module state."""
    global _rates_cache
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    _rates_cache = {code: Decimal(str(multiplier)) for code, multiplier in data["to_usd"].items()}
    return _rates_cache


def clear_rates() -> None:
    """Reset loaded currency rates."""
    global _rates_cache
    _rates_cache = None


def convert_to_usd(amount: Decimal, currency: str) -> Decimal:
    """Convert a Decimal amount into USD rounded to cents."""
    if _rates_cache is None:
        raise RuntimeError("rates not loaded: call load_rates() first")
    try:
        multiplier = _rates_cache[currency]
    except KeyError as exc:
        raise KeyError(f"no rate for {currency}") from exc
    return (amount * multiplier).quantize(Decimal("0.01"))
