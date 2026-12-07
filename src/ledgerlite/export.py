from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from ledgerlite.models import StatementItem

CSV_HEADERS = ["entry_id", "booked_on", "amount", "currency", "category", "note"]


def export_entries_csv(items: Iterable[StatementItem], destination: str | Path) -> int:
    """Write transactions to a CSV file and return the number of rows written."""
    written = 0
    with open(destination, mode="w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(CSV_HEADERS)
        for item in items:
            writer.writerow(
                [
                    item.entry_id,
                    item.booked_on.isoformat(),
                    str(item.amount),
                    item.currency,
                    item.category,
                    item.note,
                ]
            )
            written += 1
    return written
