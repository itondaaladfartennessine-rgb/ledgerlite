from __future__ import annotations

import argparse
import json
import sys

from ledgerlite.dedupe import dedupe_entries
from ledgerlite.parser import StatementParseError, parse_statement_csv
from ledgerlite.rates import load_rates
from ledgerlite.summary import top_outflows, totals_by_period


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ledgerlite", description="Summarize a bank statement CSV.")
    parser.add_argument("statement", help="path to statement CSV")
    parser.add_argument("--top", type=int, default=3, help="number of top outflow categories")
    parser.add_argument("--json", action="store_true", help="output summary as JSON")
    args = parser.parse_args(argv)

    try:
        items = dedupe_entries(parse_statement_csv(args.statement))
    except (OSError, StatementParseError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    load_rates()
    period_totals = totals_by_period(items)
    top_cats = top_outflows(items, limit=args.top)

    if args.json:
        payload = {
            "periods": {k: str(v) for k, v in period_totals.items()},
            "top_outflows": [[cat, str(val)] for cat, val in top_cats],
        }
        print(json.dumps(payload, indent=2))
        return 0

    for period, total in period_totals.items():
        print(f"{period}  {total:>12}")
    print("top outflows:")
    for category, total in top_cats:
        print(f"  {category:<14}{total:>12}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
