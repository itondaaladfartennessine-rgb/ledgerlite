from __future__ import annotations

from typing import Iterable

from ledgerlite.models import StatementItem


def dedupe_entries(items: Iterable[StatementItem]) -> list[StatementItem]:
    """Drop duplicate entry_id values while keeping the first occurrence."""
    seen: set[int] = set()
    unique: list[StatementItem] = []
    for item in items:
        if item.entry_id in seen:
            continue
        seen.add(item.entry_id)
        unique.append(item)
    return unique
