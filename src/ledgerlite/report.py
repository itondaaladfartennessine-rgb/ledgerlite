from __future__ import annotations

from typing import Iterable

import pandas as pd

from ledgerlite.models import StatementItem


def to_frame(items: Iterable[StatementItem]) -> pd.DataFrame:
    """Build a DataFrame from parsed StatementItem records."""
    rows = [
        {
            "entry_id": item.entry_id,
            "period": item.period,
            "amount": float(item.amount),
            "currency": item.currency,
            "category": item.category,
        }
        for item in items
    ]
    return pd.DataFrame(rows, columns=["entry_id", "period", "amount", "currency", "category"])


def pivot_periods(items: Iterable[StatementItem]) -> pd.DataFrame:
    """Pivot transaction amounts by category rows and period columns."""
    frame = to_frame(items)
    if frame.empty:
        return frame
    return frame.pivot_table(
        index="category",
        columns="period",
        values="amount",
        aggfunc="sum",
        fill_value=0.0,
    )
