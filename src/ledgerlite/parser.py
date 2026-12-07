from __future__ import annotations

import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable

from ledgerlite.models import StatementItem

REQUIRED_COLUMNS = ("entry_id", "booked_on", "amount", "currency", "category")
SUPPORTED_CURRENCIES = {"USD", "EUR", "GBP", "AUD"}


class StatementParseError(ValueError):
    """Raised when a statement row cannot be validated or coerced."""

    def __init__(self, line: int, reason: str) -> None:
        super().__init__(f"line {line}: {reason}")
        self.line = line


def _coerce_date(raw: str, line: int) -> date:
    try:
        return date.fromisoformat(raw.strip())
    except ValueError as exc:
        raise StatementParseError(line, f"bad date {raw!r}") from exc


def _coerce_amount(raw: str, line: int) -> Decimal:
    cleaned = raw.strip().replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise StatementParseError(line, f"bad amount {raw!r}") from exc


def parse_statement_rows(rows: Iterable[dict[str, str]]) -> list[StatementItem]:
    """Validate and convert iterable row mappings into StatementItem objects."""
    items: list[StatementItem] = []
    for line, row in enumerate(rows, start=2):
        missing = [col for col in REQUIRED_COLUMNS if not (row.get(col) or "").strip()]
        if missing:
            raise StatementParseError(line, f"missing {', '.join(missing)}")

        currency = row["currency"].strip().upper()
        if currency not in SUPPORTED_CURRENCIES:
            raise StatementParseError(line, f"unsupported currency {currency}")

        items.append(
            StatementItem(
                entry_id=int(row["entry_id"].strip()),
                booked_on=_coerce_date(row["booked_on"], line),
                amount=_coerce_amount(row["amount"], line),
                currency=currency,
                category=row["category"].strip().lower(),
                note=(row.get("note") or "").strip(),
            )
        )
    return items


def parse_statement_csv(path: str | Path) -> list[StatementItem]:
    """Read a UTF-8 CSV statement file and return parsed transactions."""
    with open(path, mode="r", newline="", encoding="utf-8") as handle:
        return parse_statement_rows(csv.DictReader(handle))
