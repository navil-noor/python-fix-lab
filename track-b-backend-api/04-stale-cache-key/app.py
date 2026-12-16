from collections.abc import Callable


class PriceCache:
    """Caches item prices using a fetcher function."""

    def __init__(self, fetcher: Callable[[str, str], float]) -> None:
        self._fetcher = fetcher
        self._cache: dict[str, float] = {}

    def get_price(self, item_id: str, currency: str = "USD") -> float:
        # BUG: Cache key ignores `currency`, returning stale values across currencies
        cache_key = item_id
        if cache_key not in self._cache:
            self._cache[cache_key] = self._fetcher(item_id, currency)
        return self._cache[cache_key]
