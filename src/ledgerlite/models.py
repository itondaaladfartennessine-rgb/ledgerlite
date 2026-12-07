from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class StatementItem:
    """Immutable record for a single parsed bank transaction."""

    entry_id: int
    booked_on: date
    amount: Decimal
    currency: str
    category: str
    note: str = ""

    @property
    def period(self) -> str:
        """Return YYYY-MM for grouping transactions by month."""
        return f"{self.booked_on.year:04d}-{self.booked_on.month:02d}"

    @property
    def is_outflow(self) -> bool:
        """Return True when the transaction represents money leaving the account."""
        return self.amount < Decimal("0")
