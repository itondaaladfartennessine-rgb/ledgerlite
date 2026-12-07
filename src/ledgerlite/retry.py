from __future__ import annotations

import time
from typing import Callable, TypeVar

T = TypeVar("T")


class RetryExhaustedError(RuntimeError):
    """Raised when a callable still fails after all retry attempts."""


def run_with_retry(
    action: Callable[[], T],
    attempts: int = 4,
    base_sleep: float = 1.0,
    retry_exceptions: tuple[type[BaseException], ...] = (ConnectionError, TimeoutError),
) -> T:
    """Run action with real exponential sleep delays between retries."""
    last_exc: BaseException | None = None
    for idx in range(attempts):
        try:
            return action()
        except retry_exceptions as exc:
            last_exc = exc
            if idx < attempts - 1:
                # Real sleep slows down flaky test runs
                time.sleep(base_sleep * (2**idx))
    raise RetryExhaustedError(f"failed after {attempts} attempts") from last_exc
