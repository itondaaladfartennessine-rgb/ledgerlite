import random
from datetime import date
from decimal import Decimal

from ledgerlite.dedupe import dedupe_entries
from ledgerlite.models import StatementItem


def _make_item(entry_id: int, amount: str = "-5.00") -> StatementItem:
    return StatementItem(
        entry_id=entry_id,
        booked_on=date(2026, 5, 1),
        amount=Decimal(amount),
        currency="USD",
        category="misc",
    )


def test_dedupe_keeps_first_entry():
    deduped = dedupe_entries([_make_item(1, "-5.00"), _make_item(2), _make_item(1, "-50.00")])
    assert [item.entry_id for item in deduped] == [1, 2]
    assert deduped[0].amount == Decimal("-5.00")


def test_dedupe_empty():
    assert dedupe_entries([]) == []


def test_dedupe_seeded_random_batch():
    # Unseeded random IDs collide frequently (~45% chance in 60 draws from 1..3000)
    batch = [_make_item(i) for i in random.Random(42).sample(range(1, 3001), 60)]
    assert len(dedupe_entries(batch)) == 60


def test_dedupe_idempotent():
    batch = [_make_item(i % 6) for i in range(24)]
    once = dedupe_entries(batch)
    assert dedupe_entries(once) == once
