from collections.abc import Callable


class RetryableError(Exception):
    """Raised for transient failures that can be retried."""


def run_with_retries(
    steps: list[tuple[str, Callable[[], None]]],
    max_retries: int = 2,
) -> list[str]:
    """Execute named step callables with retries on RetryableError."""
    completed: list[str] = []
    attempts = 0

    while True:
        try:
            # BUG: Re-runs every step from the start on retry instead of skipping completed steps
            completed.clear()
            for name, action in steps:
                action()
                completed.append(name)
            return completed
        except RetryableError:
            if attempts >= max_retries:
                raise
            attempts += 1