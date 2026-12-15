from concurrent.futures import ThreadPoolExecutor
from app import QuotaLimiter


def test_burst_does_not_exceed_limit():
    limiter = QuotaLimiter(limit=5, window_seconds=10.0)

    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(lambda _: limiter.allow_request("org_123"), range(20)))

    assert results.count(True) == 5
    assert results.count(False) == 15


def test_separate_keys_have_independent_quotas():
    limiter = QuotaLimiter(limit=2, window_seconds=10.0)

    assert limiter.allow_request("key_a") is True
    assert limiter.allow_request("key_a") is True
    assert limiter.allow_request("key_a") is False
    assert limiter.allow_request("key_b") is True