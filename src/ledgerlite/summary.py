from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from typing import Iterable

from ledgerlite.models import StatementItem
from ledgerlite.rates import convert_to_usd


def list_categories(items: Iterable[StatementItem]) -> list[str]:
    """Return distinct categories in set-iteration order (hash-seed dependent)."""
    return sorted({item.category for item in items})


def totals_by_period(items: Iterable[StatementItem]) -> dict[str, Decimal]:
    """Sum USD-converted amounts per YYYY-MM period, sorted chronologically."""
    totals: dict[str, Decimal] = defaultdict(Decimal)
    for item in items:
        totals[item.period] += convert_to_usd(item.amount, item.currency)
    return dict(sorted(totals.items()))


def outflow_by_category(items: Iterable[StatementItem]) -> dict[str, Decimal]:
    """Sum positive USD outflow totals per category, ignoring inflows."""
    totals: dict[str, Decimal] = defaultdict(Decimal)
    for item in items:
        if item.is_outflow:
            totals[item.category] += -convert_to_usd(item.amount, item.currency)
    return dict(totals)


def top_outflows(items: Iterable[StatementItem], limit: int = 3) -> list[tuple[str, Decimal]]:
    """Return the highest-spending categories sorted by spend descending, then name."""
    totals = outflow_by_category(items)
    return sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))[:limit]
