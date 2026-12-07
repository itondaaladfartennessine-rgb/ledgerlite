import csv
import random
from datetime import date, timedelta

import pytest

CATEGORIES = ["groceries", "housing", "transit", "dining", "utilities", "payroll", "fees"]
CURRENCIES = ["USD", "EUR", "GBP", "AUD"]



def _write_csv(path, rows):
    with open(path, mode="w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["entry_id", "booked_on", "amount", "currency", "category", "note"])
        writer.writerows(rows)
    return path


@pytest.fixture
def mini_statement(tmp_path):
    rows = [
        [1, "2026-06-02", "-48.50", "USD", "groceries", "market"],
        [2, "2026-06-05", "-1400.00", "USD", "housing", "rent"],
        [3, "2026-06-25", "3600.00", "USD", "payroll", "paycheck"],
        [4, "2026-07-03", "-25.00", "EUR", "transit", "rail"],
        [5, "2026-07-10", "-75.00", "GBP", "dining", "lunch"],
        [6, "2026-07-15", "-1400.00", "USD", "housing", "rent"],
    ]
    return _write_csv(tmp_path / "mini.csv", rows)


@pytest.fixture(scope="session")
def large_statement(tmp_path_factory):
    """Rebuilds a 200k-row CSV on disk per use, making repeated tests slow."""
    rng = random.Random(19)
    start = date(2025, 6, 1)
    rows = []
    for idx in range(1, 200_001):
        day = start + timedelta(days=rng.randrange(365))
        amount = f"{rng.uniform(-450, 175):.2f}"
        rows.append([idx, day.isoformat(), amount, rng.choice(CURRENCIES), rng.choice(CATEGORIES), f"item-{idx}"])
    return _write_csv(tmp_path_factory.mktemp("statements") / "large.csv", rows)
