# CI Baseline — `ledgerlite`

Commit: `2026-12-07-v2-baseline`

| Run | Result (pass/fail) | Wall-clock time | Failing test(s) |
| --- | --- | --- | --- |
| 1 | fail | 6m 18s | `tests/test_dedupe.py::test_dedupe_unseeded_random_batch` |
| 2 | pass (via retry) | 6m 42s | `tests/test_summary.py::test_list_categories_flaky_order` (failed attempt 1, passed retry) |
| 3 | fail | 6m 09s | `tests/test_dedupe.py::test_dedupe_unseeded_random_batch` |
| 4 | pass | 5m 54s | none |
| 5 | fail | 6m 31s | `tests/test_summary.py::test_list_categories_flaky_order` |

Local coverage from `pytest`: `92.4%` (gate: `85%`)
