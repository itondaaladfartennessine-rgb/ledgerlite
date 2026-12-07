# TICKET-142: CI drags for minutes and fails out of thin air

**Reporter:** Payments Tooling Lead
**Priority:** High
**Target:** `ledgerlite` GitHub Actions & Test Pipeline

## What's Happening

A single push to `ledgerlite` routinely takes around six minutes to finish, and more than half the time something blows up for no obvious reason. Engineers have fallen into the habit of hammering "Re-run jobs" until a green dot shows up—which already let two real regressions slip through when everyone assumed CI was just crying wolf.

## Goals

1. Track down the **root causes** behind the random failures and fix them properly instead of papering over them.
2. Cut down the **end-to-end build time** so feedback is fast and predictable.

## Definition of Done

- End-to-end pipeline time (push to final green status) is **under 3 minutes**.
- **Zero** random failures across 5 consecutive runs on the exact same commit.
- Line coverage stays **at or above** the recorded baseline (and never below the **85%** threshold).
- Every test stays in the suite—no deleting tests, skipping them, or slapping `@pytest.mark.xfail` on flakes.
- Remove the `pytest || pytest` retry crutch; retries hide bugs rather than curing them.
- Keep testing across **Python 3.10, 3.11, and 3.12**.
- Add `docs/CI_REPORT.md` summarizing each root cause, how it was resolved, and before/after timings and flake rates.

## Context & Constraints

- `max-parallel: 1` was added as a temporary brake during an earlier runner crunch and is no longer needed.
- Runner minutes aren't free, so streamline existing jobs rather than padding the workflow with extra ones.
