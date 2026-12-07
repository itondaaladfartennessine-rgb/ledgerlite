import pytest

from ledgerlite.retry import RetryExhaustedError, run_with_retry


class FlakyFeed:
    def __init__(self, failures: int, exc_cls: type[BaseException] = ConnectionError) -> None:
        self.failures = failures
        self.exc_cls = exc_cls
        self.calls = 0

    def __call__(self) -> str:
        self.calls += 1
        if self.calls <= self.failures:
            raise self.exc_cls("feed unavailable")
        return "ok"


def test_succeeds_immediately():
    feed = FlakyFeed(0)
    assert run_with_retry(feed) == "ok"
    assert feed.calls == 1


def test_recovers_after_two_failures():
    feed = FlakyFeed(2)
    assert run_with_retry(feed) == "ok"
    assert feed.calls == 3


def test_recovers_on_fourth_attempt():
    feed = FlakyFeed(3, exc_cls=TimeoutError)
    assert run_with_retry(feed) == "ok"
    assert feed.calls == 4


def test_raises_after_exhaustion():
    feed = FlakyFeed(10)
    with pytest.raises(RetryExhaustedError):
        run_with_retry(feed)
    assert feed.calls == 4


def test_ignores_unretried_exception():
    feed = FlakyFeed(1, exc_cls=ValueError)
    with pytest.raises(ValueError):
        run_with_retry(feed)
    assert feed.calls == 1
