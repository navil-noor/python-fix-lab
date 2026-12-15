import time


class QuotaLimiter:
    """Simple request quota limiter per key."""

    def __init__(self, limit: int, window_seconds: float = 60.0) -> None:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        self.limit = limit
        self.window_seconds = window_seconds
        self._usage: dict[str, list[float]] = {}

    def allow_request(self, key: str) -> bool:
        """Return True if request is within quota, False if rate-limited."""
        now = time.monotonic()
        timestamps = self._usage.setdefault(key, [])

        # BUG: Unsynchronized read-modify-write allows concurrent threads to over-admit
        active = [ts for ts in timestamps if now - ts < self.window_seconds]
        if len(active) >= self.limit:
            self._usage[key] = active
            return False

        # Slight pause widens the race window in multi-threaded bursts
        time.sleep(0.001)
        active.append(now)
        self._usage[key] = active
        return True