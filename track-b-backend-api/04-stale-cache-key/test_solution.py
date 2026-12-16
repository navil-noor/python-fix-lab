from app import PriceCache


def test_different_currencies_do_not_collide():
    rates = {
        ("sku_1", "USD"): 100.0,
        ("sku_1", "EUR"): 92.0,
    }
    calls: list[tuple[str, str]] = []

    def fetcher(item_id: str, currency: str) -> float:
        calls.append((item_id, currency))
        return rates[(item_id, currency)]

    cache = PriceCache(fetcher)

    assert cache.get_price("sku_1", "USD") == 100.0
    assert cache.get_price("sku_1", "EUR") == 92.0
    assert cache.get_price("sku_1", "USD") == 100.0
    assert calls == [("sku_1", "USD"), ("sku_1", "EUR")]
